from rest_framework import viewsets, permissions
from .models import Voter
from .serializers import VoterSerializer

# Create your views here.


class VoterViewSet(viewsets.ModelViewSet):
    queryset = Voter.objects.all()
    serializer_class = VoterSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]