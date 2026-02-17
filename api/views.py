from django.shortcuts import render
from .models import Note
from django.contrib.auth.models import User
from rest_framework import viewsets, generics, permissions, filters  # Added 'generics' here
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework import viewsets, permissions
from .models import Note
from .serializer import NoteSerializer,UserSerializer
from .permissions import IsOwner

class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        """
        This restricts the list of notes so that a user 
        only sees the ones they created.
        """
        return Note.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        """
        This automatically sets the 'owner' field to the 
        currently logged-in user when a note is saved.
        """
        serializer.save(owner=self.request.user)
        
class UserCreate(generics.CreateAPIView):
    """View for user registration"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]  # Anyone can sign up

class NoteViewSet(viewsets.ModelViewSet):
    """ViewSet for Note CRUD operations"""
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    
    # Enable Search functionality
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'content']

    def get_queryset(self):
        """
        1. Filter by the logged-in user.
        2. Optionally filter by ?archived=true/false query parameter.
        """
        user = self.request.user
        queryset = Note.objects.filter(owner=user)
        
        # Filtering logic for ?is_archived=true
        is_archived = self.request.query_params.get('archived')
        if is_archived is not None:
            # Convert string param to boolean
            queryset = queryset.filter(is_archived=is_archived.lower() == 'true')
            
        return queryset

    def perform_create(self, serializer):
        """Automatically set the owner to the current user"""
        serializer.save(owner=self.request.user)