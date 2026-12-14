from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in permissions.SAFE_METHODS:  # GET (usuarios normales y admin)
            return True
        return request.user.is_staff  # POST, PUT, DELETE (solo superuser)