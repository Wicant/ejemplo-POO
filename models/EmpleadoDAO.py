from sqlite3 import Cursor
from datetime import date
from typing import Optional
from models.departamentoDAO import DepartamentoDAO
from config.database import Database
from models.Empleado import Empleado
import sqlite3


class EmpleadoDAO:
    """
    Data Access Object para la entidad Paciente.
    Maneja todas las operaciones CRUD en la base de datos.
    """
    @staticmethod
    def agregar_empleado(empleado: Empleado) -> bool:
        """
        Agrega un nuevo empleado a la base de datos.
        """
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO empleado (rut, nombre, direccion, telefono, correo,id_departamento, sueldo, inicio_contrato)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, 
                (
                    empleado.rut, 
                    empleado.nombre, 
                    empleado.direccion, 
                    empleado.telefono,
                    empleado.correo, 
                    empleado.departamento.id_departamento if empleado.departamento else None, 
                    empleado.sueldo, 
                    empleado.inicio_contrato
                )
            )
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error al agregar empleado en BD: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def crear_empleado(fila) -> Empleado:
        inicio_contrato = fila["inicio_contrato"]
        if isinstance(inicio_contrato, str):
            inicio_contrato = date.fromisoformat(inicio_contrato)
        
        departamento = None
        if fila["id_departamento"] is not None:
            departamento = DepartamentoDAO.obtener_departamento_por_id(
                fila["id_departamento"]
            )
        
        return Empleado(
        departamento,
        fila["sueldo"],
        inicio_contrato,
        fila["rut"],
        fila["nombre"],
        fila["direccion"],
        fila["telefono"],
        fila["correo"],
        fila["estado"]
        )

    @staticmethod
    def obtener_todos_empleados() -> list[Empleado]:
        """
        Obtiene todos los empleados de la base de datos.
        """
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                """
                SELECT rut, nombre, direccion, telefono, correo,
                       id_departamento, sueldo, inicio_contrato , estado
                FROM empleado
                ORDER BY nombre
                """
            )
            return [EmpleadoDAO.crear_empleado(fila) for fila in cursor.fetchall()]
        except sqlite3.Error as e:
            print(f"Error al obtener empleado en BD: {e}")
            return []
        finally:
            conn.close()

    @staticmethod
    def obtener_todos_empleado_estado(estado: str) -> list[Empleado]:
        """
        Obtiene todos los empleados de la base de datos por su estado.
        """
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                """
                SELECT rut, nombre, direccion, telefono, correo,
                    id_departamento, sueldo, inicio_contrato, estado
                    FROM empleado
                    WHERE estado = ?
                    ORDER BY nombre
                """,
                (estado,)
            )
            return [EmpleadoDAO.crear_empleado(fila) for fila in cursor.fetchall()]
        except Exception as e:
            print(f"Error al obtener empleados por estado de BD: {e}")
            return []
        finally:
            conn.close()

    
    @staticmethod
    def obtener_empleado_por_rut(rut: str) -> Optional[Empleado]:
        """
        Obtiene un empleado de la base de datos por su RUT.
        """
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                """
                SELECT rut, nombre, direccion, telefono, correo, 
                       id_departamento, sueldo, inicio_contrato, estado
                FROM empleado
                WHERE rut = ?
                """,
                (rut,),
            )
            fila = cursor.fetchone()
            return EmpleadoDAO.crear_empleado(fila) if fila else None
        except sqlite3.Error as e:
            print(f"Error al obtener empleado en BD: {e}")
            return None
        finally:
            conn.close()

    @staticmethod
    def actualizar_empleado(empleado: Empleado) -> bool:
        """
        Actualiza los datos de un empleado en la base de datos.
        """
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE empleado
                SET nombre = ?, direccion = ?, telefono = ?, correo = ?,
                    id_departamento = ?, sueldo = ?, inicio_contrato = ?, estado = ?
                WHERE rut = ?
                """,
                (
                    empleado.nombre,
                    empleado.direccion,
                    empleado.telefono,
                    empleado.correo,
                    empleado.departamento.id_departamento if empleado.departamento else None,
                    empleado.sueldo,
                    empleado.inicio_contrato.isoformat(),
                    empleado.estado,
                    empleado.rut,
                ),
            )
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error al actualizar empleado en BD: {e}")
            return False
        finally:
            conn.close()
    
    
    @staticmethod
    def obtener_empleados_por_proyecto(id_proyecto: int) -> list[Empleado]:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                """
                SELECT DISTINCT e.rut, e.nombre, e.direccion, e.telefono,
                       e.correo, e.id_departamento, e.sueldo,
                       e.inicio_contrato, e.estado
                FROM empleado e
                INNER JOIN tiempo t ON e.rut = t.id_empleado
                WHERE t.id_proyecto = ?
                ORDER BY e.nombre
                """,
                (id_proyecto,)
            )
            return [
                EmpleadoDAO.crear_empleado(fila)
                for fila in cursor.fetchall()
            ]
        except Exception as e:
            print(f"Error al obtener empleados por proyecto: {e}")
            return []
        finally:
            conn.close()


    @staticmethod # revisar
    def eliminar_empleado(rut: str) -> bool:
        """
        Elimina un empleado de la base de datos por su RUT.
        """
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute("DELETE FROM empleado WHERE rut = ?", (rut,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error al eliminar empleado de BD: {e}")
            return False
        finally:
            conn.close()