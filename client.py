# client.py
import socket
import ssl
import logging

# --- Configuration ---
SERVER_HOST = '127.0.0.1' # The server's IP address or hostname
SERVER_PORT = 8443         # The port the server is listening on
CERTFILE = 'cert.pem'      # The server's certificate file to verify its identity

def setup_logging():
    """Configures the logging module for detailed output."""
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - CLIENT - %(levelname)s - %(message)s',
    )

def main():
    """
    Main function to set up and run the SSL/TLS client.
    """
    setup_logging()
    logging.info("Client starting up...")
    
    secure_sock = None # Initialize to ensure it's available in the finally block
    try:
        # Create an SSL context for the client.
        logging.debug("Creating SSL context for server authentication.")
        context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH, cafile=CERTFILE)
        logging.debug(f"SSL context will use '{CERTFILE}' to verify the server.")

        # Create a standard TCP/IP socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        logging.debug("TCP socket created.")

        # Wrap the socket with SSL/TLS before connecting
        logging.debug("Wrapping socket with SSL/TLS...")
        secure_sock = context.wrap_socket(sock, server_hostname=SERVER_HOST)
        logging.debug("Socket wrapped successfully.")

        logging.info(f"Connecting to secure server at {SERVER_HOST}:{SERVER_PORT}...")
        secure_sock.connect((SERVER_HOST, SERVER_PORT))
        logging.info("Secure connection established. You can now send encrypted messages.")
        print("--- Type 'quit' to exit. ---")

        # Communication loop
        while True:
            message = input("Enter message > ")
            if message.lower() == 'quit':
                break

            logging.debug(f"Sending message: '{message}'")
            secure_sock.sendall(message.encode('utf-8'))
            logging.debug("Message has been encrypted and sent.")

            logging.debug("Waiting for server response...")
            response_data = secure_sock.recv(1024)
            logging.debug(f"Received {len(response_data)} bytes of encrypted data.")
            response = response_data.decode('utf-8')
            logging.info(f"Server response: {response}")

    except FileNotFoundError:
        logging.critical(f"Could not find server certificate '{CERTFILE}'.")
    except ssl.SSLCertVerificationError:
        logging.critical("Certificate verification failed. Does the cert's Common Name match the server host?")
    except ConnectionRefusedError:
        logging.critical(f"Connection refused. Is the server script running on {SERVER_HOST}:{SERVER_PORT}?")
    except KeyboardInterrupt:
        print("\n") # Newline for cleaner exit
        logging.info("Shutdown signal received.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
    finally:
        if secure_sock:
            secure_sock.close()
        logging.info("Connection closed.")

if __name__ == "__main__":
    main()
