from http.server import BaseHTTPRequestHandler, HTTPServer
import json

# Sample data
students = [
    {"id": 1, "name": "Rithi ma", "age": 20},
    {"id": 2, "name": "Arun", "age": 21}
]

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/students":
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(students).encode())

# Start server
server_address = ('', 8000)
httpd = HTTPServer(server_address, RequestHandler)
print("Server running on http://localhost:8000")
httpd.serve_forever()
