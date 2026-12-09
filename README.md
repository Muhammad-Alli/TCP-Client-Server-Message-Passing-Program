# TCP Client-Server Message Passing Program

This project implements a simple TCP client-server message passing system in Python. The client and server run on separate devices connected to the same local network. The client establishes a TCP connection, sends a text message to the server and receives an acknowledgement before the connection is closed.

The project was developed to demonstrate TCP communication, socket programming and network error handling.

---

## Features

- TCP client-server communication between two devices over a local network.
- User-defined server IP address and text message.
- Server acknowledgement following receipt of a message.
- Timestamped connection, transmission and response messages.
- Input validation to prevent transmission of empty messages.
- Timeout protection.
- Exception handling for connection failures and unexpected disconnections.
- Automatic socket closure following successful execution or communication errors.

---

## Technologies Used

- Python 3
- Python `socket` and `datetime` standard-library modules
- TCP/IP (IPv4, TCP)
- Visual Studio Code

---

## How It Works

![Conceptual block diagram](images/conceptual-block-diagram.png)

1. The server creates an IPv4 TCP socket, binds to port 5000 on all available network interfaces and waits for a client connection.
2. The client prompts the user to enter the server's IP address and initiates the TCP connection. TCP establishes the connection through its three-way handshake.
3. The server accepts the connection and creates a separate communication socket for the session.
4. The client sends a text message, which the server receives and displays.
5. The server responds with `Message received successfully.` The client receives and displays the acknowledgement.
6. Both programs close their respective sockets after the message exchange.

The [client flowchart](images/client-flowchart.png) and [server flowchart](images/server-flowchart.png) illustrate the program logic and error-handling paths.

---

## Technical Highlights

- The server uses a listening socket and a separate communication socket for the accepted connection.
- Both programs use 30-second socket timeouts to prevent indefinite waiting during the configured network operations.
- The client checks for empty messages and handles connection refusal, invalid addresses, timeouts and missing responses.
- The server handles listening timeouts, receive timeouts, client disconnections and communication errors.
- Timestamped console output shows the sequence of events, while `finally` blocks close sockets during normal execution and handled errors.

---

## Getting Started

**Requirements:** Python 3 on both devices and a shared local network. Visual Studio Code is optional. No external Python packages are required.

**1. Start the server**

From the repository root, run:

```bash
cd Server
python server.py
```

Note the server IP address displayed in the terminal. The server listens on TCP port 5000.

**2. Start the client**

On the other device, from its copy of the repository root, run:

```bash
cd Client
python client.py
```

Enter the server IP address when prompted, followed by the message to send. The client displays the acknowledgement received from the server. On Windows, `py` can be used in place of `python` if configured.

---

## Screenshots

**Client-side execution**

![Client-side execution](images/client-execution.png)

The original test shows the client connecting to the server, transmitting the message `Hello`, receiving the acknowledgement and closing its socket.

**Server-side execution**

![Server-side execution](images/server-execution.png)

The server output shows the incoming connection, the received message, the acknowledgement and the closure of both server-side sockets.

---

## Notes

- Start the server before the client and establish the connection before the listening timeout expires.
- This implementation handles one client connection and one message exchange per execution.The programs must be restarted for another exchange.
- Both the client and server use a 1024-byte receive buffer and perform a single receive operation per message exchange. Therefore, messages exceeding 1024   
  bytes or requiring multiple receive operations will not be received in full.
- The demonstration uses unencrypted TCP communication.

---

## References

[Technical project report](Docs/Technical_Report.pdf) - includes the conceptual block diagram, flowcharts, pseudocode, source code and proof of execution.
