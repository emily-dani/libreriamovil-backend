from django.db import models


class Libro(models.Model):
    id = models.CharField(primary_key=True, max_length=100)
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField(blank=True, null=True)
    categoria = models.CharField(max_length=100, blank=True, null=True)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)
    usuario_id = models.CharField(max_length=100, blank=True, null=True)
    foto = models.ImageField(upload_to='libros/', blank=True, null=True)
    

    class Meta:
        managed = False
        db_table = 'libro'