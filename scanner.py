import socket
from multiprocessing.pool import ThreadPool

TIMEOUT = 1
THREAD_COUNT = 100
HOST = "192.168.0.1"

def scan(port):
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        try:
            s.settimeout(TIMEOUT)
            s.connect((HOST,port))
        except ConnectionRefusedError:
            return None
        except OSError:
            return None
        s.shutdown(socket.SHUT_RDWR)
    return port

with ThreadPool(THREAD_COUNT) as pool:
     results = pool.map(scan, range(1,65536))

for r in results:
    if r is not None:
        print(r, "is open")
