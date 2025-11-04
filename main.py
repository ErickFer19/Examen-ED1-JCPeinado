from model import Nodo, ListaCircular
from view import Vista
from controller import Controlador
import tkinter

if __name__== "__main__":
    ventana=tkinter.Tk()
    model=ListaCircular()
    view=Vista(ventana)
    controller=Controlador(model,view)
    ventana.mainloop()