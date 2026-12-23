from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Server(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/profile":
            data = {
                "name": "Alex",
                "age": 25
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(data).encode())
        else:
            data = {"error": "Sorry, No Path"}
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write((json.dumps(data)+ "\n").encode())


server = HTTPServer(("127.0.0.1", 8000), Server)

print("Server running...")
server.serve_forever()