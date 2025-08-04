import socket
import threading
import os
import mimetypes

HOST = '127.0.0.1'
PORT = 5000

def handle_client(client_conn):
    try:
        request = client_conn.recv(1024).decode('utf-8')
        print(f"Received request:\n{request}")

        request_line = request.splitlines()[0]
        path = request_line.split()[1]

        if path == '/':
            path = '/index.html'

        file_path = 'static' + path
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                body = f.read()

            content_type = mimetypes.guess_type(file_path)[0] or 'application/octet-stream'
            response_headers = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}\r\n\r\n".encode()
            client_conn.sendall(response_headers + body)
        else:
            body = b"<h1>404 Not Found</h1>"
            response = b"HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\n\r\n" + body
            client_conn.sendall(response)

    except Exception as e:
    finally:
        client_conn.close()


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"🚀 Server running at http://{HOST}:{PORT}")

    while True:
        client_conn, _ = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(client_conn,))
        thread.start()

if __name__ == "__main__":
    start_server()
