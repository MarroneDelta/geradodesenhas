import json
import os
import random
import string
from datetime import datetime
import tkinter.messagebox as msg
import customtkinter as ctk

# =========================
# CONFIGURAÇÕES GERAIS
# =========================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

ARQUIVO_DADOS = "senhas.json"

# =========================
# FUNÇÕES UTILITÁRIAS
# =========================
def gerar_senha(tamanho=14):
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"
    return "".join(random.choice(caracteres) for _ in range(tamanho))


def carregar_dados():
    if not os.path.exists(ARQUIVO_DADOS):
        return {}
    with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_dados(dados):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


# =========================
# APLICAÇÃO PRINCIPAL
# =========================
class GeradorSenhas(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🔐 Gerador Profissional de Senhas")
        self.geometry("820x580")
        self.protocol("WM_DELETE_WINDOW", self.confirmar_saida)

        self.dados = carregar_dados()
        self.senha_atual = ""

        # =========================
        # TÍTULO
        # =========================
        ctk.CTkLabel(
            self,
            text="Gerador de Senhas Seguro",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(pady=10)

        # =========================
        # CONTROLES
        # =========================
        frame_topo = ctk.CTkFrame(self)
        frame_topo.pack(fill="x", padx=20)

        self.entry_app = ctk.CTkEntry(
            frame_topo,
            placeholder_text="Nome do App / Sistema"
        )
        self.entry_app.pack(side="left", padx=10, pady=10, fill="x", expand=True)

        ctk.CTkButton(
            frame_topo,
            text="Gerar Senha",
            command=self.gerar_senha_app
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            frame_topo,
            text="Ver Histórico",
            command=self.ir_para_historico
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            frame_topo,
            text="Limpar",
            fg_color="#7a1f1f",
            hover_color="#9c2a2a",
            command=self.limpar_tela
        ).pack(side="left", padx=5)

        # =========================
        # BUSCA
        # =========================
        self.entry_busca = ctk.CTkEntry(
            self,
            placeholder_text="Buscar aplicativo..."
        )
        self.entry_busca.pack(fill="x", padx=20, pady=5)
        self.entry_busca.bind("<KeyRelease>", self.filtrar_apps)

        # =========================
        # COMBO APPS
        # =========================
        self.var_app = ctk.StringVar()
        self.combo_apps = ctk.CTkComboBox(
            self,
            values=sorted(self.dados.keys()),
            variable=self.var_app,
            command=self.ao_selecionar_app
        )
        self.combo_apps.pack(fill="x", padx=20, pady=5)

        # =========================
        # ABAS
        # =========================
        self.tabs = ctk.CTkTabview(self)
        self.tabs.pack(expand=True, fill="both", padx=20, pady=10)

        self.tab_atual = self.tabs.add("🔑 Senha Atual")
        self.tab_historico = self.tabs.add("📜 Histórico")

        # =========================
        # SENHA ATUAL
        # =========================
        self.text_atual = ctk.CTkTextbox(self.tab_atual, wrap="word")
        self.text_atual.pack(expand=True, fill="both", padx=10, pady=10)

        ctk.CTkButton(
            self.tab_atual,
            text="📋 Copiar Senha",
            command=self.copiar_senha
        ).pack(pady=5)

        # =========================
        # HISTÓRICO
        # =========================
        self.text_historico = ctk.CTkTextbox(self.tab_historico, wrap="word")
        self.text_historico.pack(expand=True, fill="both", padx=10, pady=10)

        # =========================
        # ATALHOS
        # =========================
        self.bind("<Control-n>", lambda e: self.entry_app.focus())
        self.bind("<Control-c>", lambda e: self.copiar_senha())
        self.bind("<Escape>", lambda e: self.confirmar_saida())

    # =========================
    # FUNÇÕES
    # =========================
    def gerar_senha_app(self):
        app = self.entry_app.get().strip().title()
        if not app:
            msg.showwarning("Aviso", "Informe o nome do aplicativo.")
            return

        senha = gerar_senha()
        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        self.dados.setdefault(app, []).append({
            "senha": senha,
            "data": data
        })

        salvar_dados(self.dados)

        self.combo_apps.configure(values=sorted(self.dados.keys()))
        self.combo_apps.set(app)

        self.senha_atual = senha
        self.tabs.set("🔑 Senha Atual")

        self.exibir(
            self.text_atual,
            f"Aplicativo: {app}\n\nSenha:\n{senha}\n\nGerada em: {data}"
        )

        self.entry_app.delete(0, "end")

    def ir_para_historico(self):
        self.tabs.set("📜 Histórico")
        self.ao_selecionar_app(self.var_app.get())

    def ao_selecionar_app(self, app):
        if not app or app not in self.dados:
            self.exibir(self.text_historico, "Nenhum histórico disponível.")
            return

        linhas = [f"Histórico — {app}\n"]
        for item in reversed(self.dados[app]):
            linhas.append(f"Senha: {item['senha']}")
            linhas.append(f"Data: {item['data']}")
            linhas.append("-" * 40)

        self.exibir(self.text_historico, "\n".join(linhas))

    def filtrar_apps(self, event=None):
        termo = self.entry_busca.get().lower()
        filtrados = [a for a in self.dados if termo in a.lower()]
        self.combo_apps.configure(values=sorted(filtrados))

    def copiar_senha(self):
        if not self.senha_atual:
            msg.showinfo("Info", "Nenhuma senha para copiar.")
            return
        self.clipboard_clear()
        self.clipboard_append(self.senha_atual)
        msg.showinfo("Copiado", "Senha copiada.")

    def limpar_tela(self):
        self.senha_atual = ""
        self.entry_app.delete(0, "end")
        self.entry_busca.delete(0, "end")
        self.combo_apps.set("")
        self.exibir(self.text_atual, "")
        self.exibir(self.text_historico, "")

    def confirmar_saida(self):
        if msg.askyesno("Sair", "Deseja realmente sair?"):
            self.quit()  # ✅ Usa quit() em vez de destroy()
            self.destroy()

    @staticmethod
    def exibir(textbox, texto):
        textbox.configure(state="normal")
        textbox.delete("1.0", "end")
        textbox.insert("end", texto)
        textbox.configure(state="disabled")


# =========================
# START
# =========================
if __name__ == "__main__":
    app = GeradorSenhas()
    app.mainloop()