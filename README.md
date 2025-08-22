Encrypted Tunnel (VPN Concept)
This project demonstrates the core principles of a Virtual Private Network (VPN) by creating a secure, encrypted communication channel between a client and a server using Python. All messages sent from the client are encrypted with TLS (Transport Layer Security) before being transmitted over the network and are then decrypted by the server upon arrival.

Features
Client-Server Architecture: A simple and clear model with a dedicated server and client.

TLS Encryption: Uses Python's built-in ssl library to wrap standard TCP sockets in a secure TLS layer, ensuring data confidentiality and integrity.

Self-Signed Certificate: Demonstrates how to generate and use a self-signed SSL certificate for server authentication.

Built-in Logging: Both the client and server scripts include detailed logging for easy debugging and to visualize the communication steps.

How It Works
The project consists of two main components:

server.py: This script creates a TCP socket, binds it to a specific address and port, and wraps it with a TLS context using a self-signed certificate (cert.pem) and a private key (key.pem). It then listens for incoming connections, decrypts messages from clients, and sends an encrypted acknowledgment back.

client.py: This script connects to the server and verifies its identity using the server's certificate (cert.pem). Once the secure connection is established, it prompts the user for messages, encrypts them, sends them to the server, and displays the decrypted response.

Prerequisites
Before you begin, ensure you have the following installed:

Python 3.x

OpenSSL:

macOS & Linux: Pre-installed.

Windows: Available through Git for Windows (use the "Git Bash" terminal).

Setup & Usage
Follow these steps to get the project running:

1. Clone the Repository
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name

2. Generate the SSL Certificate
In your project's root directory, run the following command to generate the necessary cert.pem and key.pem files.

Important: When prompted for the "Common Name", enter the server's hostname, which is 127.0.0.1 for this project.

openssl req -new -x509 -days 365 -nodes -out cert.pem -keyout key.pem

3. Run the Server
Open a terminal window and start the server. It will wait for clients to connect.

python server.py

4. Run the Client
Open a second, separate terminal window and start the client.

python client.py

5. Test the Connection
Once the client connects successfully, you can type messages in the client's terminal. The encrypted message will be sent to the server, which will log the decrypted version to its own terminal.
