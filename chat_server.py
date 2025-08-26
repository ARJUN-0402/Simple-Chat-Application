import socket

# Server settings
HOST = "127.0.0.1"   # localhost
PORT = 5000          # port number

def start_server():
    # Create socket (IPv4, TCP)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print(f"🚀 Server started on {HOST}:{PORT}, waiting for connection...")

    conn, addr = server_socket.accept()
    print(f"✅ Connected with {addr}")

    while True:
        # Receive message from client
        data = conn.recv(1024).decode()
        if not data:
            break
        print(f"Client: {data}")

        # Send reply
        msg = input("You: ")
        conn.sendall(msg.encode())

    conn.close()

if __name__ == "__main__":
    start_server()
