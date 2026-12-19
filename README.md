# TCP Client-Server Communication Using Python(Week-1A)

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

M.VAMSHI




# Python Socket Programming – Client Server Communication(Week-1B)

## 📌 Project Description

This project demonstrates client-server communication using Python socket programming. It uses TCP (Transmission Control Protocol) to establish communication between a server and a client.

The project contains three Python programs:
1. `serverhello.py` – Server-side program.
2. `clienthello.py` – Client-side program.
3. `Thread-hello.py` – Server and client communication using multithreading.

## 🎯 Objectives

- To understand socket programming in Python.
- To establish TCP communication between client and server.
- To send and receive messages between two systems.
- To understand multithreading in client-server communication.

## 🛠️ Technologies Used

- Python 3
- Socket Programming
- TCP Protocol
- Threading Module

## 📂 Project Structure

```text
Python-Socket-Programming/
│
├── serverhello.py
├── clienthello.py
├── Thread-hello.py
└── README.md
```

## 📄 File Description

### 1. serverhello.py

- Creates a TCP socket.
- Binds the server to IP address `127.0.0.1` and port `12345`.
- Listens for incoming client connections.
- Receives messages from the client.
- Sends `"Hello from Server"` as a response.

### 2. clienthello.py

- Creates a TCP client socket.
- Connects to the server.
- Sends `"Hello from Client"` to the server.
- Receives and displays the server response.

### 3. Thread-hello.py

- Uses Python's `threading` module.
- Runs the server in a separate thread.
- Runs the client in the main thread.
- Demonstrates communication between server and client within a single program.

## ⚙️ Requirements

- Python 3 installed on your system.
- VS Code or any Python-supported editor.
- Windows PowerShell or Command Prompt.

No external libraries are required because `socket` and `threading` are built-in Python modules.

## ▶️ How to Execute

### Method 1: Separate Server and Client

**Step 1: Run the Server**

Open the first terminal and execute:

```bash
python3 serverhello.py
```

**Step 2: Run the Client**

Open another terminal and execute:

```bash
python3 clienthello.py
```

### Method 2: Using Threading

Run the following command in a single terminal:

```bash
python3 Thread-hello.py
```

The program automatically starts the server in a separate thread and executes the client in the main thread.

## 📤 Expected Output

### Server Side

```text
Server started. Listening on 127.0.0.1:12345
Connection established with ('127.0.0.1', ...)
Received from client: Hello from Client
```

### Client Side

```text
Received from server: Hello from Server
```

### Threading Program

```text
Server started. Listening...
Connection established with ('127.0.0.1', ...)
Received from client: Hello from Client
Received from server: Hello from Server
```

## 📚 Concepts Learned

- Socket creation
- TCP communication
- Client-server architecture
- IP address and port number
- Sending and receiving data
- Multithreading in Python
- Connection handling

## 🚀 Conclusion

This project helps understand the basic concepts of Python socket programming and TCP client-server communication. It also demonstrates how multithreading allows the server and client to run concurrently within a single Python program.

## 👨‍💻 Author

**M.VAMSHI**



# Caesar Cipher Encryption Using Python(Week-5)

## Project Description

This project implements the Caesar Cipher encryption technique using Python. Caesar Cipher is a simple encryption method in which each letter in the original message is shifted forward by a fixed number of positions in the alphabet.

In this program, the shift value is 4. The program encrypts uppercase and lowercase English letters.

## Objectives

- To understand the Caesar Cipher encryption technique.
- To implement text encryption using Python.
- To learn how ASCII values are used to shift characters.
- To understand Python functions, loops, and conditional statements.

## Technologies Used

- Python 3
- Built-in Python functions: `ord()` and `chr()`

## Requirements

- Python 3 installed on the system.
- VS Code or any Python-supported editor.
- No external libraries are required.

## Program Description

The program defines an `encrypt()` function that accepts a text message and a shift value.

It traverses each character in the input message and shifts it forward according to the given shift value. The `ord()` function converts characters into ASCII values, while the `chr()` function converts ASCII values back into characters.

The modulo operator `% 26` ensures that the letters remain within the English alphabet.

## How to Execute

Save the Python program as `caesar.py`.

Open the terminal and execute:

```bash
python3 caesar.py
```

## Expected Output

```text
Text  : ATTACKATONCE
Shift : 4
Cipher: EXXEGOEXSRGI
```

## Example

- Original Text: ATTACKATONCE
- Shift Value: 4
- Encrypted Text: EXXEGOEXSRGI

Each letter is shifted four positions forward in the English alphabet.

For example:
- A → E
- T → X
- C → G
- K → O

