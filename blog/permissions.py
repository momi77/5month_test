from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    """Разрешает изменение только владельцу объекта"""
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
