import socket

def scan_ports(host, ports=None, timeout=0.5):
    if ports is None:
        ports = [21,22,23,25,53,80,110,143,443,3306,8080]
    open_ports = []
    for p in ports:
        s = socket.socket()
        s.settimeout(timeout)
        try:
            s.connect((host, p))
            open_ports.append(p)
        except Exception:
            pass
        finally:
            try:
                s.close()
            except:
                pass
    return open_ports
