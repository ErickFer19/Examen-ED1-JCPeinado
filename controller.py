from model import Nodo, ListaCircular
from view import Vista

class Controlador:
    def __init__(self, model,view):
        self.modelo = model
        self.vista = view
        self.vista.btn_atras.config(command=self.mostrar_anterior)
        self.vista.btn_siguiente.config(command=self.mostrar_siguiente)

        # Agregar figuras iniciales
        self.modelo.agregar("circulo", "red")
        self.modelo.agregar("cuadro", "green")
        self.modelo.agregar("triangulo", "blue")
        self.modelo.agregar("ovalo", "purple")

        self.vista.mostrar_figura(self.modelo.actual.forma, self.modelo.actual.color)
        self.contador_vueltas = 0  # para detectar cuando vuelve al inicio

    def mostrar_siguiente(self):
        anterior = self.modelo.actual
        self.modelo.siguiente()
        if self.modelo.actual == self.modelo.cabeza:
            # Cada vez que volvemos al inicio, cambiamos colores
            self.modelo.randomizar_colores()
            self.contador_vueltas += 1
        self.vista.mostrar_figura(self.modelo.actual.forma, self.modelo.actual.color)

    def mostrar_anterior(self):
        self.modelo.anterior()
        self.vista.mostrar_figura(self.modelo.actual.forma, self.modelo.actual.color)