## Concepts Learned

- Caesar Cipher Encryption
- ASCII Values
- Python Functions
- For Loops
- If-Else Conditions
- String Handling
- Modulo Operation

## Conclusion

This project demonstrates the basic working of the Caesar Cipher encryption technique using Python. It helps understand simple encryption methods and the fundamental programming concepts used in cryptography.

**Note:** Caesar Cipher is an educational encryption technique and should not be used to protect sensitive information.

## Author

**M.VAMSHI**



# Hill Cipher Encryption Using Python(Week-06)

## Project Description

This project implements the Hill Cipher encryption technique using Python. The Hill Cipher is a classical encryption method that uses matrix multiplication to encrypt a message.

This program uses a 3x3 key matrix and encrypts a three-letter plaintext message. The key is converted into numerical values, multiplied by the message vector, and the result is calculated modulo 26 to generate the ciphertext.

## Objectives

- To understand the Hill Cipher encryption technique.
- To learn how matrix multiplication is used in cryptography.
- To implement encryption using Python.
- To understand character-to-number conversion using ASCII values.
- To learn the use of functions, loops, and lists in Python.

## Technologies Used

- Python 3
- Matrix Operations
- Built-in Python functions: `ord()` and `chr()`

## Project Structure

```text
Hill-Cipher/
│
├── hill-cipher.py
└── README.md
```

## Requirements

- Python 3 installed on your system.
- VS Code or any Python-supported editor.
- No external libraries are required.

## Program Description

The program uses a 3x3 key matrix to encrypt a three-character message.

1. The `getKeyMatrix()` function converts the nine-character key into a 3x3 matrix.
2. The message is converted into a numerical column vector.
3. The `encrypt()` function multiplies the key matrix by the message vector.
4. Each result is calculated modulo 26.
5. The numerical values are converted back into letters to produce the ciphertext.

## How to Execute

Save the Python program as `hill-cipher.py`.

Open the terminal in the project folder and execute:

```bash
python3 hill-cipher.py
```

## Sample Input

```text
Plaintext: ACT
Key: GYBNQKURP
```

## Expected Output

```text
Ciphertext: POH
```

## Concepts Learned

- Hill Cipher Encryption
- Matrix Representation
- Matrix Multiplication
- Modulo 26 Operation
- ASCII Value Conversion
- Python Functions
- Loops and Lists
- Basic Cryptography

## Conclusion

This project demonstrates the working of the Hill Cipher encryption technique using Python. It explains how matrix multiplication and modulo operations can be used to convert plaintext into ciphertext. It helps in understanding the application of mathematical concepts in cryptography.

**Note:** This is a basic educational implementation. It supports three-letter messages and a nine-character key. The key is not checked for invertibility because this program performs encryption only.

## Author

**M.VAMSHI**



# Playfair Cipher Decryption Using Python(Week-07)

## Project Description

This project implements the Playfair Cipher decryption technique using Python. The Playfair Cipher is a classical encryption technique that uses a 5x5 key matrix to encrypt and decrypt pairs of letters.

This program uses the key `Monarchy` to generate the 5x5 key table and decrypts the given ciphertext `gatlmzclrqtx` into its original plaintext.

The letters `i` and `j` share one position in the key table because the Playfair Cipher uses a 5x5 matrix for the 26-letter English alphabet.

## Objectives

- To understand the Playfair Cipher decryption technique.
- To generate a 5x5 key matrix using a given key.
- To decrypt ciphertext using pairs of letters.
- To understand row, column, and rectangle rules.
- To learn Python functions, loops, lists, and string handling.

## Technologies Used

- Python 3
- Built-in Python string and character functions

## Project Structure

```text
Playfair-Cipher/
│
├── playfair-cipher.py
└── README.md
```

## Requirements

- Python 3 installed on your system.
- VS Code or any Python-supported editor.
- No external libraries are required.

## Program Description

The program decrypts a message using the Playfair Cipher technique.

1. The `toLowerCase()` function converts the key and ciphertext into lowercase.
2. The `removeSpaces()` function removes spaces from the input.
3. The `generateKeyTable()` function creates a 5x5 key matrix using the given key.
4. The `search()` function finds the row and column positions of each pair of letters.
5. The `mod5()` function performs modulo 5 calculations to keep positions within the matrix.
6. The `decrypt()` function applies the Playfair Cipher decryption rules:
   - Same row: Move one position to the left.
   - Same column: Move one position upward.
   - Rectangle: Exchange the columns of the two letters.
7. The decrypted characters are combined to produce the plaintext.

## How to Execute

