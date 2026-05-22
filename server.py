# ---------------------------------------------------
# Author: Emmanuel Owilli
# Project: Network Chat Application
# Purpose:
# This program acts as a server in a client-server
# networking application using TCP sockets.
# The server receives requests from the client
# and sends responses back.
# ---------------------------------------------------

# Import required libraries
import socket
from datetime import datetime
import random

# Define host and port
HOST = "127.0.0.1"
PORT = 5000

# Create TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to host and port
server.bind((HOST, PORT))

# Wait for incoming client connections
server.listen()

print("Server is running...")
print(f"Listening on {HOST}:{PORT}")

# Accept client connection
conn, addr = server.accept()

print(f"Connected by {addr}")

# Main server loop
while True:

    # Receive data from client
    data = conn.recv(1024).decode()

    # If no data is received, break loop
    if not data:
        break

    print(f"Client: {data}")

    # Process different request commands
    if data.lower() == "hello":

        response = "Hello from the server!"

    elif data.lower() == "time":

        # Return current time
        response = datetime.now().strftime("%H:%M:%S")

    elif data.lower() == "date":

        # Return current date
        response = datetime.now().strftime("%Y-%m-%d")

    elif data.lower() == "joke":

        # List of random programming jokes
        jokes = [
            "Why do programmers love Python? Because it has no bugs... only features.",
            "Why was the computer cold? It forgot to close Windows.",
            "Debugging is like being the detective in a crime movie.",
            "Why do Java developers wear glasses? Because they don't C#."
        ]

        # Select random joke
        response = random.choice(jokes)

    elif data.lower() == "exit":

        # Close connection
        response = "Goodbye!"

        # Send response to client
        conn.send(response.encode())

        break

    else:

        # Handle invalid commands
        response = "Unknown command."

    # Send response back to client
    conn.send(response.encode())

# Close connection
conn.close()

# Close server
server.close()

print("Server closed.")