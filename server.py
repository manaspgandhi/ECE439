import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#TODO: need to fill in address and port
server_address = ('0.0.0.0', 10000)
server_socket.bind(server_address)

#listen for client connection
server_socket.listen(5) #max queue = 5
print("Server listening on port xxxx...")

while True:
    #wait for connection to come in
    connection, client_address = server_socket.accept()
    try:
        print(f"Connection from {client_address}")

        #receive data packets and echo
        while True:
            data = connection.recv(1024)
            if data:
                print(f"Received: {data.decode()}")
                connection.sendall(data)  #read data to terminal
            else:
                break

    finally:
        #close connection
        connection.close()