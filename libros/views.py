from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from .models import Libro
from .serializers import LibroSerializer, RegistroUsuarioSerializer
from .services import LibroService


class RegistroUsuarioView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegistroUsuarioSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"mensaje": "Usuario creado correctamente"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PerfilUsuarioView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "id": request.user.id,
            "username": request.user.username,
            "first_name": request.user.first_name,
            "email": request.user.email,
            "es_admin": request.user.is_superuser,
        })

    def patch(self, request):
        user = request.user
        nuevo_nombre = request.data.get("nombre_completo", "").strip()
        nuevo_email = request.data.get("email", "").strip()

        if nuevo_nombre:
            if User.objects.filter(username=nuevo_nombre).exclude(id=user.id).exists():
                return Response(
                    {"username": ["Este nombre de usuario ya está en uso."]},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            user.username = nuevo_nombre
            user.first_name = nuevo_nombre

        if nuevo_email:
            user.email = nuevo_email

        user.save()
        return Response({
            "id": user.id,
            "username": user.username,
            "first_name": user.first_name,
            "email": user.email,
            "es_admin": user.is_superuser,
        }, status=status.HTTP_200_OK)

    def put(self, request):
        return self.patch(request)

    def delete(self, request):
        request.user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class LibroListaCrearController(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]

    def get(self, request):
        libros = Libro.objects.all()
        paginator = PageNumberPagination()
        pagina = paginator.paginate_queryset(libros, request)
        serializer = LibroSerializer(pagina, many=True, context={'request': request})
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = LibroSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            datos = serializer.validated_data
            datos['usuario_id'] = str(request.user.id)
            libro = LibroService.crear_libro(datos)
            return Response(
                LibroSerializer(libro, context={'request': request}).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LibroDetalleController(APIView):
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]

    def get(self, request, libro_id):
        libro = Libro.objects.filter(id=libro_id).first()
        if not libro:
            return Response({"error": "Libro no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        return Response(LibroSerializer(libro, context={'request': request}).data)

    def put(self, request, libro_id):
        libro = Libro.objects.filter(id=libro_id).first()
        if not libro:
            return Response({"error": "Libro no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        serializer = LibroSerializer(libro, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, libro_id):
        libro = Libro.objects.filter(id=libro_id).first()
        if not libro:
            return Response({"error": "Libro no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        libro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)