from rest_framework import viewsets
from .serializers import *


class UserNameViewSet(viewsets.ModelViewSet):
    queryset = UserName.objects.all()
    serializer_class = UserSerializer


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer