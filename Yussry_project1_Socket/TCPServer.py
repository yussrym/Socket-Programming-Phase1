from socket import *
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print("The server is ready to receive")

try:
    while True:
        connectionSocket, addr = serverSocket.accept()
        sentence = connectionSocket.recv(1024).decode()
        capitalizedSen = sentence.upper()
        connectionSocket.send(capitalizedSen.encode())

except KeyboardInterrupt:
    print("TCP Server has stopped.")

serverSocket.close()