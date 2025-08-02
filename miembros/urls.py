from django.urls import include, path
from rest_framework import routers
from .views import SocioViewSet

router = routers.DefaultRouter()
router.register(r'socios', SocioViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
