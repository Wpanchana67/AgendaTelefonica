from dataclasses import dataclass
from typing import List


# ==========================================
# 1. DEFINICIÓN DE LA ESTRUCTURA (REGISTRO)
# ==========================================
@dataclass
class Contacto:
    """Clase que actúa como un registro/estructura para almacenar los datos de un contacto."""
    nombre: str
    telefono: str
    correo: str


# ==========================================
# 2. DEFINICIÓN DE LA CLASE CONTROLADORA
# ==========================================
class Agenda:
    """Clase principal que maneja el vector (lista) de contactos mediante POO."""

    def __init__(self):
        # Inicializamos nuestro "vector" vacío para almacenar los registros de contactos
        self._contactos: List[Contacto] = []

    def agregar_contacto(self, nombre: str, telefono: str, correo: str) -> None:
        """Crea un registro Contacto y lo añade al vector."""
        nuevo_contacto = Contacto(nombre=nombre, telefono=telefono, correo=correo)
        self._contactos.append(nuevo_contacto)
        print(f"\n✅ ¡Contacto '{nombre}' agregado con éxito!")

    def mostrar_contactos(self) -> None:
        """Reportería: Visualiza todos los elementos de la estructura de datos."""
        if not self._contactos:
            print("\n📭 La agenda está vacía.")
            return

        print("\n==================================================")
        print("                REPORTE DE CONTACTOS              ")
        print("==================================================")
        print(f"{'Índice':<8}{'Nombre':<20}{'Teléfono':<15}{'Correo':<20}")
        print("-" * 65)
        for i, contacto in enumerate(self._contactos):
            print(f"{i:<8}{contacto.nombre:<20}{contacto.telefono:<15}{contacto.correo:<20}")
        print("==================================================")

    def buscar_contacto(self, nombre_buscar: str) -> None:
        """Reportería: Consulta elementos específicos dentro de la estructura."""
        encontrados = [c for c in self._contactos if nombre_buscar.lower() in c.nombre.lower()]

        if not encontrados:
            print(f"\n🔍 No se encontraron contactos que coincidan con '{nombre_buscar}'.")
            return

        print(f"\n🔍 Resultados de la búsqueda para '{nombre_buscar}':")
        print("-" * 65)
        for contacto in encontrados:
            print(f"👤 Nombre: {contacto.nombre} | 📞 Tel: {contacto.telefono} | ✉️ Correo: {contacto.correo}")
        print("-" * 65)


# ==========================================
# 3. INTERFAZ DE USUARIO POR CONSOLA
# ==========================================
def menu_principal():
    agenda = Agenda()

    # Algunos datos de prueba iniciales
    agenda.agregar_contacto("Juan Pérez", "0991234567", "juan@mail.com")
    agenda.agregar_contacto("María López", "0987654321", "maria@mail.com")

    while True:
        print("\n--- MENÚ AGENDA TELEFÓNICA ---")
        print("1. Agregar nuevo contacto")
        print("2. Ver todos los contactos (Reporte)")
        print("3. Buscar contacto por nombre")
        print("4. Salir")

        opcion = input("Seleccione una opción (1-4): ").strip()

        if opcion == "1":
            nombre = input("Ingrese el nombre completo: ").strip()
            telefono = input("Ingrese el número de teléfono: ").strip()
            correo = input("Ingrese el correo electrónico: ").strip()
            if nombre and telefono:
                agenda.agregar_contacto(nombre, telefono, correo)
            else:
                print("⚠️ El nombre y el teléfono son campos obligatorios.")

        elif opcion == "2":
            agenda.mostrar_contactos()

        elif opcion == "3":
            nombre_buscar = input("Ingrese el nombre a buscar: ").strip()
            agenda.buscar_contacto(nombre_buscar)

        elif opcion == "4":
            print("\n👋 ¡Gracias por usar el sistema de agenda! Saliendo...")
            break
        else:
            print("⚠️ Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu_principal()