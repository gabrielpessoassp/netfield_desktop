import platform
import socket
import psutil

def coletar_sistema():
    info = {
        "hostname": socket.gethostname(),
        "sistema": platform.system(),
        "versao": platform.version(),
        "release": platform.release(),
        "arquitetura": platform.machine(),
        "processador": platform.processor(),
        "ram_total_gb": round(psutil.virtual_memory().total / 1024**3, 2),
        "ram_uso_percent": psutil.virtual_memory().percent,
        "cpu_percent": psutil.cpu_percent(interval=1),
        "discos": [],
        "interfaces": {}
    }

    # Discos
    for p in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(p.mountpoint)
            info["discos"].append({
                "ponto": p.mountpoint,
                "total_gb": round(usage.total / 1024**3, 2),
                "uso_percent": usage.percent
            })
        except:
            pass

    # Interfaces de rede
    net = psutil.net_if_addrs()
    for iface, addrs in net.items():
        ipv4 = [x.address for x in addrs if x.family == socket.AF_INET]
        mac = [x.address for x in addrs if x.family == psutil.AF_LINK]
        info["interfaces"][iface] = {
            "ipv4": ipv4,
            "mac": mac
        }

    return info
