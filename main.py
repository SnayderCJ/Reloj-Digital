import tkinter as tk
from time import strftime

def actualizar_hora():
    hora_actual = strftime('%I:%M:%S %p')
    
    etiqueta_reloj.config(text=hora_actual)
    
    etiqueta_reloj.after(1000, actualizar_hora)

ventana = tk.Tk()
ventana.title("Mi Reloj Digital")
ventana.geometry("400x150") # Ancho x Alto
ventana.configure(bg="black") 


etiqueta_reloj = tk.Label(
    ventana, 
    font=('calibri', 50, 'bold'), 
    background='black',          
    foreground='cyan'             
)


etiqueta_reloj.pack(expand=True)


actualizar_hora() 
ventana.mainloop() 