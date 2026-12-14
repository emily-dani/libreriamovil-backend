from .repositories import LibroRepository

class LibroService:
    @staticmethod
    def listar_libros():
        return LibroRepository.obtener_todos()

    @staticmethod
    def obtener_libro(libro_id):
        return LibroRepository.obtener_por_id(libro_id)

    @staticmethod
    def crear_libro(datos_validados):
        # Aquí puedes agregar reglas de negocio extra si las necesitas
        datos_validados['nombre'] = datos_validados['nombre'].strip()
        return LibroRepository.crear(datos_validados)

    @staticmethod
    def actualizar_libro(libro_id, datos_validados):
        libro = LibroRepository.obtener_por_id(libro_id)
        if not libro:
            return None
        if 'nombre' in datos_validados:
            datos_validados['nombre'] = datos_validados['nombre'].strip()
        return LibroRepository.actualizar(libro, datos_validados)

    @staticmethod
    def eliminar_libro(libro_id):
        libro = LibroRepository.obtener_por_id(libro_id)
        if not libro:
            return False
        LibroRepository.eliminar(libro)
        return True