import json
from http.server import BaseHTTPRequestHandler, HTTPServer

def get_orders_payload():
    return {
        "service": "order-service",
        "orders": [
            {"orderId": "ORD-101", "item": "CloudOps Pro", "status": "SHIPPED"},
            {"orderId": "ORD-102", "item": "Kubernetes Cluster", "status": "ACTIVE"}
        ]
    }

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(get_orders_payload()).encode())

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 5002), Handler).serve_forever()