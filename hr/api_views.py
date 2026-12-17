from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Kingdom, KingdomTest
from .serializers import KingdomSerializer, KingdomTestSerializer

class KingdomViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Kingdom.objects.all()
    serializer_class = KingdomSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class KingdomTestViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = KingdomTest.objects.all()
    serializer_class = KingdomTestSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
