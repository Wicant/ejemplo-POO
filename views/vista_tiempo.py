from models.Tiempo import Tiempo
from models.TiempoDAO import TiempoDAO #hacer controllers
from views.utils import leer_numero, leer_entero_actual,leer_texto_actual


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
                  f"ID Empleado: {t.id_empleado} |" 
                  f"ID Proyecto: {t.id_proyecto}")

    @staticmethod
    def agregar_tiempo():
        print("\n--- AGREGAR TIEMPO ---")
        fecha = input("Fecha (YYYY-MM-DD): ")
        hora_entrada = input("Hora de entrada (HH:MM): ")
        hora_salida = input("Hora de salida (HH:MM): ")
        id_empleado = input("Ingrese el rut del empleado: ")
        id_proyecto = leer_numero("ID proyecto: ")

        tiempo = Tiempo(
            id_tiempo=None,
            fecha=fecha,
            hora_entrada=hora_entrada,
            hora_salida=hora_salida,
            id_empleado=id_empleado,
            id_proyecto=id_proyecto
        )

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
            print(f"ID empleado: {tiempo.id_empleado}")
            print(f"ID proyecto: {tiempo.id_proyecto}")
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
        nuevo_id_empleado = leer_entero_actual("Nuevo ID empleado", tiempo.id_empleado)
        nuevo_id_proyecto = leer_entero_actual("Nuevo ID proyecto", tiempo.id_proyecto)

        tiempo.fecha = nueva_fecha
        tiempo.hora_entrada = nueva_entrada
        tiempo.hora_salida = nueva_salida
        tiempo.id_empleado = nuevo_id_empleado
        tiempo.id_proyecto = nuevo_id_proyecto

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