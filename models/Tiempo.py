from datetime import datetime, date
from models.Empleado import Empleado
from models.Proyecto import Proyecto

class Tiempo:

    """
    La clase tiempo representa cuanto demoran los trabajadores en realizar un proyecto
    esto despues estara conectado con la base de datos de proyecto para gestionar estos
    """
    
    def __init__(
        self,
        id_tiempo: int | None,
        fecha: str,
        hora_entrada: str,
        hora_salida: str,
        empleado: Empleado,
        proyecto: Proyecto,
    ) -> None:
        self.id_tiempo = id_tiempo
        self.fecha = fecha
        self.hora_entrada = hora_entrada
        self.hora_salida = hora_salida
        self.empleado = empleado
        self.proyecto = proyecto

    def __str__(self):
        return (
            f"Fecha: {self.fecha}\n"
            f"Hora de entrada: {self.hora_entrada}\n"
            f"Hora de salida: {self.hora_salida}"
        )

    @property
    def id_tiempo(self):
        return self._id_tiempo
    
    @id_tiempo.setter
    def id_tiempo (self,valor:int | None)-> None:
        if valor is not None and (not isinstance(valor, int) or valor < 0):
            raise ValueError("Identificador debe ser un número positivo")
        self._id_tiempo = valor
    
    @property
    def fecha(self):
        return self._fecha

    @fecha.setter
    def fecha(self, fecha: str) -> None:
        if not isinstance(fecha, str) or not fecha.strip():
            raise ValueError("La fecha no puede estar vacía")
        try:
            fecha_ingresada = date.fromisoformat(fecha.strip())
        except ValueError:
            raise ValueError("La fecha debe tener formato YYYY-MM-DD")

        if fecha_ingresada < date.today():
            raise ValueError("La fecha no puede ser anterior al día de hoy")

        self._fecha = fecha.strip()


    @property
    def hora_entrada(self):
        return self._hora_entrada

    @hora_entrada.setter
    def hora_entrada(self, hora_entrada:str) -> None:
        if not isinstance(hora_entrada, str):
            raise ValueError("El tiempo debe respetar el formato HH:MM")
        try:
            datetime.strptime(hora_entrada, "%H:%M")
        except (ValueError, TypeError):
            raise ValueError("La hora de entrada debe tener formato HH:MM")
        self._hora_entrada = hora_entrada

    @property
    def hora_salida(self):
        return self._hora_salida

    @hora_salida.setter
    def hora_salida(self, hora_salida:str) -> None:
        if not isinstance(hora_salida, str):
            raise ValueError("El tiempo debe respetar el formato HH:MM")
        try:
            hora_salida_dt = datetime.strptime(hora_salida, "%H:%M")
            hora_entrada_dt = datetime.strptime(self.hora_entrada, "%H:%M")
        except (ValueError, TypeError):
            raise ValueError("La hora debe tener formato HH:MM")

        if hora_salida_dt < hora_entrada_dt:
            raise ValueError("La hora de salida no puede ser anterior a la hora de entrada")
        self._hora_salida = hora_salida

    @property
    def empleado(self) -> Empleado:
        return self._empleado
    
    @empleado.setter
    def empleado(self,valor:Empleado) -> None:
        if not isinstance(valor, Empleado):
            raise ValueError("Debe ingresar un empleado valido")
        self._empleado = valor
        
    @property
    def proyecto(self) -> Proyecto:
        return self._proyecto
    
    @proyecto.setter
    def proyecto(self,valor:Proyecto) -> None:
        if not isinstance(valor, Proyecto):
            raise ValueError("Debe ingresar un proyecto valido")
        self._proyecto = valor        