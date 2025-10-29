from datetime import datetime
from modelos.ArbolBinario import ArbolBinario
from modelos.Cliente import Cliente
from colorama import init, Fore, Back, Style
init(autoreset=True)

class CargaClientesApp:
    def __init__(self):
        self.arbol = ArbolBinario()

    def mostrar_menu(self):
        while True:
            print("\n╔══════════════════════════════╗")
            print(Fore.GREEN + "║      🌳 MENÚ PRINCIPAL       ║")
            print("╠══════════════════════════════╣")
            print("║ 1. Cargar Cliente            ║")
            print("║ 2. Mostrar Árbol inorden     ║")
            print("║ 3. Buscar Cliente por ID     ║")
            print("║ 4. Eliminar Cliente          ║")
            print("║ 5. Actualizar Nombre         ║")
            print("║ 6. Salir                     ║")
            print("╚══════════════════════════════╝")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                try:
                    nombre = input("Ingrese el nombre del cliente: ")
                    fecha_nac_string = input("Ingrese la fecha de nacimiento (YYYY/MM/DD): ").strip()
                    # Paso el string de la fecha de nacimiento a formato Date
                    fecha_nacimiento = datetime.strptime(fecha_nac_string, "%Y/%m/%d")
                    tipo_cliente = input("Ingrese el tipo de cliente (CLI, CLP): ").strip()
                    cliente = Cliente(nombre, fecha_nacimiento, tipo_cliente)
                    self.arbol.insertar(cliente)
                    print(Fore.GREEN + "Cliente cargado correctamente")
                except ValueError as v:
                    print(Fore.RED + f"Error de valores ingresados: {v}")
                except TypeError as t:
                    print(Fore.RED + f"Error de tipo: {t}")
                except Exception as e:
                    print(Fore.RED + f"Error inesperado: {e}")

            elif opcion == "2":
                self.arbol.inorden()

            elif opcion == "3":
                try:
                    id_cliente = input("Ingrese el id a buscar: ").strip()
                    #Valido
                    if not id_cliente:
                        raise ValueError(Fore.RED + "El ID no puede estar vacío.")
                    cliente = self.arbol.buscador(id_cliente)
                    if cliente:
                        print(Fore.GREEN + "\nCliente encontrado:")
                        print(f"ID: {cliente.id}")
                        print(f"Nombre: {cliente.nombre}")
                        print(f"Edad: {cliente.edad}")
                    else:
                        print(Fore.RED + "Cliente no encontrado.")
                except ValueError as v:
                    print(f"Error de valor: {v}")

            elif opcion == "4":
                id_cliente = input("Ingrese el ID del cliente a eliminar: ").strip()
                if not id_cliente:
                    print(Fore.RED + "El ID no puede estar vacío.")
                else:
                    cliente = self.arbol.buscador(id_cliente)
                    if cliente:
                        self.arbol.eliminar(id_cliente)
                        print(Fore.GREEN + "Cliente eliminado correctamente.")
                    else:
                        print(Fore.RED + "Cliente no encontrado.")

            elif opcion == "5":
                id_cliente = input("Ingrese el ID del cliente a modificar: ").strip()
                nuevo_nombre = input("Ingrese el nuevo nombre: ").strip()
                self.arbol.actualizar_nombre_cliente(id_cliente, nuevo_nombre)

            elif opcion == "6":
                exit()

            else:
                print(Fore.RED + "Opción inválida. Intente nuevamente.")








