from rest_framework import viewsets, permissions
from .models import Voter
from .serializers import VoterSerializer

# Create your views here.


class VoterRegistrationPermission(permissions.BasePermission):
    """
    Custom permission to allow anonymous users to create (register) voters only,
    but require authentication for all other operations including reading.
    """
    
    def has_permission(self, request, view):
        # Allow POST (create) for anonymous users (voter registration)
        if request.method == 'POST':
            return True
            
        # For all other methods (GET, PUT, PATCH, DELETE), require authentication
        return request.user and request.user.is_authenticated


class VoterViewSet(viewsets.ModelViewSet):
    queryset = Voter.objects.all()
    serializer_class = VoterSerializer
    permission_classes = [VoterRegistrationPermission]