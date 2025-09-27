import os
import sys
import http.server
import socketserver


HOSTNAME: str = "localhost"
PORT: int = 8001 if len(sys.argv) < 2 else int(sys.argv[1])


def main():
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer((HOSTNAME, PORT), http.server.SimpleHTTPRequestHandler)

    print(f"serving at http://{HOSTNAME}:{PORT}/")
    httpd.serve_forever()


if __name__ == "__main__":
    main()
