import socket
import threading

def handle_client(client_socket):
    while True:
        command = input("Enter command (or type 'exit' to quit): ")
        if command.lower() == 'exit':
            client_socket.send(b'exit')
            print("[+] Closing connection")
            break

        if command.strip() == "":
            print("Command cannot be empty.")
            continue

        client_socket.send(command.encode())
        response = client_socket.recv(4096).decode()
        print(f"Output:\n{response}")

    client_socket.close()

def start_server(host='127.0.0.1', port=8081):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(1)
    print(f"[+] Listening on {host}:{port}")

    client_socket, address = server.accept()
    print(f"[+] Connection from {address}")

    handle_client(client_socket)

    server.close()

if __name__ == "__main__":
    start_server()