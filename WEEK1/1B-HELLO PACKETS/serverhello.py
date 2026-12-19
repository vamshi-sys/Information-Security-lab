
import socket

HOST = '127.0.0.1'
PORT = 12345

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print("Server started. Waiting for client...")

    while True:
        conn, addr = server_socket.accept()
        print("Connection established with", addr)

        data = conn.recv(1024).decode('utf-8')
        if data:
            print("Received from client:", data)

        conn.sendall("Hello from Server".encode('utf-8'))
        conn.close()
        break

    server_socket.close()

start_server()
