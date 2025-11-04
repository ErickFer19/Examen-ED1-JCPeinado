import random

class Nodo:
    def __init__(self, forma, color):
        self.forma = forma
        self.color = color
        self.siguiente = None
        self.anterior = None  # para poder ir hacia atrás
        

class ListaCircular:
    def __init__(self):
        self.cabeza = None
        self.actual = None

    def agregar(self, forma, color):
        nuevo = Nodo(forma, color)
        if not self.cabeza:
            self.cabeza = nuevo
            nuevo.siguiente = nuevo
            nuevo.anterior = nuevo
            self.actual = nuevo
        else:
            ultimo = self.cabeza.anterior
            ultimo.siguiente = nuevo
            nuevo.anterior = ultimo
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo

    def siguiente(self):
        self.actual = self.actual.siguiente

    def anterior(self):
        self.actual = self.actual.anterior

    def randomizar_colores(self):
        colores = ["red", "green", "blue", "orange", "purple", "yellow"]
        temp = self.cabeza
        for _ in range(self.longitud()):
            temp.color = random.choice(colores)
            temp = temp.siguiente

    def longitud(self):
        if not self.cabeza:
            return 0
        contador = 1
        temp = self.cabeza.siguiente
        while temp != self.cabeza:
            contador += 1
            temp = temp.siguiente
        return contador
