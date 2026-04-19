import socket
from datetime import datetime

HOST = socket.gethostbyname(socket.gethostname())
PORT = 5050
FORMAT = 'utf-8'
DISCONNECT = 'exit'

HELP = """
TYPE 'cur_time' FOR CURRENT TIME
TYPE 'cur_date' FOR CURRENT DATE
TYPE 'cur_day' FOR CURRENT DAY
"""

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"[SERVER] RUNNING ON {HOST}:{PORT}")
print("Type 'help' to know more...")

conn, addr = server.accept()
print(f"[CONNECTED] {addr}")

while True:
    message = conn.recv(1024).decode(FORMAT)

    if not message:
        break

    msg = message.strip().lower()

    if msg == DISCONNECT:
        break

    elif msg == "help":
        conn.send(HELP.encode(FORMAT))

    else:
        match msg:

            case 'cur_time':
                conn.send(datetime.now().strftime("%H:%M:%S").encode(FORMAT))

            case 'cur_date':
                conn.send(str(datetime.now().date()).encode(FORMAT))

            case 'cur_day':
                conn.send(datetime.now().strftime("%A").encode(FORMAT))

            case _:
                conn.send("Invalid command".encode(FORMAT))

print("[SERVER] DISCONNECTED")
conn.close()