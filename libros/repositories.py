from .models import Libro

class LibroRepository:
    @staticmethod
    def obtener_todos():
        return Libro.objects.all()

    @staticmethod
    def obtener_por_id(libro_id):
        try:
            return Libro.objects.get(id=libro_id)
        except Libro.DoesNotExist:
            return None

    @staticmethod
    def crear(datos_validados):
        return Libro.objects.create(**datos_validados)

    @staticmethod
    def actualizar(libro, datos_validados):
        for campo, valor in datos_validados.items():
            setattr(libro, campo, valor)
        libro.save()
        return libro

    @staticmethod
    def eliminar(libro):
        libro.delete()