from django.contrib.auth.backends import BaseBackend
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, AuthenticationFailed
from .models import Admin, Student
import bcrypt

class CustomAuthBackend(BaseBackend):
    def authenticate(self, request, email=None, password=None, **kwargs):
        try:
            admin = Admin.objects.get(email=email)
            if bcrypt.checkpw(password.encode('utf-8'), admin.password.encode('utf-8')):
                return admin
        except Admin.DoesNotExist:
            pass

        try:
            student = Student.objects.get(email=email)
            if bcrypt.checkpw(password.encode('utf-8'), student.password.encode('utf-8')):
                return student
        except Student.DoesNotExist:
            pass

        return None

    def get_user(self, user_id):
        try:
            admin = Admin.objects.get(pk=user_id)
            return admin
        except Admin.DoesNotExist:
            pass

        try:
            student = Student.objects.get(pk=user_id)
            return student
        except Student.DoesNotExist:
            pass
        return None

class CustomJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        try:
            user_id = validated_token['user_id']
            # Essayer de trouver l'utilisateur dans Admin puis Student
            try:
                return Admin.objects.get(pk=user_id)
            except Admin.DoesNotExist:
                pass
            
            try:
                return Student.objects.get(pk=user_id)
            except Student.DoesNotExist:
                pass
                
            raise AuthenticationFailed('User not found')
        except (KeyError, TypeError):
            raise InvalidToken('Token contained no recognizable user identification')
