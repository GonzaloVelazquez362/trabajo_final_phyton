import tkinter as tk

def convertir_a_pesos():
    valor = moneda_entry_pesos.get().strip()
    if not valor:
        result_label.config(text="Por favor ingrese un número.")
        return
    try:
        dolares = float(valor)
    except ValueError:
        result_label.config(text="Por favor ingrese un número válido.")
        return
    pesos = dolares * 1445.0
    result_label.config(text=f"Resultado: {pesos:.2f} pesos")
    while true:
        dolares = float(moneda_entry_pesos.get())
        if dolares.isdigit():
            dolares = float(moneda_entry_pesos.get())
        else:
            result_label.config(text="Por favor ingrese un número válido.")
            return
            
def convertir_a_dolares():
    valor = moneda_entry_dolares.get().strip()
    if not valor:
        result_label.config(text="Por favor ingrese un número.")
        return
    try:
        pesos = float(valor)
    except ValueError:
        result_label.config(text="Por favor ingrese un número válido.")
        return
    dolares = pesos / 1445.0
    result_label.config(text=f"Resultado: {dolares:.2f} dolares")
    
ventana = tk.Tk()
ventana.title("conversor de dolares a pesos")
ventana.geometry("600x500")
ventana.configure(bg="white")   

label_font = ("Arial", 12, "bold")
entry_font = ("Arial", 12)
button_font = ("Arial", 12, "bold")

tk.Label(ventana, text="Conversor de Dolares a Pesos:", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

moneda_entry_pesos=tk.Entry(ventana, font=entry_font)
moneda_entry_pesos.pack(pady=5)
tk.Button(ventana, text="Convertir a Pesos", font=button_font, command=convertir_a_pesos).pack(pady=10)


tk.Label(ventana, text="Conversor de Pesos a Dolares:", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

moneda_entry_dolares=tk.Entry(ventana, font=entry_font)
moneda_entry_dolares.pack(pady=5)
tk.Button(ventana, text="Convertir a Dolares", font=button_font, command=convertir_a_dolares).pack(pady=10)


result_label = tk.Label(ventana, text="Resultado: ", font=("Arial", 14), bg="white")
result_label.pack(pady=10)

ventana.mainloop()