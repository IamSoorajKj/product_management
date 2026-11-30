from rest_framework import serializers

from django.contrib.auth.models import User

class  AdminSerializer(serializers.ModelSerializer):

  class Meta:

    model=User
    
    fields=['username','password','email']
  
  def create(self,validated_data):

    return User.objects.create_superuser(**validated_data)
  

class UserSerializer(AdminSerializer):

  def create(self,validated_data):

    return User.objects.create_user(**validated_data)
    
