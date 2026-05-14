import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432
clientes = []

def broadcast(mensaje, _conn):
    for c in clientes[:]:
        if c != _conn:
            try:
                c.sendall(mensaje)
            except:
                if c in clientes:
                    clientes.remove(c)

def manejar_cliente(conn, addr):
    try:
        with conn:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Conectado desde {addr}")
            while True:
                data = conn.recv(1024)
                if not data: break
                
                mensaje_texto = data.decode('utf-8')
                if mensaje_texto == "SALIR":
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] {addr[0]}:{addr[1]} → SALIENDO.")
                    break

                # Registro solicitado en la práctica
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {addr[0]}:{addr[1]} → '{mensaje_texto}'")
                
                # Reenviar a los demás
                broadcast(data, conn)
    except (ConnectionResetError, ConnectionAbortedError):
        pass
    finally:
        if conn in clientes:
            clientes.remove(conn)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Conexión cerrada con {addr}")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor multihilo escuchando en {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        clientes.append(conn)
        thread = threading.Thread(target=manejar_cliente, args=(conn, addr))
        thread.start()