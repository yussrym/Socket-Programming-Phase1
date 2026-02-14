from socket import *

serverIP = "192.168.30.156"
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.settimeout(10)
clientSocket.connect((serverIP, serverPort))
message = input('Input lowercase sentence:')

try:
    clientSocket.send(message.encode())
    modifiedMessage = clientSocket.recv(1024)
    print("From Server: ", modifiedMessage.decode())
except timeout:
    print("connection timed out.")

clientSocket.close()
