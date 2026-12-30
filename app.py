from http.server import BaseHTTPRequestHandler, HTTPServer

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        coupon, price = 5, 95
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"Current yield: {coupon/price:.2%}\n".encode())

HTTPServer(("", 8000), App).serve_forever()