import re
import statistics

def extrair_media_ms(ping_text):
    """
    Extrai a média do ping de textos em PT-BR e EN.
    Retorna inteiro ms ou 999 se não encontrado.
    """
    if not ping_text:
        return 999
    # procura por "Média = 13ms" ou "Average = 13ms" ou "Average = 13 ms"
    # também suporta "Media = 13ms" etc.
    # normaliza acentos para simplificação (buscaremos por 'dia' parte)
    patterns = [
        r"[Mm][ée]dia\s*=\s*(\d+)",    # Média = 13
        r"[Mm]edia\s*=\s*(\d+)",      # Media = 13
        r"[Aa]verage\s*=\s*(\d+)",    # Average = 13
        r"time[=<]\s*(\d+)"           # time=13ms OR time<1ms (captura 1)
    ]
    for p in patterns:
        m = re.search(p, ping_text)
        if m:
            try:
                return int(m.group(1))
            except:
                pass
    # fallback: buscar números '13ms' isolados e retornar média simples
    nums = re.findall(r"(\d+)\s*ms", ping_text)
    if nums:
        vals = [int(x) for x in nums]
        return int(statistics.mean(vals))
    return 999

def pct_from_ms(ms):
    if ms <= 5:
        return 100
    if ms <= 20:
        return 90
    if ms <= 35:
        return 80
    if ms <= 60:
        return 60
    if ms <= 100:
        return 40
    if ms <= 200:
        return 20
    return 0

def color_from_pct(p):
    if p >= 80:
        return "green"
    if p >= 60:
        return "yellow"
    if p >= 40:
        return "orange"
    return "red"

def diagnostico_local(dados):
    rede = dados.get("rede", {})
    seguranca = dados.get("seguranca", {})
    sistema = dados.get("sistema", {})

    # extrai as médias do texto ping
    ping_gateway = extrair_media_ms(rede.get("gateway_ping", ""))
    ping_dns = extrair_media_ms(rede.get("dns_ping", ""))
    ping_internet = extrair_media_ms(rede.get("internet_ping", ""))

    pct_gateway = pct_from_ms(ping_gateway)
    pct_dns = pct_from_ms(ping_dns)
    pct_internet = pct_from_ms(ping_internet)

    cor_gateway = color_from_pct(pct_gateway)
    cor_dns = color_from_pct(pct_dns)
    cor_internet = color_from_pct(pct_internet)

    # segurança score base 100
    score_seg = 100
    # regras simples
    if seguranca.get("porta_23"):
        score_seg -= 40
    if seguranca.get("porta_80"):
        score_seg -= 5
    if seguranca.get("upnp"):
        score_seg -= 0
    # normaliza
    if score_seg < 0:
        score_seg = 0

    # média de latências (0..100)
    media_lat = int(round((pct_gateway + pct_dns + pct_internet) / 3))

    # nota final com pesos (70% latência, 30% segurança)
    nota_final = int(round(media_lat * 0.7 + score_seg * 0.3))
    nota_final = max(0, min(100, nota_final))

    # cor da nota final
    cor_final = color_from_pct(nota_final)

    # gera texto diagnóstico (legível)
    texto = []
    texto.append("### Latência e Estabilidade")
    texto.append(f"- Gateway média: {ping_gateway} ms ({pct_gateway}%)")
    texto.append(f"- DNS média: {ping_dns} ms ({pct_dns}%)")
    texto.append(f"- Internet média: {ping_internet} ms ({pct_internet}%)")
    texto.append("")
    texto.append("### Segurança")
    texto.append(f"- UPnP: {'ATIVADO' if seguranca.get('upnp') else 'DESATIVADO'}")
    texto.append(f"- Porta 80: {'ABERTA' if seguranca.get('porta_80') else 'FECHADA'}")
    texto.append(f"- Porta 443: {'ABERTA' if seguranca.get('porta_443') else 'FECHADA'}")
    texto.append(f"- Porta 23 (Telnet): {'ABERTA' if seguranca.get('porta_23') else 'FECHADA'}")
    texto.append("")
    texto.append("### Resultado")
    status = "Excelente" if nota_final >= 85 else "Boa" if nota_final >= 70 else "Regular" if nota_final >= 55 else "Ruim" if nota_final >= 40 else "Crítica"
    texto.append(f"Nota final: {nota_final}/100 ({status})")
    texto.append("")
    texto.append("### Recomendações")
    if seguranca.get("porta_23"):
        texto.append("- Telnet (porta 23) aberto: desativar no roteador imediatamente.")
    if ping_dns > 60:
        texto.append("- DNS lento: configurar 1.1.1.1 ou 8.8.8.8.")
    if ping_internet > 100:
        texto.append("- Latência externa alta: contatar o provedor.")
    if nota_final < 60:
        texto.append("- Rede com problemas: realizar verificação física de cabos / reiniciar roteador.")

    diagnostico_text = "\n".join(texto)

    metrics = {
        "ping_gateway": ping_gateway,
        "ping_dns": ping_dns,
        "ping_internet": ping_internet,
        "pct_gateway": pct_gateway,
        "pct_dns": pct_dns,
        "pct_internet": pct_internet,
        "cor_gateway": cor_gateway,
        "cor_dns": cor_dns,
        "cor_internet": cor_internet,
        "score_seg": score_seg,
        "nota_final": nota_final,
        "cor_final": cor_final,
        "status": status
    }

    return diagnostico_text, metrics
