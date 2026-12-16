from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers
from .models import Libro


class RegistroUsuarioSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        error_messages={
            "blank": "El nombre de usuario no puede estar vacío.",
            "required": "El nombre de usuario es obligatorio.",
        }
    )

    password = serializers.CharField(
        write_only=True,
        min_length=8,
        error_messages={
            "min_length": "El campo contraseña debe tener al menos 8 caracteres.",
            "blank": "El campo contraseña no puede estar vacío.",
            "required": "El campo contraseña es obligatorio.",
        },
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def validate_username(self, value):
        nombre_limpio = value.strip()
        if User.objects.filter(username__iexact=nombre_limpio).exists():
            raise serializers.ValidationError(
                "Este nombre de usuario ya está registrado. Elige otro."
            )
        return nombre_limpio

    def validate_password(self, value):
        if value.isdigit():
            raise serializers.ValidationError(
                "La contraseña no puede contener solo números."
            )

        try:
            validate_password(value)
        except DjangoValidationError:
            raise serializers.ValidationError(
                "La contraseña es demasiado común o fácil de adivinar. Usa letras y números."
            )

        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class LibroSerializer(serializers.ModelSerializer):
    foto = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = Libro
        fields = ['id', 'nombre', 'descripcion', 'categoria', 'ubicacion', 'usuario_id', 'foto']
        read_only_fields = ['usuario_id']

    def validate_foto(self, archivo):
        if archivo is None:
            return archivo
        max_bytes = 8 * 1024 * 1024  # 8 MB
        if archivo.size > max_bytes:
            raise serializers.ValidationError("La imagen no puede superar los 8 MB.")
        tipos_permitidos = ("image/jpeg", "image/jpg", "image/png", "image/webp")
        content_type = getattr(archivo, "content_type", None)
        if content_type and content_type not in tipos_permitidos:
            raise serializers.ValidationError("Solo se aceptan imágenes JPG, PNG o WEBP.")
        return archivo