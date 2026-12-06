import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = {
            "service": "user-service",
            "users": [
                {"id": 1, "name": "Thiru", "role": "Cloud Architect"},
                {"id": 2, "name": "Ananya", "role": "DevOps Engineer"}
            ]
        }
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

HTTPServer(("0.0.0.0", 5001), Handler).serve_forever()
