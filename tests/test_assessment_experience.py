"""Regression coverage for shared inference, evidence, CLI, and interactive behavior."""

import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
from typing import Any

import pytest

from gh_signals import cli, metadata, tui
from gh_signals.assessment import assess_repository, canonical_repo, saved_release_state
from gh_signals.metadata import LookupError
from gh_signals.model import predict_features, saved_model
from gh_signals.references import registry
from gh_signals.resources import read_resource
from gh_signals.web import assess_request


def test_model_artifact_and_predictions_preserved() -> None:
    artifact = Path(__file__).resolve().parents[1] / "src/gh_signals/resources/assessment_model.json"
    assert (
        hashlib.sha256(artifact.read_bytes()).hexdigest()
        == "b41b704b203619472061d569e88b9769fc8ca10e030ffa8b91c9565e46be9222"
    )
    assert saved_model("python-hyper/h11")["score_0_100"] == 62.2
    assert saved_model("burntsushi/ripgrep")["score_0_100"] == 98.3
    assert saved_model("anthropics/skills")["score_0_100"] == 12.0
    model = read_resource("assessment_model.json")
    for name, row in read_resource("assessment_features.json").items():
        features = dict(zip(model["feature_names"], row["values"], strict=True))
        assert saved_model(name)["probability_good_label"] == predict_features(features)["probability_good_label"]


def test_invalid_and_missing_inputs() -> None:
    with pytest.raises(ValueError, match="Feature names"):
        predict_features({"repo_age_days": 5})
    fields = dict.fromkeys(read_resource("assessment_model.json")["feature_names"])
    assert predict_features(fields)["status"] == "unavailable"
    fields["repo_age_days"] = float("nan")
    with pytest.raises(ValueError, match="finite"):
        predict_features(fields)


@pytest.mark.parametrize("raw", ["https://evil.test/foo/bar", "foo", "foo/bar/baz", "a/..", "foo/bar\n--help"])
def test_invalid_repo(raw: str) -> None:
    with pytest.raises(ValueError, match=r"OWNER/REPO|repository"):
        canonical_repo(raw)


def test_url_and_identity_normalization() -> None:
    assert canonical_repo("https://github.com/Python-Hyper/h11.git") == "python-hyper/h11"


def test_saved_evidence_and_relevant_references() -> None:
    h11 = assess_repository("python-hyper/h11", saved=True)
    ripgrep = assess_repository("BurntSushi/ripgrep", saved=True)
    nano = assess_repository("nanocoai/nanoclaw", saved=True)
    assert h11["research"]["metrics"][0]["value"] == 0
    assert ripgrep["research"]["metrics"][0]["value"] is None
    assert ripgrep["research"]["activity_lower_bound"] == 24
    assert nano["assessment"]["status"] == "unavailable"
    assert any(edge["kind"] == "documented_alternative" for edge in nano["relationships"])
    assert "m3-s4" in {source["id"] for source in h11["sources"]}
    assert len(nano["sources"]) < len(registry())
    assert all(".pptx" not in source["url"] for source in registry())
    assert any("httpcore" in source["url"] for source in h11["evidence_sources"])


def test_live_identity_match_and_release_separation() -> None:
    data = {
        "record": {
            "id": 57372073,
            "full_name": "python-hyper/h11",
            "html_url": "https://github.com/python-hyper/h11",
            "fork": False,
        },
        "release": {
            "status": "measured",
            "days_since_last_release": 1,
            "basis": "live_public_releases",
            "source_url": "https://api.github.com/repos/python-hyper/h11/releases",
        },
        "fetched_at": "2026-12-02T00:00:00Z",
        "api_calls": 2,
    }
    result = assess_repository("python-hyper/h11", metadata=data)
    assert result["assessment"]["score_0_100"] == 62.2
    assert result["release_data"]["model_inputs"]["status"] == "no_published_releases"
    assert result["release_data"]["live_observation"]["status"] == "measured"
    assert result["provenance"]["classification"] == "no_recorded_parent"


def test_release_missing_states() -> None:
    assert (
        saved_release_state({"release_count": 0, "days_since_last_release": None})["status"] == "no_published_releases"
    )
    assert saved_release_state({"release_count": 9, "days_since_last_release": None})["status"] == "unavailable"
    assert saved_release_state({"release_count": 9, "days_since_last_release": 4})["status"] == "measured"
    assert saved_release_state({})["status"] == "unavailable"


def test_web_and_python_share_result() -> None:
    direct = assess_repository("python-hyper/h11", saved=True)
    web = assess_request({"repo": "python-hyper/h11", "saved": True})
    assert direct["assessment"] == web["assessment"]
    assert direct["sources"] == web["sources"]
    assert direct["relationships"] == web["relationships"]


