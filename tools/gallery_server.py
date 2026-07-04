from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EVALUATIONS_PATH = ROOT / "data" / "evaluations.json"


class GalleryHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/evaluations":
            self.send_json(read_evaluations())
            return
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/evaluations":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", "0"))
        try:
            body = self.rfile.read(length).decode("utf-8")
            data = json.loads(body) if body else {}
            if not isinstance(data, dict):
                raise ValueError("evaluations payload must be an object")
            write_evaluations(data)
            self.send_json({"ok": True, "path": str(EVALUATIONS_PATH)})
        except Exception as exc:
            self.send_response(400)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": str(exc)}).encode("utf-8"))

    def send_json(self, data):
        payload = json.dumps(data, ensure_ascii=True, indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def read_evaluations():
    if not EVALUATIONS_PATH.exists():
        return {}
    return json.loads(EVALUATIONS_PATH.read_text(encoding="utf-8"))


def write_evaluations(data):
    EVALUATIONS_PATH.parent.mkdir(parents=True, exist_ok=True)
    EVALUATIONS_PATH.write_text(
        json.dumps(data, ensure_ascii=True, indent=2) + "\n",
        encoding="utf-8",
    )


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8000), GalleryHandler)
    print("Galeria Criativa server: http://localhost:8000/dashboard.html")
    print(f"Evaluations file: {EVALUATIONS_PATH}")
    server.serve_forever()


if __name__ == "__main__":
    main()
