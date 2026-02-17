from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Note

class UserSerializer(serializers.ModelSerializer):
    # We set password to write_only so it never gets sent back in a GET request
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        # Use create_user to ensure the password is encrypted/hashed automatically
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user

class NoteSerializer(serializers.ModelSerializer):
    # 'owner' is read_only because we'll pull it from the request in the view
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Note
        fields = [
            'id', 
            'title', 
            'content', 
            'is_archived', 
            'created_at', 
            'updated_at', 
            'owner'
        ]