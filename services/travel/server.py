import http.server
import json
import os
import urllib.parse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, "..", "..", ".env")


def load_env(path):
    env = {}
    if os.path.exists(path):
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    return env


class TravelHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/config":
            env = load_env(ENV_PATH)
            data = {
                "tomtomApiKey": env.get("TOMTOM_API_KEY", ""),
                "timezone": env.get("TIMEZONE", "Europe/London"),
            }
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(data).encode("utf-8"))
            return
        super().do_GET()


if __name__ == "__main__":
    port = 3002
    print(f"Travel & Maps running at http://localhost:{port}/")
    http.server.HTTPServer(("0.0.0.0", port), TravelHandler).serve_forever()
