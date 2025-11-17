from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime
import textwrap

def gerar_pdf(texto, caminho):
    c = canvas.Canvas(caminho, pagesize=A4)
    width, height = A4
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, height - 50, "NetField Desktop - Relatório")
    c.setFont("Helvetica", 9)
    c.drawString(40, height - 66, f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    y = height - 90
    c.setFont("Helvetica", 9)

    # wrap and write lines
    for paragraph in texto.split("\n\n"):
        lines = textwrap.wrap(paragraph, 110)
        for line in lines:
            c.drawString(40, y, line)
            y -= 12
            if y < 60:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 9)
        y -= 8

    c.save()
