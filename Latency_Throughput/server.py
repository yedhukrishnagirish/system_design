from http.server import BaseHTTPRequestHandler, HTTPServer
import time

class Server(BaseHTTPRequestHandler):

    def do_GET(self):

        request_id = self.headers.get("X-Request-ID")

        print(f"Request {request_id} started")

        time.sleep(0.1)

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Completed")

        print(f"Request {request_id} finished")


server = HTTPServer(("127.0.0.1", 8000), Server)
server.serve_forever()