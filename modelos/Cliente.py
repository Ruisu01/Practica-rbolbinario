from datetime import datetime
from nanoid import generate
from dateutil.relativedelta import relativedelta
from colorama import init, Fore, Back, Style
init(autoreset=True)

class Cliente:
    def __init__(self, nombre, fecha_nacimiento, tipo_cliente):
        #Validaciones, ademas se usa colorama para darle color a los textos
        if not nombre or not nombre.strip():
            raise ValueError(Fore.RED + "El nombre no puede estar vacío.")
        if any(char.isdigit() for char in nombre):
            raise ValueError(Fore.RED + "El nombre no puede contener números.")

        if not isinstance(fecha_nacimiento, datetime):
            raise TypeError(Fore.RED + "La fecha debe ser un objeto datetime.")
        if fecha_nacimiento > datetime.now():
            raise ValueError(Fore.RED + "La fecha no puede estar en el futuro.")

        if not tipo_cliente or not tipo_cliente.strip():
            raise ValueError(Fore.RED + "El tipo de cliente no puede estar vacío.")

        #ID random usando NanoID, En este caso las pruenas sonCLI (Cliente) y CLP (Cliente Premium)
        #Pero se podria usar cualquier prefijo
        iniciales = tipo_cliente[:3].upper()
        self.id = f"{iniciales}-{generate(size=4)}"

        self._nombre = nombre
        self._fecha_nacimiento = fecha_nacimiento
        self._tipo_cliente = tipo_cliente

    @property
    def nombre(self):
        return self._nombre
    @nombre.setter
    def nombre(self,nuevo_nombre):
        if not nuevo_nombre or not nuevo_nombre.strip():
            raise ValueError(Fore.RED + "El nombre no puede estar vacío.")
        if any(char.isdigit() for char in nuevo_nombre):
            raise ValueError(Fore.RED + "El nombre no puede contener números.")
        self._nombre = nuevo_nombre

    @property
    def fecha_nacimiento(self):
        return self._fecha_nacimiento
    @fecha_nacimiento.setter
    def fecha_nacimiento(self, nueva_fecha_nacimiento):
        if not isinstance(nueva_fecha_nacimiento, datetime):
            raise TypeError(Fore.RED + "La fecha debe ser un objeto datetime.")
        if nueva_fecha_nacimiento > datetime.now():
            raise ValueError(Fore.RED + "La fecha no puede estar en el futuro.")
        self._fecha_nacimiento = nueva_fecha_nacimiento

    def __calculo_edad(self):
        fecha_actual = datetime.now()
        #Usando el metodo "relativedelta" conseguimos la edad de una manera mas comoda
        edad = relativedelta(fecha_actual, self._fecha_nacimiento)
        return edad

    @property
    def edad(self):
        edad = self.__calculo_edad()
        return f"{edad.years}"

    @property
    def tipo_cliente(self):
        return self._tipo_cliente
    @tipo_cliente.setter
    def tipo_cliente(self,actualizacion_cliente):
        if not actualizacion_cliente or not actualizacion_cliente.strip():
            raise ValueError(Fore.RED + "El tipo de cliente no puede estar vacío.")
        self._tipo_cliente = actualizacion_cliente

    def __str__(self):
        return (
        "\n╔══════════════════════════════════════════╗\n"
        f"║ ID: {self.id} \n"
        f"║ Nombre: {self._nombre} \n"
        f"║ Edad: {self.edad} años \n"
        f"║ Tipo: {self._tipo_cliente}\n"
        "╚═════════════════════════════════════════╝"
    )










