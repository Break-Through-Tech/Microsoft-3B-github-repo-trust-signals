import { useState } from "react";
import { investigate } from "./api/github.js";
import { parseRepoInput } from "./lib/parseInput.js";
import { ReportView } from "./components/Report.jsx";
import { Findings } from "./components/Findings.jsx";

export default function App() {
  const [input, setInput] = useState("");
  const [token, setToken] = useState(() => {
    try {
      return sessionStorage.getItem("ord-token") || "";
    } catch {
      return "";
    }
  });
  const [status, setStatus] = useState("idle");
  const [progress, setProgress] = useState("");
  const [error, setError] = useState("");
  const [report, setReport] = useState(null);
  const [view, setView] = useState("tool");
  const [saved, setSaved] = useState(true);

  async function run(fullName) {
    setStatus("loading");
    setError("");
    setProgress(saved ? "Reading saved evidence and the packaged model" : "Reading GitHub metadata and saved model inputs");
    const trimmedToken = token.trim();
    try {
      if (trimmedToken) sessionStorage.setItem("ord-token", trimmedToken);
      else sessionStorage.removeItem("ord-token");
    } catch {
      // The tab can still check public repositories if storage is blocked.
    }
    try {
      const next = await investigate([fullName], {
        token: trimmedToken || undefined,
        label: fullName,
        onProgress: setProgress,
        saved,
      });
      setReport(next);
      setStatus("ready");
    } catch (err) {
      setStatus(report ? "ready" : "idle");
      setError(err?.message || "The request to GitHub failed.");
    }
  }

  function onSubmit(event) {
    event.preventDefault();
    const parsed = parseRepoInput(input);
    if (parsed.error) {
      setError(parsed.error);
      return;
    }
    setInput(parsed.fullName);
    run(parsed.fullName);
  }

  return (
    <div className="page">
      <nav className="nav" aria-label="Sections">
        <div className="nav-links">
          <button type="button" aria-current={view === "tool" ? "page" : undefined} onClick={() => setView("tool")}>
            Detector
          </button>
          <button type="button" aria-current={view === "findings" ? "page" : undefined} onClick={() => setView("findings")}>
            Team findings
          </button>
        </div>
        <div className="team-mark" aria-label="Microsoft 3B team" title="Microsoft 3B">
          <span className="die">
            <span className="die-face die-front"><span>M</span>3B</span>
            <span className="die-face die-back" aria-hidden="true" />
            <span className="die-face die-right" aria-hidden="true"><i /><i /><i /></span>
            <span className="die-face die-left" aria-hidden="true" />
            <span className="die-face die-top" aria-hidden="true" />
            <span className="die-face die-bottom" aria-hidden="true" />
          </span>
        </div>
      </nav>

      {view === "findings" ? (
        <Findings />
      ) : (
      <>
      <header className="mast">
        <p className="wordmark">Original Repo Detector</p>
        <h1>Where does this repository sit?</h1>
        <div className="lede">
          <p>
            Paste <strong>owner/name</strong> or a github.com link to inspect the model assessment, repository relationships, and supporting evidence.
          </p>
        </div>
        <label><input type="checkbox" checked={saved} onChange={(event) => setSaved(event.target.checked)} /> Use packaged historical evidence</label>
        <p>Model inputs are saved measurements. Live mode refreshes repository metadata and release-state evidence.</p>
      </header>

      <form className="finder" onSubmit={onSubmit}>
        <label htmlFor="repo">Repository</label>
        <div className="finder-row">
          <input
            id="repo"
            name="repo"
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="owner/name or https://github.com/owner/name"
            autoComplete="off"
            spellCheck="false"
          />
          <button type="submit" disabled={status === "loading"}>
            {status === "loading" ? "Checking" : "Check"}
          </button>
        </div>
        <details className="token">
          <summary>GitHub token, optional</summary>
          <p>Public repositories work without one. A token raises the hourly limit and stays in this browser tab.</p>
          <input
            type="password"
            value={token}
            onChange={(event) => setToken(event.target.value)}
            placeholder="github_pat_…"
            autoComplete="off"
            aria-label="GitHub personal access token"
          />
        </details>
        {error ? <p className="form-error">{error}</p> : null}
        {status === "loading" ? <p className="progress">{progress}</p> : null}
      </form>

      {report ? <ReportView report={report} /> : null}
      </>
      )}
    </div>
  );
}
