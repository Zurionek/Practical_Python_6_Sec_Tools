import socket
import threading
import time

FLAG = b"🙃🙃🙃 Real flag is here on the server 🙃🙃🙃"
CLEANUP_INTERVAL = 30
IP_TTL = 600
DEBUG = False

class CloseConnectionRequest(Exception):
    pass

client_ips = {}
client_ips_lock = threading.Lock()

def cleanup_client_ips(): #Check if any ip is active more than 10minutes, if yes it is going to be removed
    while True:
        time.sleep(CLEANUP_INTERVAL)
        now = time.time()
        with client_ips_lock:
            to_remove = []
            for ip, info in client_ips.items():
                if "now" not in info:
                    info["now"] = now
                elif now - info["now"] > IP_TTL:
                    to_remove.append(ip)
            for ip in to_remove:
                del client_ips[ip]

def conn_handler(conn, client_ip, ordinal_number):
    try:
        conn.settimeout(3)
        data = conn.recv(7)
        if data != b"LetMeIn":  # Also catches disconnects.
            if DEBUG:
                print(f"{client_ip}: invalid password")
            raise CloseConnectionRequest()

        with client_ips_lock:
            info = client_ips.get(client_ip)
            if info is None:
                if ordinal_number != 0:
                    if DEBUG:
                        print(f"{client_ip}: wrong order ([0] vs {ordinal_number})")
                    conn.sendall(b"wrong order")
                    raise CloseConnectionRequest()

                info = {"next": 0}
                client_ips[client_ip] = info

            if info["next"] != ordinal_number:
                if ordinal_number != 0:
                    if DEBUG:
                        print(
                            f"{client_ip}: wrong order ({info['next']} "
                            f"vs {ordinal_number})"
                        )
                    client_ips.pop(client_ip, None)
                    conn.sendall(b"wrong order")
                    raise CloseConnectionRequest()

                if DEBUG:
                    print(
                        f"{client_ip}: wrong order ({info['next']} "
                        f"vs {ordinal_number}) - resetting to 0"
                    )
                # If ordinal number is zero, treat it as a new attempt and
                # a first port hit. It's enough to just continue from here.
            elif ordinal_number == 3:
                if DEBUG:
                    print(f"{client_ip}: correct order (3, got flag)")
                conn.sendall(b"Good work! Here's the flag:" + FLAG + b"\n")
                client_ips.pop(client_ip, None)
                raise CloseConnectionRequest()

            info["next"] = ordinal_number + 1
            info["now"] = time.time()

            if DEBUG:
                print(f"{client_ip}: correct order ({ordinal_number})")
            conn.sendall(str(ordinal_number).encode())

    except (socket.timeout,
            OSError,
            ConnectionResetError,
            CloseConnectionRequest):
        #print(f"{client_ip}: timeout or error")
        pass

    try:
         conn.shutdown(socket.SHUT_RDWR)
    except OSError:
        pass

    try:
        conn.close()
    except OSError:
        pass

def listen_on_port(port, ordinal_number):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('0.0.0.0', port))
    print(f"Listening on port {port} for ordinal {ordinal_number}")
    s.listen(10)
    while True:
        try:
            conn, addr = s.accept()
            client_ip = addr[0]
            t = threading.Thread(
                target=conn_handler,
                args=(conn, client_ip, ordinal_number),
                daemon=True
            )
            t.start()
        except (OSError, socket.error):
            continue

if __name__ == "__main__":
    threads = []
    ports_ordinals = [
        (31???, 0),  # 🙃🙃🙃
        (31???, 1),  # Ports on the server are between 31000 and 31999.
        (31???, 2),  # But you'll have to find them yourselves :)
        (31???, 3)   # 🙃🙃🙃
    ]
    for port, ordinal in ports_ordinals:
        t = threading.Thread(
            target=listen_on_port,
            args=(port, ordinal)
        )
        t.start()
        threads.append(t)

    t = threading.Thread(target=cleanup_client_ips, daemon=True)
    t.start()

    for t in threads:
        t.join()

#[*] Port 31024 is opened and responded: wrong order
#[*] Port 31337 is opened and responded: wrong order
#[*] Port 31403 is opened and responded: 0
#[*] Port 31999 is opened and responded: wrong order