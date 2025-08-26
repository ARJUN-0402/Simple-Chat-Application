import socket

# Server settings
HOST = "127.0.0.1"
PORT = 5000

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    print(f"✅ Connected to server {HOST}:{PORT}")

    while True:
        # Send message
        msg = input("You: ")
        client_socket.sendall(msg.encode())

        # Receive reply
        data = client_socket.recv(1024).decode()
        if not data:
            break
        print(f"Server: {data}")

    client_socket.close()

if __name__ == "__main__":
    start_client()
