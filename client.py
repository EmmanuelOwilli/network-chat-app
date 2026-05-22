# Author: Emmanuel Owilli
# Project: Network Chat Application
# Purpose:
# This program acts as the client in a client-server
# networking application using TCP sockets.
# The client sends requests to the server
# and receives responses back.

# Import socket library
import socket

# Define host and port
HOST = "127.0.0.1"
PORT = 5000

# Create TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect client to server
client.connect((HOST, PORT))

print("Connected to server!")
print("Commands: hello, time, date, joke, exit")

# Main client loop
while True:

    # Ask user for command
    message = input("Enter command: ")

    # Send command to server
    client.send(message.encode())

    # Receive response from server
    response = client.recv(1024).decode()

    # Display server response
    print("Server:", response)

    # Exit loop if user types exit
    if message.lower() == "exit":
        break

# Close client socket
client.close()

print("Connection closed.")