Save the Python program as `playfair-cipher.py`.

Open the terminal in the project folder and execute:

```bash
python3 playfair-cipher.py
```

## Expected Output

```text
Key text: Monarchy
Cipher text: gatlmzclrqtx
Deciphered text: instruments
```

## Concepts Learned

- Playfair Cipher Decryption
- 5x5 Key Matrix Generation
- Substitution Cipher
- Row and Column Operations
- Rectangle Rule
- Modulo Operation
- Python Functions
- Loops and Lists
- String Manipulation

## Conclusion

This project demonstrates the Playfair Cipher decryption technique using Python. It explains how a 5x5 key matrix and pairs of ciphertext letters are used to recover the plaintext. It helps understand classical cryptography and the use of matrix-based techniques in information security.

**Note:** This is a basic educational implementation of classical cryptography and should not be used to protect sensitive information.

## Author

**M.VAMSHI**



# Data Encryption and Decryption Using DES in Python(Week-08)

## Project Description

This project implements Data Encryption Standard (DES) encryption and decryption using Python. DES is a symmetric-key encryption algorithm that uses the same secret key for both encryption and decryption.

This program uses the PyCryptodome library to encrypt the message `Hello, DES!` using DES in CBC mode and then decrypts it to obtain the original message.

## Objectives

- To understand the DES encryption algorithm.
- To perform data encryption using a secret key.
- To perform decryption using the same key.
- To understand CBC mode of operation.
- To learn padding and unpadding techniques.
- To understand symmetric-key cryptography.

## Technologies Used

- Python 3
- PyCryptodome Library

## Project Structure

```text
Data-Encryption/
│
├── data-encryption.py
└── README.md
```

## Requirements

- Python 3 installed on your system.
- VS Code or any Python-supported editor.
- PyCryptodome library.

## Installation of PyCryptodome

Install PyCryptodome using the following command:

```bash
python -m pip install pycryptodome
```

### Expected Installation Output

```text
Collecting pycryptodome
Downloading pycryptodome-3.x.x...
Installing collected packages: pycryptodome
Successfully installed pycryptodome-3.x.x
```

*Note: The version number and installation messages may differ depending on the Python environment and installed package version.*

### What Happens When We Install PyCryptodome?

1. Python downloads the PyCryptodome package from PyPI.
2. The package is installed into the Python environment.
3. It provides cryptographic modules and functions for encryption and decryption.
4. It allows us to import modules such as `Crypto.Cipher.DES` and `Crypto.Util.Padding`.
5. It provides support for cryptographic algorithms such as AES, DES, RSA, and other security-related operations.
6. After installation, we can use these modules in Python programs without writing the encryption algorithms from scratch.

**Note:** Installing PyCryptodome does not automatically encrypt files or data. It only makes the cryptographic tools available for use in Python programs.

## Program Description

The program performs encryption and decryption using the DES algorithm.

1. The `Crypto.Cipher.DES` module is used to perform DES encryption and decryption.
2. The `pad()` function adds padding to make the data a multiple of the DES block size.
3. The secret key `12345678` is used for encryption and decryption.
4. CBC mode is used to encrypt the plaintext.
5. The `encrypt()` function converts the original message into encrypted data.
6. The `binascii.hexlify()` function converts encrypted data into hexadecimal format.
7. The `decrypt()` function converts encrypted data back into the original message.
8. The `unpad()` function removes the extra padding bytes.

## How to Execute

**Step 1:** Save the Python program as `data-encryption.py`.

**Step 2:** Open the terminal in the project folder.

**Step 3:** Install PyCryptodome:

```bash
python -m pip install pycryptodome
```

**Step 4:** Run the Python program:

```bash
python data-encryption.py
```

## Expected Program Output

```text
Encrypted: <hexadecimal encrypted data>
Decrypted: Hello, DES!
```

The encrypted hexadecimal value changes each time because a new random Initialization Vector (IV) is generated.

## Concepts Learned

- Data Encryption Standard (DES)
- Symmetric Key Cryptography
- CBC Mode
- Initialization Vector (IV)
- Encryption and Decryption
- Padding and Unpadding
- Hexadecimal Conversion
- Python Cryptography Library

## Conclusion

This project demonstrates how to encrypt and decrypt data using the DES algorithm in Python. It explains the use of a secret key, CBC mode, padding, and initialization vectors. The project also explains how installing PyCryptodome provides the required cryptographic tools for Python programming.

**Note:** DES is an outdated and insecure encryption algorithm. This implementation is intended for educational purposes only and should not be used to protect sensitive information.

## Author

**M.VAMSHI**
