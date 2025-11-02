import tkinter as tk
from tkinter import messagebox, simpledialog
import os

# ===== Arquivo para salvar clientes =====
arquivo_clientes = "clientes.txt"

# ===== Funções =====
def gerar_codigo():
    if not os.path.exists(arquivo_clientes):
        return 1
    with open(arquivo_clientes, "r") as f:
        linhas = f.readlines()
        if not linhas:
            return 1
        ult_cod = int(linhas[-1].split(";")[0])
        return ult_cod + 1

def salvar_cliente():
    codigo = gerar_codigo()
    nome = nome_entry.get().strip()
    sobrenome = sobrenome_entry.get().strip()
    email = email_entry.get().strip()
    senha = senha_entry.get().strip()
    
    if not (nome and sobrenome and email and senha):
        messagebox.showwarning("Atenção", "Todos os campos devem ser preenchidos!")
        return

    with open(arquivo_clientes, "a") as f:
        f.write(f"{codigo};{nome};{sobrenome};{email};{senha}\n")
    
    messagebox.showinfo("Sucesso", f"Cliente cadastrado com código {codigo}")
    limpar_campos()

def limpar_campos():
    nome_entry.delete(0, tk.END)
    sobrenome_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    senha_entry.delete(0, tk.END)

def pesquisar_cliente():
    codigo = simpledialog.askinteger("Pesquisar Cliente", "Digite o código do cliente:")
    if codigo is None:
        return
    if not os.path.exists(arquivo_clientes):
        messagebox.showinfo("Info", "Nenhum cliente cadastrado.")
        return

    with open(arquivo_clientes, "r") as f:
        linhas = f.readlines()

    for linha in linhas:
        cod, nome, sobrenome, email, senha = linha.strip().split(";")
        if int(cod) == codigo:
            nome_entry.delete(0, tk.END)
            nome_entry.insert(0, nome)
            sobrenome_entry.delete(0, tk.END)
            sobrenome_entry.insert(0, sobrenome)
            email_entry.delete(0, tk.END)
            email_entry.insert(0, email)
            senha_entry.delete(0, tk.END)
            senha_entry.insert(0, senha)
            messagebox.showinfo("Cliente encontrado", f"Cliente {nome} encontrado!")
            return
    messagebox.showwarning("Não encontrado", "Cliente com esse código não existe.")

def editar_cliente():
    codigo = simpledialog.askinteger("Editar Cliente", "Digite o código do cliente a editar:")
    if codigo is None:
        return
    if not os.path.exists(arquivo_clientes):
        messagebox.showinfo("Info", "Nenhum cliente cadastrado.")
        return

    nome = nome_entry.get().strip()
    sobrenome = sobrenome_entry.get().strip()
    email = email_entry.get().strip()
    senha = senha_entry.get().strip()

    if not (nome and sobrenome and email and senha):
        messagebox.showwarning("Atenção", "Todos os campos devem ser preenchidos!")
        return

    with open(arquivo_clientes, "r") as f:
        linhas = f.readlines()

    cliente_encontrado = False
    with open(arquivo_clientes, "w") as f:
        for linha in linhas:
            cod, _, _, _, _ = linha.strip().split(";")
            if int(cod) == codigo:
                f.write(f"{codigo};{nome};{sobrenome};{email};{senha}\n")
                cliente_encontrado = True
            else:
                f.write(linha)
    
    if cliente_encontrado:
        messagebox.showinfo("Sucesso", f"Cliente {codigo} atualizado!")
        limpar_campos()
    else:
        messagebox.showwarning("Não encontrado", "Cliente com esse código não existe.")

# ===== Interface =====
janela = tk.Tk()
janela.title("Cadastro")
janela.configure(bg="#D4C9FF")  

# Ajuste proporcional à tela
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
largura_janela = int(largura_tela * 0.7)
altura_janela = int(altura_tela * 0.7)
pos_x = (largura_tela - largura_janela) // 2
pos_y = (altura_tela - altura_janela) // 2
janela.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")

for i in range(10):
    janela.rowconfigure(i, weight=1)
janela.columnconfigure(0, weight=1)
janela.columnconfigure(1, weight=1)  


# ===== Frame central com a segunda cor =====
frame_main = tk.Frame(janela, bg="#E9E1FF", bd=2, relief="groove")
frame_main.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.8, relheight=0.85)

# ===== Título =====
titulo_label = tk.Label(janela, text="Criar Conta",  font=("Arial", 40, "bold"), bg="#E9E1FF", fg="#401855")
titulo_label.grid(row=0, column=0, columnspan=2, pady=20, sticky="n")

# ===== Campos =====
def criar_campo(texto, linha):
    label = tk.Label(janela, text=texto, font=("Arial", 25, "bold"), bg="#E9E1FF", fg="#401855")
    label.grid(row=linha, column=0, padx=20, pady=10, sticky="e")
    entry = tk.Entry(janela, font=("Arial", 25), width=25, bg="white", fg="black")
    entry.grid(row=linha, column=1, pady=10, sticky="w", padx=20)
    return entry

nome_entry = criar_campo("Nome", 1)
sobrenome_entry = criar_campo("Sobrenome", 2)
email_entry = criar_campo("Email", 3)
senha_entry = criar_campo("Senha", 4)

# ===== Botões =====
frame_botoes = tk.Frame(janela, bg="#E9E1FF")
frame_botoes.grid(row=6, column=0, columnspan=2, pady=30)

botao_estilo = {
    "font": ("Arial", 23),
    "bg": "#7D449C",
    "fg": "white",
    "activebackground": "#9359B3",
    "relief": "flat",
    "width": 8,
    "pady": 5
}

tk.Button(frame_botoes, text="Cadastrar", command=salvar_cliente, **botao_estilo).pack(side="left", padx=20)
tk.Button(frame_botoes, text="Pesquisar", command=pesquisar_cliente, **botao_estilo).pack(side="left", padx=20)
tk.Button(frame_botoes, text="Editar", command=editar_cliente, **botao_estilo).pack(side="left", padx=20)
tk.Button(frame_botoes, text="Limpar", command=limpar_campos, **botao_estilo).pack(side="left", padx=20)

janela.mainloop()
