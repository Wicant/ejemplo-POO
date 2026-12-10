import re
from models.Empleado import Empleado
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError

class Usuario:
    """
    Modelo de Dominio para la entidad Usuario.
    Implementa:
    - Hash de credenciales mediante Argon2id.
    - Verificación segura de contraseñas mediante PasswordHasher.
    - Validación defensiva con @property y @setter.
    """
    _password_hasher = PasswordHasher()
    def __init__(
        self,
        username: str,
        password_hash: str,
        empleado: Empleado,
        rol_admin: bool = False,
        id_usuario: int | None = None
    ):
        self.id_usuario = id_usuario
        self.username = username
        self.empleado = empleado
        self.password_hash = password_hash
        self.rol_admin = rol_admin

    @property
    def id_usuario(self) -> int | None:
        return self._id_usuario

    @id_usuario.setter
    def id_usuario(self, valor: int | None) -> None:
        if valor is not None and (not isinstance(valor, int) or valor <= 0):
            raise ValueError("El ID debe ser un entero positivo.")
        self._id_usuario = valor
    
    @property
    def username(self) -> str:
        return self._username

    @username.setter
    def username(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre de usuario no puede estar vacío.")
        limpio = valor.strip().lower()
        if len(limpio) < 3:
            raise ValueError("El nombre de usuario debe tener al menos 3 caracteres.")
        if not re.match(r"^[a-zA-Z0-9_.-]+$", limpio):
            raise ValueError("El nombre de usuario solo puede contener letras, números, puntos, guiones o guiones bajos.")
        self._username = limpio

    @property
    def empleado(self)-> Empleado:
        return self._empleado

    @empleado.setter
    def empleado(self, valor: Empleado) -> None:
        if not isinstance(valor, Empleado):
            raise ValueError("Debe ingresar una instancia válida de Empleado.")
        self._empleado = valor
    
    @property
    def password_hash(self) -> str:
        return self._password_hash

    @password_hash.setter
    def password_hash(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El hash de la contraseña no puede estar vacío.")
        self._password_hash = valor.strip()

    @property
    def rol_admin(self) -> bool:
        return self._rol_admin
    @rol_admin.setter
    def rol_admin(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("El rol de administrador debe ser True o False.")
        self._rol_admin = valor

    @classmethod
    def encriptar_credencial(cls, clave_plana: str) -> str:
        """
        Valida la contraseña y genera su hash mediante Argon2id.
        """
        if not isinstance(clave_plana, str) or not clave_plana.strip():
            raise ValueError("La contraseña no puede estar vacía ni contener solo espacios.")
        clave_limpia = clave_plana.strip()
        if len(clave_limpia) < 4:
            raise ValueError("La contraseña debe tener al menos 4 caracteres.")
        return cls._password_hasher.hash(clave_limpia)

    @staticmethod
    def validar_credenciales_ingreso(username: str, clave_plana: str) -> tuple[bool, str]:
        """
        Valida las credenciales ingresadas por el usuario antes de procesar el login,
        evitando valores vacíos o con formato incorrecto.
        """
        if not isinstance(username, str) or not username.strip():
            return (False, "El campo 'Usuario' no puede estar vacío.")
        if not isinstance(clave_plana, str) or not clave_plana.strip():
            return (False, "El campo 'Contraseña' no puede estar vacío.")

        user_limpio = username.strip()
        clave_limpia = clave_plana.strip()

        if len(user_limpio) < 3:
            return (False, "El nombre de usuario ingresado es inválido (mínimo 3 caracteres).")
        if not re.match(r"^[a-zA-Z0-9_.-]+$", user_limpio):
            return (False, "El nombre de usuario contiene caracteres no permitidos.")
        if len(clave_limpia) < 4:
            return (False, "La contraseña ingresada es inválida (mínimo 4 caracteres).")

        return (True, "Formato de credenciales válido.")

    def verificar_credencial(self, clave_ingresada: str) -> bool:
        """
        Verifica la contraseña ingresada utilizando Argon2id.
        """
        if not isinstance(clave_ingresada, str) or not clave_ingresada.strip():
            return False
        try:
            return self._password_hasher.verify(
            self._password_hash,
            clave_ingresada.strip()
        )
        except (VerifyMismatchError, VerificationError, ValueError):
            return False

    def __str__(self) -> str:
        id_str = self.id_usuario if self.id_usuario is not None else "Nuevo"
        hash_resumen = f"{self.password_hash[:12]}...{self.password_hash[-6:]}"
        return (
            f"Usuario [ID: {id_str}] | "
            f"Login: {self.username} | "
            f"RUT empleado: {self.empleado.rut} | "
            f"Administrador: {self.rol_admin} | "
            f"Hash Argon2id: {hash_resumen}"
        )