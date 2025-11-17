import threading
import json
import os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

import ttkbootstrap as tb
from ttkbootstrap.constants import LEFT
from tkinter import scrolledtext
from tkinter import filedialog, messagebox

from scanner.system_info import coletar_sistema
from scanner.network_tests import executar_testes_rede
from scanner.security_tests import testar_seguranca
from ai.diagnose_local import diagnostico_local
from report.export import gerar_html, render_context
from report.generate_pdf import gerar_pdf

# Diretório base da aplicação
APP_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.abspath(os.path.join(APP_DIR, ".."))


# ============================================================
# THREAD DE DIAGNÓSTICO
# ============================================================

def run_scan(app, text_widget):
    """Executa o diagnóstico completo em uma thread, mantendo a UI fluida."""
    def job():
        try:
            app.set_status("Coletando informações do sistema...")
            sistema = coletar_sistema()

            app.set_status("Executando testes de rede...")
            rede = executar_testes_rede()

            app.set_status("Realizando testes de segurança...")
            seguranca = testar_seguranca()

            # Junta tudo
            dados = {
                "sistema": sistema,
                "rede": rede,
                "seguranca": seguranca,
            }

            app.set_status("Gerando diagnóstico inteligente (local)...")
            diagnostico_text, metrics = diagnostico_local(dados)

            dados["diagnostico"] = diagnostico_text
            dados["data"] = datetime.now().strftime("%d/%m/%Y %H:%M")
            dados["ip_publico"] = rede.get("ip_publico", "N/A")

            # Processa dados para o relatório
            context = render_context(dados, metrics)

            # HTML
            app.set_status("Gerando arquivo HTML...")
            html = gerar_html(os.path.join(APP_DIR, "report", "template.html"), context)

            html_path = os.path.join(OUTPUT_DIR, "relatorio.html")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(html)

            # PDF
            app.set_status("Gerando arquivo PDF...")
            pdf_path = os.path.join(OUTPUT_DIR, "relatorio.pdf")
            gerar_pdf(dados["diagnostico"], pdf_path)

            # Atualiza UI
            text_widget.delete(1.0, "end")
            text_widget.insert("end", json.dumps(dados, indent=4, ensure_ascii=False))

            app.set_status("Concluído!")
            messagebox.showinfo("Finalizado", "Relatórios HTML e PDF foram gerados com sucesso!")

        except Exception as e:
            app.set_status("Erro!")
            messagebox.showerror("Erro", str(e))
            raise

    threading.Thread(target=job, daemon=True).start()



# ============================================================
# CLASSE PRINCIPAL DA INTERFACE
# ============================================================

class NetFieldApp(tb.Window):
    def __init__(self):
        super().__init__(
            title="NetField Desktop",
            themename="cosmo",
            size=(920, 720),
        )

        # Corrigido: não usar 'self.style'
        self.ui_style = tb.Style()

        self._build_ui()

    # ---------------- UI Layout ----------------
    def _build_ui(self):
        frm = tb.Frame(self)
        frm.pack(fill="both", expand=True, padx=12, pady=12)

        title = tb.Label(
            frm,
            text="NetField Desktop — Diagnóstico Técnico Local",
            font=("Helvetica", 17, "bold")
        )
        title.pack(anchor="w", pady=(0, 10))

        # Botões
        buttons = tb.Frame(frm)
        buttons.pack(fill="x", pady=(0, 10))

        self.btn_run = tb.Button(
            buttons,
            text="Executar Diagnóstico",
            bootstyle="success",
            command=lambda: run_scan(self, self.txt_output)
        )
        self.btn_run.pack(side=LEFT, padx=(0, 10))

        self.btn_save_html = tb.Button(
            buttons,
            text="Salvar HTML...",
            bootstyle="secondary",
            command=self.save_html
        )
        self.btn_save_html.pack(side=LEFT, padx=(0, 10))

        self.btn_save_pdf = tb.Button(
            buttons,
            text="Salvar PDF...",
            bootstyle="secondary",
            command=self.save_pdf
        )
        self.btn_save_pdf.pack(side=LEFT, padx=(0, 10))

        # Status Bar
        self.status = tb.Label(frm, text="Pronto.", bootstyle="info")
        self.status.pack(anchor="w", pady=(5, 10))

        # Caixa de saída
        self.txt_output = scrolledtext.ScrolledText(
            frm,
            height=28,
            wrap="none",
            font=("Consolas", 10)
        )
        self.txt_output.pack(fill="both", expand=True)

    # ---------------- Utilidades ----------------
    def set_status(self, text):
        self.status.configure(text=text)
        self.update_idletasks()

    def save_html(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML", "*.html")]
        )
        if path:
            src = os.path.join(OUTPUT_DIR, "relatorio.html")
            if os.path.exists(src):
                with open(src, "r", encoding="utf-8") as f1, open(path, "w", encoding="utf-8") as f2:
                    f2.write(f1.read())
                messagebox.showinfo("OK", f"HTML salvo em:\n{path}")
            else:
                messagebox.showwarning("Aviso", "Nenhum relatório HTML foi encontrado.")

    def save_pdf(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF", "*.pdf")]
        )
        if path:
            src = os.path.join(OUTPUT_DIR, "relatorio.pdf")
            if os.path.exists(src):
                with open(src, "rb") as f1, open(path, "wb") as f2:
                    f2.write(f1.read())
                messagebox.showinfo("OK", f"PDF salvo em:\n{path}")
            else:
                messagebox.showwarning("Aviso", "Nenhum relatório PDF foi encontrado.")



# ============================================================
# MAIN
# ============================================================

def main():
    app = NetFieldApp()
    app.mainloop()


if __name__ == "__main__":
    main()
