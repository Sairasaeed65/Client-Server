import socket

HOST = '127.0.0.1'
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

# 1st Message
client_socket.send("I am Client".encode())
print("Client: I am Client")
print("Server:", client_socket.recv(1024).decode())

# 2nd Message
client_socket.send("Nice to meet you!".encode())
print("Client: Nice to meet you!")
print("Server:", client_socket.recv(1024).decode())

client_socket.close()
