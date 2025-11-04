import tkinter as tk

class Vista:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=300, height=300, bg="white")
        self.canvas.pack(pady=20)

        frame_botones = tk.Frame(root)
        frame_botones.pack()

        self.btn_atras = tk.Button(frame_botones, text="⟵ Atrás")
        self.btn_atras.pack(side="left", padx=10)

        self.btn_siguiente = tk.Button(frame_botones, text="Siguiente ⟶")
        self.btn_siguiente.pack(side="left", padx=10)

        self.figura_id = None

    def mostrar_figura(self, forma, color):
        self.canvas.delete("all")

        if forma == "circulo":
            self.canvas.create_oval(100, 100, 200, 200, fill=color)
        elif forma == "cuadro":
            self.canvas.create_rectangle(100, 100, 200, 200, fill=color)
        elif forma == "triangulo":
            self.canvas.create_polygon(150, 80, 220, 200, 80, 200, fill=color)
        elif forma == "ovalo":
            self.canvas.create_oval(90, 120, 210, 180, fill=color)
