from modelos.Cliente import Cliente
from colorama import init, Fore, Back, Style
init(autoreset=True)
class Nodo:
    def __init__(self, dato: Cliente):
        #validacion
        if not isinstance(dato, Cliente):
            raise TypeError(Fore.RED + "El dato debe ser un Cliente.")
        self._dato = dato
        self.izquierdo: Nodo | None = None
        self.derecho: Nodo | None = None

    @property
    def dato(self):
        return self._dato
    @dato.setter
    def dato(self, nuevo_dato):
        if not isinstance(nuevo_dato, Cliente):
            raise TypeError(Fore.RED + "El nuevo dato debe ser un Cliente.")
        self._dato = nuevo_dato

