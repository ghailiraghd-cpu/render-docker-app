import os
from http.server import SimpleHTTPRequestHandler, HTTPServer

port = int(os.environ.get("PORT", 10000))
server = HTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler)
print(f"Server running on port {port}", flush=True)
server.serve_forever()
