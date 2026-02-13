from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

# Configuration du routeur
router = DefaultRouter()
router.register(r'admins', views.AdminViewSet, basename='admin')
router.register(r'students', views.StudentViewSet, basename='student')

# Configuration des routes API
urlpatterns = [
    # Authentification
    path('login/', views.LoginView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Profil utilisateur
    path('profile/', views.ProfileView.as_view(), name='profile'),

    # Inclure les vues du routeur
    path('', include(router.urls)),

    # Interface d'administration de l'API (pour la documentation)
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
