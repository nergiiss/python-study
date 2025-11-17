from http.server import BaseHTTPRequestHandler, HTTPServer
from http import cookies

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            # Serve HTML page
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Set-Cookie", "visited=true; Max-Age=3600")
            self.end_headers()
            
            with open("index.html", "rb") as f:
                self.wfile.write(f.read())
        
        elif self.path == "/check":
            cookie_header = self.headers.get("Cookie")

            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()

            if cookie_header:
                self.wfile.write(f"You already have this cookie: {cookie_header}".encode())
            else:
                self.wfile.write(b"No cookies found. This is your first visit.")

server = HTTPServer(("localhost", 8080), Handler)
print("Server running on port 8080...")
server.serve_forever()
