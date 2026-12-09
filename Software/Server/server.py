# Import the socket library to access TCP sockets and IP addressing
import socket 
# Import time module library to timestamp inputs and outputs
import time
from datetime import datetime

# Function used to generate formatted timestamps
def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Identify the IP address of this device
device_ip = socket.gethostbyname(socket.gethostname())
print(f"\n[{timestamp()}] Server device IP address: {device_ip}")

# Server configuration settings
HOST = "0.0.0.0" # Listen on all available network interfaces
PORT = 5000      # TCP port server will listen on

# This prevents crashes if accept() fails before assignment
client_socket = None

# Create a TCP socket 
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # Use IPv4 addressing and TCP communication
# Bind the socket to the host and port
server_socket.bind((HOST,PORT)) # Bind to tuple containing Host and Port details

# Put the server into listening mode, awaiting client communication
server_socket.listen()
# Prevent server from waiting forever, set to 30 seconds for simulation purposes
server_socket.settimeout(30)

print("------------------------")
print(f"[{timestamp()}]\nTCP Server Started")
print(f"Listening on port {PORT}")
print("Waiting for client connection...")
print("------------------------")

# Accept incoming client connection
try:
    # Pause the server and wait for a client to connect
    client_socket, client_address = server_socket.accept() # When client connects, a new communication socket is created that is tied specifically to the client
    print(f"[{timestamp()}] Client connected from IP {client_address[0]} on port {client_address[1]} \n")       # Shows client IP and Port (client port is dynamic)

    # Recieve data safely
    try:

        # Prevent server from waiting forever for client data
        client_socket.settimeout(30)
        # Recieve data sent by client
        data = client_socket.recv(1024) # Buffer size set to 1024 bytes

        # Check if client closed connection gracefully
        if not data:
            print(f"[{timestamp()}] Client closed the connection without sending data.\n")

        # Otherwise process normally
        else:
            print(f"[{timestamp()}] Message received from client:", data.decode())
            # Send acknowlegement to client for data recieved
            client_socket.send(b"Message received successfully.") # Convert python string to bytes when responding to client
            print(f"[{timestamp()}] Acknowledgement sent to client: 'Message received successfully'.")

    # Handle timeout if client connects but sends no data
    except socket.timeout:
        print(f"[{timestamp()}] Error: Client did not send data within timeout period.")
    # Handle abrupt client disconnection
    except ConnectionResetError:
        print(f"[{timestamp()}] Error: Client disconnected abruptly.")
    # Handle other recieve/send errors
    except Exception as e:
        print(f"[{timestamp()}] Error during receive/send:", e)

# Handles server listening timeout error
except socket.timeout:
    print(f"[{timestamp()}] Error: No client connection received within timeout period.")

# Handle connection accept errors
except Exception as e:
    print(f"[{timestamp()}] Error accepting client connection:", e)

# Close the socket connection cleanly regardless of whether the operation succeeded or failed
finally:
    # In the event that server_socket.accept() fails, otherwise safely close client socket
    if client_socket is not None:
        try:
            # Close communication
            client_socket.close() # This closes the new specific client socket created above
            print(f"[{timestamp()}] Client socket closed.")
        except Exception as e:
            # Log any unexpected cleanup failure
            print(f"[{timestamp()}] Error closing client socket:", e)

    server_socket.close() # This closes the socket connection on the server side
    print (f"[{timestamp()}] Server socket closed.\n")
    
