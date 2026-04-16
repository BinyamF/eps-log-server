from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/logs":
            with open("logs/app.log", "r") as f:
                data = f.read()

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(data.encode())

server = HTTPServer(("0.0.0.0", 8000), Handler)
server.serve_forever()
