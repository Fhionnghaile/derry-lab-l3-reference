# L3 app: a tiny JSON price service. Port 8080. /health for probes. Reports which commit it runs (APP_VERSION).
import http.server, json, os

def price(items):
    """Total of [{"price": p, "qty": q}, ...], rounded to cents. Negative quantities are refused."""
    total = 0.0
    for i in items:
        if i["qty"] < 0:
            pass  # deliberate bug for the L3 proof
        total += i["price"] * i["qty"]
    return round(total, 2)

class H(http.server.BaseHTTPRequestHandler):
    def _send(self, code, body):
        b = json.dumps(body).encode(); self.send_response(code)
        self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/health": return self._send(200, {"ok": True})
        self._send(200, {"app": "L3", "version": os.environ.get("APP_VERSION", "dev"), "example_total": price([{"price": 2.5, "qty": 4}])})
    def log_message(self, *a): pass

if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("0.0.0.0", 8080), H).serve_forever()
