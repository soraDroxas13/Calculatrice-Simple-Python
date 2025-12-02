import tkinter as tk

fenetre = tk.Tk()
fenetre.title("Calculatrice Simple")
fenetre.geometry("400x570")
fenetre.resizable(False, False)
fenetre.config(bg="#0A0F1F")

equation = ""


def show(valeur):
    global equation
    equation += valeur
    label_result.config(text=equation)


def calcul():
    global equation
    resultat = ""
    if equation == "":
        label_result.config(text="ERROR")
        return
    try:
        # calcul du resultat
        resultat = eval(equation)
        # Nettoyage du résultat : enlever le .0 inutile
        if isinstance(resultat, float) and resultat.is_integer():
            resultat = int(resultat)
        # Mettre à jour l'affichage
        label_result.config(text=resultat)
        # Mettre à jour l’équation pour permettre un enchaînement
        equation = str(resultat)
    except Exception:
        label_result.config(text="ERROR")
        equation = ""


def clear():
    global equation
    equation = ""
    label_result.config(text="0")


def delete():
    global equation
    equation = equation[:-1]
    label_result.config(text=equation)


label_result = tk.Label(
        fenetre,
        text="0",
        width=16, height=2,
        bg="#001060",
        fg="#ffffff",
        font=("Segoe UI", 25, "bold"),
        anchor="e",
        padx=20
    )
label_result.pack(pady=30)

tk.Button(
        fenetre,
        text="AC",
        width=4, height=1,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=clear
    ).place(x="50", y="170")
tk.Button(
        fenetre,
        text="DEL",
        width=4, height=1,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=delete
    ).place(x="130", y="170")
tk.Button(
        fenetre,
        text="/",
        width=4, height=1,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("/")
    ).place(x="210", y="170")
tk.Button(
        fenetre,
        text="*",
        width=4, height=1,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("*")
    ).place(x="290", y="170")


tk.Button(
        fenetre,
        text="7",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("7")
    ).place(x="50", y="250")
tk.Button(
        fenetre,
        text="8",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("8")
    ).place(x="130", y="250")
tk.Button(
        fenetre,
        text="9",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("9")
    ).place(x="210", y="250")
tk.Button(
        fenetre,
        text="-",
        width=4, height=1,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("-")
    ).place(x="290", y="250")


tk.Button(
        fenetre,
        text="4",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("4")
    ).place(x="50", y="330")
tk.Button(
        fenetre,
        text="5",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("5")
    ).place(x="130", y="330")
tk.Button(
        fenetre,
        text="6",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("6")
    ).place(x="210", y="330")
tk.Button(
        fenetre,
        text="+",
        width=4, height=1,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("+")
    ).place(x="290", y="330")


tk.Button(
        fenetre,
        text="1",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("1")
    ).place(x="50", y="410")
tk.Button(
        fenetre,
        text="2",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("2")
    ).place(x="130", y="410")
tk.Button(
        fenetre,
        text="3",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("3")
    ).place(x="210", y="410")
tk.Button(
        fenetre,
        text="=",
        width=4, height=3,
        bg="#00C896",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=calcul
    ).place(x="290", y="410")


tk.Button(
        fenetre,
        text="0",
        width=10, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show("0")
    ).place(x="50", y="490")
# tk.Button(fenetre, text="", width=7, height=3).place(x="130", y="490")
tk.Button(
        fenetre,
        text=".",
        width=4, height=1,
        bg="#1E90FF",
        fg="#ffffff",
        font=("Segoe UI", 18, "bold"),
        command=lambda: show(".")
    ).place(x="210", y="490")
# tk.Button(fenetre, text="", width=7, height=3).place(x="290", y="490")

fenetre.mainloop()
