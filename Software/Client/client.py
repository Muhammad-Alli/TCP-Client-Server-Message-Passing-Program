# Import socket module library needed to establish TCP connections
import socket
# Import time module library to timestamp inputs and outputs
import time
from datetime import datetime

# Function used to generate formatted timestamps
def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Server connection configuration parameters
SERVER_IP = input ("\nEnter IP address of the server: ") # IP address of the device running the server
SERVER_PORT = 5000                                       # Port chosen for communication between client-server must match

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # Use IPv4 addressing and TCP communication
# Prevent client from waiting forever during network operations
client_socket.settimeout(30)

# The try/except/finally block implemented to handle normal code execution and handle network errors safely (prevent system crashing):
try:
    # Display connection attempt message
    print("------------------------")
    print(f"[{timestamp()}]\nTCP Client Started")
    print(f"Connecting to server IP {SERVER_IP} on port {SERVER_PORT}...")
    print("------------------------")

    # Connect to server
    client_socket.connect((SERVER_IP, SERVER_PORT)) # Initiates 3-way handshake (SYN "Client: Want to establish TCP connection", SYN-ACK "Server: Recieved request and agree", ACK "Client: Acknowlegded. Connection established")
    print (f"[{timestamp()}] Successfully connected to server.\n")

    # Message to be sent
    message = input ("Enter message to send to server: ")

    # Prevent empty messages from being sent
    if not message.strip():
        print(f"[{timestamp()}] Error: Empty messages cannot be sent.")
        exit()

    # Send and print the message sent to server
    client_socket.send(message.encode())
    print(f"[{timestamp()}] Message sent to server:", message)

    # Recieve server acknowlegement message when server recieves client message
    reply = client_socket.recv(1024)
    
    # If server closed connection before sending reply
    if reply == b"":
        print(f"[{timestamp()}] Error: Server closed connection before sending a response.")
    else:
        # Display server reply
        print(f"[{timestamp()}] Reply from server:", reply.decode())

# Triggered when the server is not running or actively refuses the connection
except ConnectionRefusedError:
    print(f"[{timestamp()}] Error: Server is not running or connection was refused.")

# Triggered when the IP address or hostname is invalid (address resolution fails) 
except socket.gaierror:
    print(f"[{timestamp()}] Error: Invalid server address.")

# Triggered when a network operation exceeds timeout period
except socket.timeout:
    print(f"[{timestamp()}] Error: Connection or response timed out.")

# Generic fallback error prevents the system from crashing when their are any unexpected errors (occurs after timeout)
except Exception as e:
    print(f"[{timestamp()}] General Error: ", e)

# Close the socket connection cleanly regardless of whether the operation succeeded or failed
finally:
    # Close client socket
    client_socket.close()
    print(f"[{timestamp()}] client socket closed.\n")
