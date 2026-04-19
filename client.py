import socket

HOST = socket.gethostbyname(socket.gethostname())
PORT = 5050
FORMAT = 'utf-8'
DISCONNECT = 'exit'

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("[CLIENT] Connected to server")
print("Type 'help' to see commands\n")

while True:
    msg = input("You: ")

    client.send(msg.encode(FORMAT))

    if msg.strip().lower() == DISCONNECT:
        break


    response = client.recv(1024).decode(FORMAT)
    print(f"Server: {response}")

client.close()
print("[CLIENT] Disconnected")