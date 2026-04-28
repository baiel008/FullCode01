from .views import *
from django.urls import path, include
from rest_framework import routers


router = routers.SimpleRouter()
router.register(r'user', UserNameViewSet, basename='user_list')
router.register(r'car', CarViewSet, basename='car_list')


urlpatterns = [
    path('', include(router.urls)),
]