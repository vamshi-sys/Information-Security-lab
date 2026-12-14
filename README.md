# TCP Client-Server Communication Using Python(WEEK-01)

## Project Overview

This project demonstrates TCP client-server communication using Python
socket programming. The client connects to the server through a TCP
connection, sends a message (`hello`), and receives a response from the
server.

The server listens for incoming client connections, receives messages,
and sends a welcome response back to the client.

## Features

-   Establishes communication using TCP sockets.
-   Uses Python's built-in `socket` module.
-   Connects the client and server through the localhost IP address
    (`127.0.0.1`).
-   Sends messages from the client to the server.
-   Sends a response from the server to the client.
-   Displays received messages in the terminal.

## Technologies Used

-   **Programming Language:** Python
-   **Networking Protocol:** TCP (Transmission Control Protocol)
-   **Library:** Python `socket` module

## Project Structure

``` text
TCP-Client-Server/
├── client.py
├── server.py
└── README.md
```

## Requirements

-   Python 3 installed on your system.
-   A terminal or command prompt.
-   No external Python packages are required.

## How to Run the Project

### Step 1: Clone the Repository

``` bash
git clone <your-repository-url>
```

### Step 2: Open the Project Folder

``` bash
cd TCP-Client-Server
```

### Step 3: Start the Server

Open a terminal and execute:

``` bash
python server.py
```

The server starts listening for client connections on `127.0.0.1:65432`.

### Step 4: Start the Client

Open another terminal in the same project folder and execute:

``` bash
python client.py
```

The client connects to the server, sends the message `hello`, and
receives the server's response.

**Important:** Always start the server before running the client.

## Expected Output

### Server Terminal

``` text
Server started. Listening on 127.0.0.1:65432
Waiting for a connection...
Connected by ('127.0.0.1', <client-port>)
Received from client: hello
Connection closed by client
```

### Client Terminal

``` text
Received from server: Connection established! Welcome to the server
```

## Working Principle

1.  The server creates a TCP socket.
2.  The server binds the socket to IP address `127.0.0.1` and port
    `65432`.
3.  The server listens for incoming client connections.
4.  The client creates a TCP socket and connects to the server.
5.  The client sends the message `hello`.
6.  The server receives and displays the message.
7.  The server sends a welcome response to the client.
8.  The client receives and displays the response.
9.  The connection is closed after communication.

## Applications

-   Understanding TCP communication.
-   Learning socket programming in Python.
-   Client-server application development.
-   Basic network communication experiments.

## Limitations

-   The server uses localhost, so the client and server must run on the
    same machine.
-   The server accepts one client connection per execution.
-   The communication uses a fixed message and response.

## Future Enhancements

-   Support multiple clients simultaneously.
-   Allow users to send custom messages.
-   Add a graphical user interface.
-   Implement error handling for connection failures.
-   Support communication between different computers over a network.

## Author

**Your Name**

## License

This project is intended for educational and learning purposes.
