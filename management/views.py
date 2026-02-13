from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdmin, IsAuthenticatedCustom  # Import de nos permissions personnalisées
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_mongoengine import viewsets
from .models import Admin, Student
from . import serializers
import bcrypt

class AdminViewSet(viewsets.ModelViewSet):
    queryset = Admin.objects.all()
    lookup_field = 'id'
    
    def get_serializer_class(self):
        if self.action == 'create':
            return serializers.AdminCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return serializers.AdminUpdateSerializer
        return serializers.AdminSerializer
    
    def get_permissions(self):
        if self.action == 'create' and Admin.objects.count() == 0:
            return []  # Pas besoin d'authentification pour créer le premier admin
        return [IsAuthenticatedCustom(), IsAdmin()]  # Utilise nos permissions personnalisées

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    lookup_field = 'id'
    
    def get_serializer_class(self):
        if self.action == 'create':
            return serializers.StudentCreateSerializer
        return serializers.StudentSerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticatedCustom()]  # Utilise notre permission personnalisée
        return [IsAuthenticatedCustom(), IsAdmin()]  # Création/modification nécessite admin

class LoginView(APIView):
  def post(self, request):
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
      return Response(
        {'error': 'Veuillez fournir un email et un mot de passe'},
        status=status.HTTP_400_BAD_REQUEST
      )

    user = Student.objects.filter(email=email).first()
    user_type = 'student'

    if not user:
      user = Admin.objects.filter(email=email).first()
      user_type = 'admin'

    if not user or not bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
      return Response(
        {'error': 'Identifiants invalides'},
        status=status.HTTP_401_UNAUTHORIZED
      )

    refresh = RefreshToken.for_user(user)

    if user_type == 'student':
      user_data = serializers.StudentSerializer(user).data
    else:
      user_data = serializers.AdminSerializer(user).data

    return Response({
      'refresh': str(refresh),
      'access': str(refresh.access_token),
      'user_type': user_type,
      'user_id': str(user.id),
      'user': user_data
    })

class ProfileView(APIView):
  permission_classes = [IsAuthenticatedCustom]  # Utilise notre permission personnalisée

  def get(self, request):
    try:
      student = Student.objects.get(email=request.user.email)
      serializer = serializers.StudentSerializer(student)
      user_type = 'student'
    except Student.DoesNotExist:
      try:
        admin = Admin.objects.get(email=request.user.email)
        serializer = serializers.AdminSerializer(admin)
        user_type = 'admin'
      except Admin.DoesNotExist:
        return Response(
          {'error': 'Utilisateur non trouvé'},
          status=status.HTTP_404_NOT_FOUND
        )

    data = serializer.data
    data['user_type'] = user_type
    return Response(data)
