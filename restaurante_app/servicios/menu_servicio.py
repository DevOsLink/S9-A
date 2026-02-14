# ============================================
# SERVICIO: Gestión del Menú
# CRUD de Platillos
# ============================================

from modelos.platillo import Platillo


class MenuServicio:

    def __init__(self):
        self.platillos = []  # Lista (estructura de datos vista en clase)

    # ----------- AGREGAR -----------
    def agregar_platillo(self):

        try:
            id_p = int(input("ID: "))
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            categoria = input("Categoría: ")

            # Validar duplicado
            if self.buscar_por_id(id_p):
                print("⚠️ Ya existe un platillo con ese ID")
                return

            nuevo = Platillo(id_p, nombre, precio, categoria)
            self.platillos.append(nuevo)

            print("✅ Platillo agregado")

        except ValueError:
            print("⚠️ Error en los datos ingresados")

    # ----------- LISTAR -----------
    def listar_platillos(self):

        if not self.platillos:
            print("📭 No hay platillos registrados")
            return

        print("\n📋 MENÚ DEL RESTAURANTE")
        for p in self.platillos:
            print(p)

    # ----------- BUSCAR -----------
    def buscar_por_id(self, id_platillo):

        for p in self.platillos:
            if p.get_id() == id_platillo:
                return p

        return None

    # ----------- ACTUALIZAR -----------
    def actualizar_platillo(self):

        try:
            id_p = int(input("ID a actualizar: "))
            platillo = self.buscar_por_id(id_p)

            if not platillo:
                print("❌ Platillo no encontrado")
                return

            nuevo_nombre = input("Nuevo nombre: ")
            nuevo_precio = float(input("Nuevo precio: "))
            nueva_categoria = input("Nueva categoría: ")

            platillo.set_nombre(nuevo_nombre)
            platillo.set_precio(nuevo_precio)
            platillo.set_categoria(nueva_categoria)

            print("✅ Platillo actualizado")

        except ValueError:
            print("⚠️ Datos inválidos")

    # ----------- ELIMINAR -----------
    def eliminar_platillo(self):

        try:
            id_p = int(input("ID a eliminar: "))
            platillo = self.buscar_por_id(id_p)

            if not platillo:
                print("❌ Platillo no encontrado")
                return

            self.platillos.remove(platillo)
            print("🗑️ Platillo eliminado")

        except ValueError:
            print("⚠️ ID inválido")