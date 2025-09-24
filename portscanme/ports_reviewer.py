import socket
import sys

#[*] Port 31024 is opened and responded: wrong order
#[*] Port 31337 is opened and responded: wrong order
#[*] Port 31403 is opened and responded: 0
#[*] Port 31999 is opened and responded: wrong order


SERVER = "py10-portscan.ctf-hackarcana.net"
PAYLOAD = b"LetMeIn"
PORTS = [31403,31024,31999,31337]
TIMEOUT = 1

print(f'[*]Start scanning server: {SERVER}')
print(f'[*]Ports to be scanned: {PORTS}')

found_ports=[]

for port in PORTS:
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)

    try:
        s.connect((SERVER,port))
        s.sendall(PAYLOAD)
        response = s.recv(1024)

        if response:
            decoded_response = response.decode("utf-8").strip()
            print(f"[*] Port {port} is opened and responded: {decoded_response}")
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
