from rest_framework import permissions

class IsAdmin(permissions.BasePermission):
    """
    Permission personnalisée pour vérifier si l'utilisateur est un administrateur.
    """
    def has_permission(self, request, view):
        # Vérifie si l'utilisateur existe et a un attribut 'role' égal à 'admin'
        # Pas besoin de vérifier is_authenticated car JWT s'en charge déjà
        return bool(request.user and hasattr(request.user, 'role') and request.user.role == 'admin')

class IsAuthenticatedCustom(permissions.BasePermission):
    """
    Permission personnalisée pour vérifier si l'utilisateur est authentifié.
    """
    def has_permission(self, request, view):
        # Vérifie si l'utilisateur existe (JWT valide)
        return request.user is not None
