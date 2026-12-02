from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


class HolaMundoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"chao" if urlsplit(self.path).path == "/hola" else b"hola mundo"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8080), HolaMundoHandler)
    print("Servidor HTTP escuchando en el puerto 8080", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
