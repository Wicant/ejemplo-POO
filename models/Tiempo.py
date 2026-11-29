from datetime import datetime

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
        id_empleado: str,
        id_proyecto: int,
    ) -> None:
        self.id_tiempo = id_tiempo
        self.fecha = fecha
        self.hora_entrada = hora_entrada
        self.hora_salida = hora_salida
        self.id_empleado = id_empleado
        self.id_proyecto = id_proyecto

    def __str__(self):
        return (
            f"Fecha: {self.fecha}\n"
            f"Tiempo trabajado: {self.tiempo_trabajado} horas\n"
            f"Descripción: {self.descripcion}"
        )

    """Fecha: Representamos la fecha del trabajo"""

    @property
    def fecha(self):
        return self._fecha

    @fecha.setter
    def fecha(self, fecha: str) -> None:
        if not isinstance(fecha, str) or not fecha.strip():
            raise ValueError("La fecha no puede estar vacía")
        self._fecha = fecha.strip()
        return self._fecha

    """Tiempo trabajado: Representamos el tiempo trabajado en horas"""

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

    """Descripcion: Representamos la descripcion del trabajo"""

    @property
    def hora_salida(self):
        return self._hora_salida

    @hora_salida.setter
    def hora_salida(self, hora_salida:str) -> None:
        if not isinstance(hora_salida, str):
            raise ValueError("El tiempo debe respetar el formato HH:MM")
        try:
            datetime.strptime(hora_salida, "%H:%M")
        except (ValueError, TypeError):
            raise ValueError("La hora de salida debe tener formato HH:MM")
        self._hora_salida = hora_salida
