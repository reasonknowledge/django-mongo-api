from rest_framework_mongoengine import serializers as mongo_serializers
from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import Admin, Student
import bcrypt

class StudentSerializer(mongo_serializers.DocumentSerializer):
  class Meta:
    model = Student
    fields = ['id', 'email', 'nom', 'prenom', 'filiere', 'annee']

class StudentCreateSerializer(mongo_serializers.DocumentSerializer):
  email = serializers.EmailField(required=True)
  password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

  class Meta:
    model = Student
    fields = ['email', 'password', 'nom', 'prenom', 'filiere', 'annee']
    extra_kwargs = {
      'nom': {'required': True},
      'prenom': {'required': True}
    }

  def create(self, validated_data):
    if Student.objects(email=validated_data['email']).first():
      raise serializers.ValidationError({"email": "Cet email est déjà utilisé"})

    password = validated_data.pop('password')
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    student = Student(**validated_data, password=hashed.decode('utf-8'))
    student.save()
    return student

class AdminSerializer(mongo_serializers.DocumentSerializer):
  class Meta:
    model = Admin
    fields = ['id', 'email', 'nom', 'role']

class AdminCreateSerializer(mongo_serializers.DocumentSerializer):
  email = serializers.EmailField(required=True)
  password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

  class Meta:
    model = Admin
    fields = ['email', 'password', 'nom', 'role']
    extra_kwargs = {
      'nom': {'required': True}
    }

  def create(self, validated_data):
    if Admin.objects(email=validated_data['email']).first():
      raise serializers.ValidationError({"email": "Cet email est déjà utilisé"})

    password = validated_data.pop('password')
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    admin = Admin(**validated_data, password=hashed.decode('utf-8'))
    admin.save()
    return admin

class AdminUpdateSerializer(mongo_serializers.DocumentSerializer):
  class Meta:
    model = Admin
    fields = ['nom', 'role']

  def update(self, instance, validated_data):
    for key, value in validated_data.items():
      setattr(instance, key, value)
    instance.save()
    return instance