def test_cli_json_sections_and_exit_codes(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["python-hyper/h11", "--saved", "--json"]) == 0
    captured = capsys.readouterr()
    assert not captured.err
    assert json.loads(captured.out)["schema_version"] == "1.0"
    assert cli.main(["other/unknown", "--saved", "--json"]) == 3
    assert json.loads(capsys.readouterr().out)["assessment"]["score_0_100"] is None
    assert cli.main(["python-hyper/h11", "--saved", "--section", "sources"]) == 0
    assert "httpcore" in capsys.readouterr().out
    assert cli.main(["anthropics/skills", "--saved"]) == 0
    text = capsys.readouterr().out
    assert "12.0/100" in text
    assert len(text.splitlines()) <= 20
    assert cli.main(["invalid", "--saved", "--json"]) == 1
    captured = capsys.readouterr()
    assert captured.err
    assert json.loads(captured.out)["status"] == "error"


def test_no_prompts_without_repository(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr("sys.stdin", io.StringIO())
    assert cli.main([]) == 2
    assert "OWNER/REPO" in capsys.readouterr().err
    with pytest.raises(SystemExit) as error:
        cli.main(["python-hyper/h11", "--saved", "--tui"])
    assert error.value.code == 2


def test_not_found_exit(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    def missing(*args: Any, **kwargs: Any) -> Any:
        raise LookupError("GitHub returned 404", 404)

    monkeypatch.setattr(cli, "assess_repository", missing)
    assert cli.main(["missing/repo", "--json"]) == 4
    assert json.loads(capsys.readouterr().out)["status"] == "error"


def test_tui_paging_resize_and_another_repository(monkeypatch: pytest.MonkeyPatch) -> None:
    keys = iter(["6", "n", "p", "r", "q"])
    monkeypatch.setattr(tui, "read_key", lambda: next(keys))
    monkeypatch.setattr(tui.subprocess, "run", lambda *args, **kwargs: None)
    monkeypatch.setattr(tui.shutil, "get_terminal_size", lambda _: os.terminal_size((70, 25)))
    monkeypatch.setattr("builtins.input", lambda _: "BurntSushi/ripgrep")
    looked_up = []

    def lookup(repo: str) -> dict[str, Any]:
        looked_up.append(repo)
        return assess_repository(repo, saved=True)

    with contextlib.redirect_stdout(io.StringIO()) as output:
        tui.run_tui(assess_repository("python-hyper/h11", saved=True), lookup, lambda repo: f"repocheck {repo}")
    assert looked_up == ["BurntSushi/ripgrep"]
    assert "Page 2/" in output.getvalue()
    assert "burntsushi/ripgrep" in output.getvalue()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("status", "body", "expected"),
    [
        (200, [], "no_published_releases"),
        (200, [{"published_at": "2026-01-01T00:00:00Z", "html_url": "https://github.com/a/b/releases/1"}], "measured"),
        (403, {}, "unavailable"),
    ],
)
async def test_release_collection_states(
    monkeypatch: pytest.MonkeyPatch,
    status: int,
    body: Any,
    expected: str,
) -> None:
    responses = iter([(200, {"id": 1, "full_name": "a/b"}), (status, body), (200, []), (200, [])])

    class Response:
        def __init__(self, code: int, payload: Any) -> None:
            self.status, self.payload = code, payload

        async def __aenter__(self) -> Any:
            return self

        async def __aexit__(self, *args: Any) -> None:
            pass

        async def json(self) -> Any:
            return self.payload

    class Session:
        async def __aenter__(self) -> Any:
            return self

        async def __aexit__(self, *args: Any) -> None:
            pass

        def get(self, url: str) -> Response:
            assert url.startswith("https://api.github.com/repos/a/b")
            return Response(*next(responses))

    monkeypatch.setattr(metadata.aiohttp, "ClientSession", lambda **kwargs: Session())
    result = await metadata.fetch_metadata("a/b")
    assert result["release"]["status"] == expected


def test_interactive_entry_without_args(monkeypatch: pytest.MonkeyPatch) -> None:
    class Terminal(io.StringIO):
        def isatty(self) -> bool:
            return True

    entered = iter(["invalid", "https://github.com/python-hyper/h11"])
    monkeypatch.setattr("sys.stdin", Terminal())
    monkeypatch.setattr("sys.stdout", Terminal())
    monkeypatch.setattr("builtins.input", lambda _: next(entered))
    monkeypatch.setattr(
        cli, "assess_repository", lambda *args, **kwargs: assess_repository("python-hyper/h11", saved=True)
    )
    observed = []
    monkeypatch.setattr(cli, "run_tui", lambda result, *args: observed.append(result["repo"]))
    assert cli.main([]) == 0
    assert observed == ["python-hyper/h11"]
