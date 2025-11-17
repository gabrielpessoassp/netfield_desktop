import qrcode

def gerar_qr(texto, arquivo):
    img = qrcode.make(texto)
    img.save(arquivo)
