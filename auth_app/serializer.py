from rest_framework import serializers
from django.contrib.auth.models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        
    
    def create(self, validated_data):
        print(validated_data, "*********")
        
        password_from_req = validated_data.pop('password')
        print(password_from_req)
        print(validated_data, "##########")
        
        user_obj = User.objects.create(
            username = validated_data['username'],
            email = validated_data['email'],
        )
        
        user_obj.set_password(password_from_req)
        user_obj.save()
        return user_obj