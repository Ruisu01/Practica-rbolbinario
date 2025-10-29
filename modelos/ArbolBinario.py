from colorama import Fore

from modelos.Nodo import Nodo

class ArbolBinario:
    def __init__(self):
        self.raiz = None

    def insertar(self, cliente):
        nuevoNodo = Nodo(cliente)
        if self.raiz is None:
            self.raiz = nuevoNodo
        else:
            self.__insertarRecursivo(self.raiz, nuevoNodo)

    def __insertarRecursivo(self, nodoActual, nuevoNodo):
        if nuevoNodo.dato.id < nodoActual.dato.id:
            if nodoActual.izquierdo is None:
                nodoActual.izquierdo = nuevoNodo
            else:
                self.__insertarRecursivo(nodoActual.izquierdo, nuevoNodo)

        elif nuevoNodo.dato.id > nodoActual.dato.id:
            if nodoActual.derecho is None:
                nodoActual.derecho = nuevoNodo
            else:
                self.__insertarRecursivo(nodoActual.derecho, nuevoNodo)

    def __mostrar_datos(self, nodo):
        if nodo is None:
            return
        else:
            self.__mostrar_datos(nodo.izquierdo)
            print(f"{nodo.dato}")
            self.__mostrar_datos(nodo.derecho)

    def inorden(self):
        self.__mostrar_datos(self.raiz)

    def __busqueda(self, raiz, id_cliente):
        while raiz is not None:
            if raiz.dato.id == id_cliente:
                return raiz.dato
            elif id_cliente > raiz.dato.id:
                raiz = raiz.derecho
            else:
                raiz = raiz.izquierdo
        return None

    def buscador(self, id_cliente):
        return self.__busqueda(self.raiz, id_cliente)

    def __eliminar_recursivo(self, nodo, id_cliente):
        if nodo is None:
            return None

        if id_cliente < nodo.dato.id:
            nodo.izquierdo = self.__eliminar_recursivo(nodo.izquierdo, id_cliente)
        elif id_cliente > nodo.dato.id:
            nodo.derecho = self.__eliminar_recursivo(nodo.derecho, id_cliente)
        else:

            if nodo.izquierdo is None and nodo.derecho is None:
                return None

            elif nodo.izquierdo is None:
                return nodo.derecho
            elif nodo.derecho is None:
                return nodo.izquierdo
            
            sucesor = self.__minimo(nodo.derecho)
            nodo.dato = sucesor.dato
            nodo.derecho = self.__eliminar_recursivo(nodo.derecho, sucesor.dato.id)

        return nodo

    def __minimo(self, nodo):
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo

    def eliminar(self, id_cliente):
        self.raiz = self.__eliminar_recursivo(self.raiz, id_cliente)

    def actualizar_nombre_cliente(self, id_cliente, nuevo_nombre):
        cliente = self.buscador(id_cliente)
        if cliente:
            nombre_anterior = cliente.nombre
            cliente.nombre = nuevo_nombre
            print(Fore.GREEN + f"✅ Nombre actualizado: '{nombre_anterior}' → '{cliente.nombre}'")
        else:
            print(Fore.RED + "❌ Cliente no encontrado.")


































