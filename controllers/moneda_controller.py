from views.vista_moneda import MonedaView
from services.moneda_service import MonedaServices
from models.EmpleadoDAO import EmpleadoDAO
from models.cotizacionMoneda import CotizacionMoneda
from models.cotizacionMonedaDAO import CotizacionMonedaDAO
from models.ProyectoDAO import ProyectoDAO
from datetime import date, datetime


class MonedaController:

    @staticmethod
    def menu():
        opcion = MonedaView.menu()

        if opcion == "1":
            codigo = MonedaView.consultar_moneda()

            if codigo is None:
                return

            moneda, mensaje = MonedaServices.obtener_moneda(codigo)

            if not moneda:
                print(f"\nError: {mensaje}")
                return
            if mensaje:
                print(mensaje)
            MonedaView.mostrar_moneda(moneda)
            if MonedaView.preguntar_guardar_cotizacion():
                MonedaController.guardar_cotizacion(moneda)

        elif opcion == "2":
            MonedaController.convertir_sueldo()
        
        elif opcion == "3":
            MonedaController.consultar_empleados_proyecto()

        elif opcion == "4":
            MonedaController.convertir_sueldos_proyecto()
        elif opcion == "0":
            return

        else:
            print("\nOpción no válida.")
            
    @staticmethod
    def convertir_sueldo():
        empleados = EmpleadoDAO.obtener_todos_empleados()

        rut = MonedaView.seleccionar_empleado(empleados)

        if rut is None:
            return

        empleado = EmpleadoDAO.obtener_empleado_por_rut(rut)

        if empleado is None:
            print("\nNo se encontró un empleado con ese RUT.")
            return

        codigo = MonedaView.consultar_moneda()

        if codigo is None:
            return

        moneda, mensaje = MonedaServices.obtener_moneda(codigo)

        if not moneda:
            print(f"\nError: {mensaje}")
            return
        if mensaje:
            print(mensaje)

        resultado = empleado.sueldo / moneda.valor

        MonedaView.mostrar_conversion_sueldo(
            empleado,
            moneda,
            resultado
        )
        if MonedaView.preguntar_guardar_cotizacion():
            MonedaController.guardar_cotizacion(moneda)
    
    @staticmethod
    def guardar_cotizacion(moneda):
        cotizacion = CotizacionMoneda(
            codigo_moneda=moneda.simbolo,
            valor=moneda.valor,
            fecha_cotizacion=datetime.strptime(moneda.fecha, "%d-%m-%Y").date().isoformat(),
            fecha_guardado=date.today().isoformat()
        )

        resultado = CotizacionMonedaDAO.agregar_cotizacion(cotizacion)

        if resultado:
            print("\nCotización guardada correctamente.")
        else:
            print("\nNo se pudo guardar la cotización.")
    
    @staticmethod
    def consultar_empleados_proyecto():
        _, empleados = MonedaController.obtener_empleados_proyecto()

        if empleados is None or not empleados:
            return

        MonedaView.mostrar_empleados_proyecto(empleados)

    @staticmethod
    def obtener_empleados_proyecto():
        proyectos = ProyectoDAO.obtener_proyectos_basicos()

        if not proyectos:
            print("\nNo hay proyectos registrados.")
            return None, None

        id_proyecto = MonedaView.seleccionar_proyecto(proyectos)

        if id_proyecto is None:
            return None, None

        empleados = EmpleadoDAO.obtener_empleados_por_proyecto(id_proyecto)

        if not empleados:
            print("\nNo hay empleados relacionados con este proyecto.")
            return id_proyecto, []

        return id_proyecto, empleados
    @staticmethod
    def convertir_sueldos_proyecto():
        id_proyecto, empleados = MonedaController.obtener_empleados_proyecto()

        if empleados is None or not empleados:
            return

        codigo = MonedaView.consultar_moneda()

        if codigo is None:
            return

        moneda, mensaje = MonedaServices.obtener_moneda(codigo)

        if not moneda:
            print(f"\nError: {mensaje}")
            return

        if mensaje:
            print(mensaje)

        conversiones = []
        total_clp = 0
        total_convertido = 0

        for empleado in empleados:
            resultado = empleado.sueldo / moneda.valor

            conversiones.append((empleado, resultado))

            total_clp += empleado.sueldo
            total_convertido += resultado

        MonedaView.mostrar_conversion_proyecto(
            id_proyecto,
            conversiones,
            moneda,
            total_clp,
            total_convertido
        )

        if MonedaView.preguntar_guardar_cotizacion():
            MonedaController.guardar_cotizacion(moneda)