import random
import tkinter as tk
from tkinter import messagebox

# =============================
# BANCO DE NOMES (CRIATIVO)
# =============================

PREFIXOS = [
    "RF", "Neo", "Dark", "Viper", "Ghost",
    "Red", "Zero", "Alpha", "Omega", "Crimson"
]

NOMES = [
    "Sniper", "Specter", "Shadow", "Ragnar",
    "Drift", "Blaze", "Venom", "Phantom",
    "Reaper", "Wolf", "Dragon", "Cyber"
]

SUFIXOS = [
    "X", "Z", "BR", "Prime", "FX",
    "404", "777", "007", "V2", ""
]

SIMBOLOS = ["_", "-", "."]

# =============================
# FUNÇÕES
# =============================

def gerar_nickname():
    prefixo = random.choice(PREFIXOS)
    nome = random.choice(NOMES)
    sufixo = random.choice(SUFIXOS)
    simbolo = random.choice(SIMBOLOS)
    numero = random.randint(10, 999)

    return f"{prefixo}{simbolo}{nome}{sufixo}{numero}"

def gerar():
    try:
        qtd = int(campo_quantidade.get())
        if qtd <= 0:
            raise ValueError

        area_resultado.delete(1.0, tk.END)

        for _ in range(qtd):
            area_resultado.insert(tk.END, gerar_nickname() + "\n")

    except ValueError:
        messagebox.showerror(
            "Erro",
            "Digite uma quantidade válida!"
        )

# =============================
# INTERFACE
# =============================

app = tk.Tk()
app.title("Gerador de Nicknames Gamer")
app.geometry("460x560")
app.configure(bg="#0b0b0b")
app.resizable(False, False)

# Título
titulo = tk.Label(
    app,
    text="GERADOR DE NICKNAMES",
    font=("Arial Black", 22),
    fg="#ff0000",
    bg="#0b0b0b"
)
titulo.pack(pady=15)

# Subtítulo
subtitulo = tk.Label(
    app,
    text="Jogos • Discord • Redes Sociais",
    font=("Arial", 11),
    fg="#aaaaaa",
    bg="#0b0b0b"
)
subtitulo.pack()

# Entrada quantidade
frame_qtd = tk.Frame(app, bg="#0b0b0b")
frame_qtd.pack(pady=20)

label_qtd = tk.Label(
    frame_qtd,
    text="Quantidade:",
    font=("Arial", 13),
    fg="white",
    bg="#0b0b0b"
)
label_qtd.pack(side=tk.LEFT, padx=8)

campo_quantidade = tk.Entry(
    frame_qtd,
    width=6,
    font=("Arial", 13),
    bg="#1a1a1a",
    fg="white",
    insertbackground="red",
    relief="flat"
)
campo_quantidade.pack(side=tk.LEFT)

# Botão gerar
botao = tk.Button(
    app,
    text="GERAR NICKNAMES",
    font=("Arial Black", 13),
    bg="#ff0000",
    fg="black",
    activebackground="#cc0000",
    relief="flat",
    command=gerar
)
botao.pack(pady=15)

# Área resultado
area_resultado = tk.Text(
    app,
    height=14,
    width=42,
    bg="#1a1a1a",
    fg="#ff4d4d",
    font=("Consolas", 11),
    relief="flat"
)
area_resultado.pack(pady=10)

# Rodapé (crédito discreto)
rodape = tk.Label(
    app,
    text="projeto independente • ace",
    font=("Arial", 8),
    fg="#444444",
    bg="#0b0b0b"
)
rodape.pack(side=tk.BOTTOM, pady=10)

# =============================
# INICIAR APP
# =============================

app.mainloop()
