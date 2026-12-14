from django.urls import path
from .views import LibroListaCrearController, LibroDetalleController

urlpatterns = [
    path('libros/', LibroListaCrearController.as_view(), name='libros-lista-crear'),
    path('libros/<str:libro_id>/', LibroDetalleController.as_view(), name='libros-detalle'),
]