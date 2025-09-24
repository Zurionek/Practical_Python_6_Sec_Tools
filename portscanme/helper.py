import socket
import sys

SERVER = "py10-portscan.ctf-hackarcana.net"
PAYLOAD = b"LetMeIn"
PORT_START = 31000
PORT_END = 32000
TIMEOUT = 1

print(f'[*]Start scanning server: {SERVER}')
print(f'[*]Range of ports to be scanned: {PORT_START}-{PORT_END}')

found_ports=[]

for port in range(PORT_START,PORT_END):
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)

    try:
        s.connect((SERVER,port))
        s.sendall(PAYLOAD)
        response = s.recv(1024)

        if response:
            decoded_response = response.decode("utf-8").strip()
            print(f"[*]Port {port} is opened and responded: {decoded_response}")
            found_ports.append(port)

    except (socket.timeout, ConnectionRefusedError):
        pass
    except OSError as e:
        pass
    except Exception as e:
        print(f"[!] Unexpected error on port: {port}: {e}")
    finally:
        # Zamknięcie gniazda niezależnie od wyniku
        s.close()

for open_port in found_ports:
    print(open_port)