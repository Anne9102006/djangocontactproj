from django.urls import include, path
from rest_framework import routers
from .views import SuperheroViewSet

router=routers.DefaultRouter()
router.register(r'Superhero',viewset=SuperheroViewSet)

urlpatterns= [

    path('',include(router.urls))
]