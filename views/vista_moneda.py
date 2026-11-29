
class MonedaView:
    

    @staticmethod
    def consultar_moneda():
        print("\n--- CONSULTAR MONEDA ---")
        print("1.- Dólar estadounidense")
        print("2.- Euro")
        print("0.- Volver")

        opcion = input("\nSeleccione una moneda: ")

        if opcion == "1":
            return "F073.TCO.PRE.Z.D"

        elif opcion == "2":
            return "F072.CLP.EUR.N.O.D"

        elif opcion == "0":
            return None

        else:
            print("Seleccione una opción válida.")
            return None
    
    @staticmethod
    def mostrar_moneda(moneda):
        print("\n--- COTIZACIÓN MONETARIA ---")
        print(f"Moneda: {moneda.nombre}")
        print(f"Código: {moneda.simbolo}")
        print(f"Valor en CLP: ${moneda.valor}")
        print(f"Fecha de cotización: {moneda.fecha}")
        
    @staticmethod
    def menu():
        print("\n====== GESTIÓN DE MONEDAS ======")
        print("1.- Consultar cotización de una divisa")
        print("2.- Consultar sueldo de empleado en otra divisa")
        print("3.- Consultar empleados por proyecto")
        print("4.- Convertir sueldos de empleados por proyecto")
        print("0.- Volver")

        opcion = input("\nSeleccione una opción: ")

        return opcion
    
    @staticmethod
    def seleccionar_empleado(empleados):
        print("\n--- EMPLEADOS REGISTRADOS ---")

        if not empleados:
            print("No hay empleados registrados.")
            return None

        for empleado in empleados:
            print(
                f"{empleado.rut}.- "
                f"{empleado.nombre} | "
                f"Sueldo: ${empleado.sueldo:,.0f} CLP"
            )
        rut = input("\nIngrese el rut del empleado elegido: ").strip()

        if not rut:
            print("Debe ingresar un RUT.")
            return None

        return rut

    @staticmethod
    def seleccionar_proyecto(proyectos):
        print("\n--- PROYECTOS REGISTRADOS ---")

        if not proyectos:
            print("No hay proyectos registrados.")
            return None

        for proyecto in proyectos:
            print(
                f"{proyecto['id_proyecto']}.- "
                f"{proyecto['nombre']}"
            )

        opcion = input("\nSeleccione el ID del proyecto: ").strip()

        if not opcion.isdigit():
            print("Debe ingresar un ID válido.")
            return None

        id_proyecto = int(opcion)

        if not any(
            proyecto["id_proyecto"] == id_proyecto
            for proyecto in proyectos
        ):
            print("El proyecto seleccionado no existe.")
            return None

        return id_proyecto
    
    
    @staticmethod
    def mostrar_empleados_proyecto(empleados):
        print("\n--- EMPLEADOS DEL PROYECTO ---")

        if not empleados:
            print("No hay empleados relacionados con este proyecto.")
            return

        total_sueldos = 0

        for empleado in empleados:
            print(
                f"RUT: {empleado.rut} | "
                f"Nombre: {empleado.nombre} | "
                f"Sueldo: ${empleado.sueldo:,.0f} CLP"
            )
            total_sueldos += empleado.sueldo

        print("\n------------------------------")
        print(f"Cantidad de empleados: {len(empleados)}")
        print(f"Total de sueldos: ${total_sueldos:,.0f} CLP")
    
    @staticmethod
    def mostrar_conversion_proyecto(
        id_proyecto,
        conversiones,
        moneda,
        total_clp,
        total_convertido
    ):
        print("\n--- CONVERSIÓN DE SUELDOS POR PROYECTO ---")
        print(f"Proyecto: {id_proyecto}")
        print(f"Divisa: {moneda.nombre} ({moneda.simbolo})")
        print(f"Cotización: ${moneda.valor:,.2f} CLP")

        print("\n" + "-" * 85)
        print(
            f"{'RUT':<15}"
            f"{'EMPLEADO':<25}"
            f"{'SUELDO CLP':>20}"
            f"{'CONVERTIDO':>20}"
        )
        print("-" * 85)

        for empleado, resultado in conversiones:
            print(
                f"{empleado.rut:<15}"
                f"{empleado.nombre:<25}"
                f"${empleado.sueldo:>19,.0f}"
                f"{resultado:>19,.2f}"
            )

        print("-" * 85)
        print(f"Total sueldos CLP: ${total_clp:,.0f}")
        print(f"Total convertido: {total_convertido:,.2f} {moneda.simbolo}")
    
    @staticmethod
    def mostrar_conversion_sueldo(empleado, moneda, resultado):
        print("\n--- CONVERSIÓN DE SUELDO ---")
        print(f"Empleado: {empleado.nombre}")
        print(f"RUT: {empleado.rut}")
        print(f"Sueldo original: ${empleado.sueldo:,.0f} CLP")
        print(f"Divisa: {moneda.nombre} ({moneda.simbolo})")
        print(f"Cotización: ${moneda.valor} CLP")
        print(f"Sueldo convertido: {resultado:,.2f} {moneda.simbolo}")
    
    @staticmethod
    def preguntar_guardar_cotizacion():
        print("\n¿Desea guardar esta cotización en el historial?")
        print("1.- Sí")
        print("2.- No")

        opcion = input("\nSeleccione una opción: ").strip()

        return opcion == "1"