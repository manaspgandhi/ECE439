import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#TODO: need to fill in address and port
server_address = ('<SERVER_IP>', 10000)
client_socket.connect(server_address)

try:
    #send data to server
    message = 'Hello from client!'
    print(f"Sending: {message}")
    client_socket.sendall(message.encode())

    #get ACK from server 
    data = client_socket.recv(1024)
    print(f"Received: {data.decode()}")

finally:
    #close
    client_socket.close()