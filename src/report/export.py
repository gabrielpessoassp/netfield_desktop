from jinja2 import Template
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

def render_context(dados, metrics):
    sistema = dados.get("sistema", {})
    rede = dados.get("rede", {})
    seguranca = dados.get("seguranca", {})

    context = {
        "data": dados.get("data", ""),
        "ip_publico": dados.get("ip_publico", ""),
        "diagnostico": dados.get("diagnostico", ""),
        "diagnostico_final": f"{metrics['nota_final']}/100",
        "diagnostico_percent": metrics['nota_final'],
        "diagnostico_cor": metrics['cor_final'],

        "sistema": {
            "nome_pc": sistema.get("hostname", ""),
            "sistema": sistema.get("sistema", ""),
            "processador": sistema.get("processador", ""),
            "ram": f"{sistema.get('ram_total_gb', 0)} GB",
            "ip_local": list(sistema.get("interfaces", {}).values())[0].get("ipv4", [""])[0] if sistema.get("interfaces") else "",
            "mac": list(sistema.get("interfaces", {}).values())[0].get("mac", [""])[0] if sistema.get("interfaces") else "",
        },
        "rede": {
            "gateway": list(rede.get("gateway_ping","").splitlines())[1] if rede.get("gateway_ping") else "",
            "dns": list(rede.get("dns_ping","").splitlines())[1] if rede.get("dns_ping") else "",
            "tipo_conexao": "Ethernet",
            "wifi_ssid": ""
        },
        "cor_gateway": metrics['cor_gateway'],
        "cor_dns": metrics['cor_dns'],
        "cor_internet": metrics['cor_internet'],
        "pct_gateway": metrics['pct_gateway'],
        "pct_dns": metrics['pct_dns'],
        "pct_internet": metrics['pct_internet'],
    }
    return context

def gerar_html(template_path, context):
    with open(template_path, "r", encoding="utf-8") as f:
        tpl = Template(f.read())
    return tpl.render(**context)
