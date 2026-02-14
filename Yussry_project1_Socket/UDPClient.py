from socket import *

serverIP = "192.168.30.156"
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(10)
message = input('Input lowercase sentence:')

try:
    clientSocket.sendto(message.encode(), (serverIP, serverPort))
    modifiedMessage, serverAddr = clientSocket.recvfrom(2048)
    print(modifiedMessage.decode())
except timeout:
    print("Request timed out.")

clientSocket.close()