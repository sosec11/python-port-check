import socket

def check_port(host, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        sock.connect((host, port))
        print(f"[+] Port {port} is open")
        sock.close()
    except:
        print(f"[-] Port {port} is closed")

host = input("Enter host: ")
ports = [21, 22, 80, 443]

for port in ports:
    check_port(host, port)