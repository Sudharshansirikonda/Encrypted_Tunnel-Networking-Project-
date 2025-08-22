# server.py
import socket
import ssl
import logging

# --- Configuration ---
HOST = '127.0.0.1'  # Listen on localhost. Use '0.0.0.0' to listen on all available interfaces.
PORT = 8443         # Port to listen on (non-privileged ports are > 1023)
CERTFILE = 'cert.pem' # Path to the server certificate
KEYFILE = 'key.pem'   # Path to the server's private key

def setup_logging():
    """Configures the logging module for detailed output."""
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - SERVER - %(levelname)s - %(message)s',
    )

def main():
    """
    Main function to set up and run the SSL/TLS server.
    """
    setup_logging()
    logging.info("Server starting up...")

    # Create a standard TCP/IP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    logging.debug("TCP socket created.")

    try:
        sock.bind((HOST, PORT))
        logging.debug(f"Socket bound to {HOST}:{PORT}.")

        sock.listen(5)
        logging.info(f"Listening for secure connections on {HOST}:{PORT}")

        # Create an SSL context to wrap the socket
        logging.debug("Creating SSL context.")
        context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        
        logging.debug(f"Loading certificate from '{CERTFILE}' and key from '{KEYFILE}'.")
        context.load_cert_chain(certfile=CERTFILE, keyfile=KEYFILE)
        logging.debug("Certificate and key loaded successfully.")

    except FileNotFoundError:
        logging.critical(f"Could not find '{CERTFILE}' or '{KEYFILE}'. Please generate them.")
        return
    except OSError as e:
        logging.critical(f"Could not bind to port {PORT}. Is it already in use? Error: {e}")
        return
    
    while True:
        try:
            logging.debug("Waiting for a new client connection...")
            client_socket, addr = sock.accept()
            logging.info(f"Accepted raw connection from {addr[0]}:{addr[1]}")

            # Wrap the client socket with SSL/TLS to create a secure channel
            logging.debug("Wrapping client socket with SSL/TLS for handshake...")
            secure_client_socket = context.wrap_socket(client_socket, server_side=True)
            logging.info("SSL/TLS handshake successful. Secure channel established.")

            # Handle the communication with the connected client
            handle_client(secure_client_socket)

        except ssl.SSLError as e:
            logging.error(f"SSL handshake failed: {e}")
        except KeyboardInterrupt:
            logging.info("Shutdown signal received. Closing server.")
            break
        except Exception as e:
            logging.error(f"An unexpected error occurred in the main loop: {e}")
            break

    sock.close()
    logging.debug("Server socket closed.")

def handle_client(secure_conn):
    """
    Handles the encrypted communication with a single client.
    """
    try:
        while True:
            logging.debug("Waiting to receive data from client...")
            data = secure_conn.recv(1024)
            if not data:
                logging.info("Client disconnected gracefully.")
                break
            
            logging.debug(f"Received {len(data)} bytes of encrypted data.")
            decrypted_message = data.decode('utf-8')
            logging.info(f"Decrypted message: '{decrypted_message}'")

            response = f"Server acknowledges receiving your message."
            logging.debug(f"Sending encrypted response: '{response}'")
            secure_conn.sendall(response.encode('utf-8'))
            logging.debug("Encrypted response sent to client.")

    except ssl.SSLError as e:
        logging.error(f"SSL error during communication: {e}")
    except Exception as e:
        logging.error(f"Error during client handling: {e}")
    finally:
        logging.info("Closing client connection.")
        secure_conn.close()

if __name__ == "__main__":
    main()
