"""Local HTTP adapter around the exact same Python assessment function."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from typing import Any

from gh_signals.assessment import LookupError, assess_repository


def assess_request(payload: dict[str, Any], token: str | None = None) -> dict[str, Any]:
    """Shared request contract for the website and regression tests."""
    if not isinstance(payload.get("repo"), str) or not isinstance(payload.get("saved", False), bool):
        raise ValueError("Request needs repo as text and saved as a Boolean.")
    features = payload.get("feature_document")
    if features is not None and not isinstance(features, dict):
        raise ValueError("feature_document must be an object.")
    return assess_repository(
        payload["repo"],
        saved=payload.get("saved", False),
        token=token or os.environ.get("GITHUB_TOKEN"),
        feature_document=features,
    )


class Handler(BaseHTTPRequestHandler):
    """Only a local, bounded assessment endpoint; never log tokens or request bodies."""

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _send(self, status: int, body: dict[str, Any]) -> None:
        content = json.dumps(body, allow_nan=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:
        """Return health status without authentication or a GitHub request."""
        if self.path == "/api/health":
            self._send(200, {"status": "ok", "schema_version": "1.0"})
        elif self.path == "/api/methodology":
            from gh_signals.references import registry

            self._send(200, {"schema_version": "1.0", "sources": registry()})
        else:
            self._send(404, {"error": "Use POST /api/assessment."})

    def do_POST(self) -> None:
        """Produce the full shared report; the browser only renders it."""
        if self.path != "/api/assessment":
            self._send(404, {"error": "Unknown endpoint."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 65536:
                raise ValueError("Request body must be between 1 and 65536 bytes.")
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("Request body must be a JSON object.")
            token = self.headers.get("X-GitHub-Token")
            self._send(200, assess_request(payload, token))
        except (ValueError, LookupError) as error:
            status = 404 if isinstance(error, LookupError) and error.status == 404 else 400
            self._send(status, {"schema_version": "1.0", "status": "error", "error": str(error)})
        except OSError:
            self._send(500, {"schema_version": "1.0", "status": "error", "error": "Packaged resources unavailable."})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Assessment API listening on http://127.0.0.1:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
