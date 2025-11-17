import subprocess
import socket
import requests
import platform
import time

def run(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True)
    except:
        return "Erro ao executar comando"

def ping(host):
    cmd = "ping -n 4" if platform.system() == "Windows" else "ping -c 4"
    return run(f"{cmd} {host}")

def traceroute(host):
    cmd = "tracert" if platform.system() == "Windows" else "traceroute"
    return run(f"{cmd} {host}")

def get_public_ip():
    try:
        return requests.get("https://api.ipify.org").text
    except:
        return "Não disponível"

def executar_testes_rede():
    gateway = "192.168.0.1"

    return {
        "gateway_ping": ping(gateway),
        "dns_ping": ping("1.1.1.1"),
        "internet_ping": ping("google.com"),
        "traceroute": traceroute("google.com"),
        "ip_publico": get_public_ip()
    }
