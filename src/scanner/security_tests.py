import requests
import socket

def detectar_upnp():
    try:
        r = requests.get("http://localhost:1900", timeout=1)
        return True
    except:
        return False

def verificar_porta(host, porta):
    import socket
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect((host, porta))
        s.close()
        return True
    except:
        return False

def testar_seguranca():
    gateway = "192.168.0.1"

    return {
        "upnp": detectar_upnp(),
        "porta_80": verificar_porta(gateway, 80),
        "porta_443": verificar_porta(gateway, 443),
        "porta_23": verificar_porta(gateway, 23),  # telnet
    }
