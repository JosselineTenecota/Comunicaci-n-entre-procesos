import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

def recibir_mensajes(s):
    while True:
        try:
            data = s.recv(1024)
            if not data: break
            print(f"\nNuevo mensaje: {data.decode('utf-8')}\nTú: ", end="")
        except:
            break
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    
    threading.Thread(target=recibir_mensajes, args=(s,), daemon=True).start()
    
    print("Conectado. Escribe 'SALIR' para desconectarte.")
    while True:
        msg = input("Tú: ")
        s.sendall(msg.encode('utf-8'))
        if msg == "SALIR":
            break