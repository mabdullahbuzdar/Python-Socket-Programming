import socket
import threading

HOST = "127.0.0.1"
PORT = 8080


def receive_messages(client_socket):
    """Receive messages from the server continuously."""
    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                print("\nServer disconnected.")
                break

            message = data.decode()

            print(f"\nServer: {message}")

            if message.lower() == "exit":
                print("Chat ended.")
                break

        except ConnectionResetError:
            print("\nServer disconnected.")
            break

        except Exception as e:
            print(f"\nError receiving message: {e}")
            break


def send_messages(client_socket):
    """Send messages to the server continuously."""
    while True:
        try:
            message = input("Client: ")

            client_socket.send(message.encode())

            if message.lower() == "exit":
                print("Chat ended.")
                break

        except (ConnectionResetError, BrokenPipeError):
            print("\nServer disconnected.")
            break

        except Exception as e:
            print(f"\nError sending message: {e}")
            break


# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("=" * 40)
print("       TCP CHAT CLIENT")
print("=" * 40)

print(f"Connecting to {HOST}:{PORT}...")

try:
    # Connect to server
    client_socket.connect((HOST, PORT))

    print("\nConnected to server!")
    print("You can start chatting now.")
    print("Type 'exit' to close the chat.\n")

except ConnectionRefusedError:
    print("\nCould not connect to server.")
    print("Make sure the server is running first.")
    client_socket.close()
    exit()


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

# Close socket
client_socket.close()

print("\nClient stopped.")