import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import ImageTk, Image
import os
from modules import melhorador_basico, melhorador_avancado

class MelhoradorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IA Melhoradora de Imagem")
        self.root.geometry("600x400")
        self.imagem_path = None
        self.modo = tk.StringVar(value="basico")

        tk.Button(root, text="Selecionar Imagem", command=self.selecionar_imagem).pack(pady=10)
        tk.Radiobutton(root, text="Modo Básico", variable=self.modo, value="basico").pack()
        tk.Radiobutton(root, text="Modo Avançado", variable=self.modo, value="avancado").pack()
        tk.Button(root, text="Melhorar Imagem", command=self.melhorar_imagem).pack(pady=10)

        self.label_imagem = tk.Label(root)
        self.label_imagem.pack(pady=10)

    def selecionar_imagem(self):
        caminho = filedialog.askopenfilename(filetypes=[("Imagens", "*.jpg *.png *.jpeg")])
        if caminho:
            self.imagem_path = caminho
            imagem = Image.open(caminho)
            imagem.thumbnail((300, 300))
            self.imgtk = ImageTk.PhotoImage(imagem)
            self.label_imagem.config(image=self.imgtk)

    def melhorar_imagem(self):
        if not self.imagem_path:
            messagebox.showerror("Erro", "Selecione uma imagem primeiro.")
            return

        saida_path = os.path.join("output", "imagem_melhorada_gui.jpg")
        
        # Criar pasta output se não existir
        saida_dir = os.path.dirname(saida_path)
        if not os.path.exists(saida_dir):
            os.makedirs(saida_dir)

        modo = self.modo.get()

        try:
            if modo == "basico":
                melhorador_basico.melhorar(self.imagem_path, saida_path)
            else:
                melhorador_avancado.melhorar(self.imagem_path, saida_path)
            messagebox.showinfo("Sucesso", f"Imagem melhorada salva em: {saida_path}")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = MelhoradorApp(root)
    root.mainloop()
