import socket
import threading

HOST = "127.0.0.1"
PORT = 8080


def receive_messages(client_socket):
    """Receive messages from the client continuously."""
    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                print("\nClient disconnected.")
                break

            message = data.decode()

            print(f"\nClient: {message}")

            if message.lower() == "exit":
                print("Chat ended.")
                break

        except ConnectionResetError:
            print("\nClient disconnected.")
            break

        except Exception as e:
            print(f"\nError receiving message: {e}")
            break


def send_messages(client_socket):
    """Send messages to the client continuously."""
    while True:
        try:
            message = input("Server: ")

            client_socket.send(message.encode())

            if message.lower() == "exit":
                print("Chat ended.")
                break

        except (ConnectionResetError, BrokenPipeError):
            print("\nClient disconnected.")
            break

        except Exception as e:
            print(f"\nError sending message: {e}")
            break


# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow reuse of the port
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Bind server
server_socket.bind((HOST, PORT))

# Listen
server_socket.listen(1)

print("=" * 40)
print("       TCP CHAT SERVER")
print("=" * 40)

print(f"Server listening on {HOST}:{PORT}")
print("Waiting for client connection...")

# Accept client
client_socket, client_address = server_socket.accept()

print("\nClient connected!")
print(f"Client address: {client_address}")
print("You can start chatting now.")
print("Type 'exit' to close the chat.\n")

# Create thread for receiving messages
receive_thread = threading.Thread(
    target=receive_messages,
    args=(client_socket,),
    daemon=True
)

# Start receiving thread
receive_thread.start()

# Main thread handles sending
send_messages(client_socket)

# Close sockets
client_socket.close()
server_socket.close()

print("\nServer stopped.")