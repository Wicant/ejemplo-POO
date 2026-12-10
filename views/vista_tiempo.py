from models.Tiempo import Tiempo
from models.TiempoDAO import TiempoDAO
from views.utils import leer_numero, leer_entero_actual,leer_texto_actual
from models.EmpleadoDAO import EmpleadoDAO
from models.ProyectoDAO import ProyectoDAO
from datetime import datetime


class TiempoView:
    @staticmethod
    def listar_tiempos():
        tiempos = TiempoDAO.obtener_tiempos()
        if not tiempos:
            print("No hay tiempos registrados.")
            return

        print("\n--- LISTA DE TIEMPOS ---")
        for t in tiempos:
            print(f"ID: {t.id_tiempo} |"
                  f"Fecha: {t.fecha} | " 
                  f"Entrada: {t.hora_entrada} |" 
                  f"Salida: {t.hora_salida} |" 
                  f"ID Empleado: {t.empleado.rut} |" 
                  f"ID Proyecto: {t.proyecto.id_proyecto} ")

    @staticmethod
    def agregar_tiempo():
        print("\n--- AGREGAR TIEMPO ---")
        fecha = input("Fecha (YYYY-MM-DD): ")
        hora_entrada = input("Hora de entrada (HH:MM): ")
        while True:
            hora_salida = input("Hora de salida (HH:MM): ")
            try:
                datetime.strptime(hora_salida, "%H:%M")
                hora_entrada_dt = datetime.strptime(hora_entrada, "%H:%M")
                hora_salida_dt = datetime.strptime(hora_salida, "%H:%M")
                if hora_salida_dt < hora_entrada_dt:
                    print("Error: la hora de salida no puede ser anterior a la entrada.")
                    continue
                break
            except ValueError:
                print("Error: ingrese una hora válida en formato HH:MM.")
        
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
            
        except ValueError:
            print("Error: la fecha debe tener el formato YYYY-MM-DD y ser válida.")
            return
        
        rut = input("Ingrese el RUT del empleado: ").strip()
        id_proyecto = leer_numero("Ingrese el ID del proyecto: ")
        
        empleado = EmpleadoDAO.obtener_empleado_por_rut(rut)
        proyecto = ProyectoDAO.obtener_proyecto_id(id_proyecto)
        if empleado is None:
            print("No existe un empleado con ese RUT.")
            return

        if proyecto is None:
            print("No existe un proyecto con ese ID.")
            return
        try:
            tiempo = Tiempo(
                id_tiempo=None,
                fecha=fecha,
                hora_entrada=hora_entrada,
                hora_salida=hora_salida,
                empleado= empleado,
                proyecto= proyecto
            )
        except ValueError as e:
            print(f"Error al crear el tiempo: {e}")
            return

        if TiempoDAO.agregar_tiempo(tiempo):
            print("Tiempo agregado correctamente.")
        else:
            print("No se pudo agregar el tiempo.")

    @staticmethod
    def buscar_tiempo():
        id_tiempo = leer_numero("Ingrese ID del tiempo: ")
        tiempo = TiempoDAO.obtener_tiempo_id(id_tiempo)

        if tiempo:
            print(f"\nID: {tiempo.id_tiempo}")
            print(f"Fecha: {tiempo.fecha}")
            print(f"Hora entrada: {tiempo.hora_entrada}")
            print(f"Hora salida: {tiempo.hora_salida}")
            print(f"ID empleado: {tiempo.empleado.rut}")
            print(f"ID proyecto: {tiempo.proyecto.id_proyecto}")
        else:
            print("No se encontró el tiempo.")

    @staticmethod
    def actualizar_tiempo():
        id_tiempo = leer_numero("Ingrese ID del tiempo a actualizar: ")
        tiempo = TiempoDAO.obtener_tiempo_id(id_tiempo)

        if not tiempo:
            print("Tiempo no encontrado.")
            return

        print("Deje vacío cualquier campo que no quiera cambiar.")
        nueva_fecha = leer_texto_actual("Nueva fecha", tiempo.fecha)
        nueva_entrada = leer_texto_actual("Nueva hora entrada", tiempo.hora_entrada)
        nueva_salida = leer_texto_actual("Nueva hora salida", tiempo.hora_salida)
        
        try:
            datetime.strptime(nueva_fecha, "%Y-%m-%d")
        except ValueError:
            print("Error: la fecha debe tener el formato YYYY-MM-DD y ser válida.")
            return
        
        nuevo_rut = leer_texto_actual("Nuevo RUT empleado", tiempo.empleado.rut)
        nuevo_id_proyecto = leer_entero_actual("Nuevo ID proyecto", tiempo.proyecto.id_proyecto)
        
        nuevo_empleado = EmpleadoDAO.obtener_empleado_por_rut(nuevo_rut)
        nuevo_proyecto = ProyectoDAO.obtener_proyecto_id(nuevo_id_proyecto)
        if nuevo_empleado is None or nuevo_proyecto is None:
            print("El empleado o proyecto indicado no existe.")
            return
        try:
            tiempo.fecha = nueva_fecha
            tiempo.hora_entrada = nueva_entrada
            tiempo.hora_salida = nueva_salida
            tiempo.empleado = nuevo_empleado
            tiempo.proyecto = nuevo_proyecto
        except ValueError as e:
            print(f"Error al actualizar el tiempo: {e}")
            return
        if TiempoDAO.actualizar_tiempo(tiempo):
            print("Tiempo actualizado correctamente.")
        else:
            print("No se pudo actualizar el tiempo.")

    @staticmethod
    def eliminar_tiempo():
        id_tiempo = leer_numero("Ingrese ID del tiempo a eliminar: ")
        if TiempoDAO.eliminar_tiempo(id_tiempo):
            print("Tiempo eliminado correctamente.")
        else:
            print("No se pudo eliminar el tiempo.")