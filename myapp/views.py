
from django.shortcuts import render
from rest_framework import viewsets
from .models import Superhero
from .serializers import SuperheroSerializer

class SuperheroViewSet(viewsets.ModelViewSet):
    queryset=Superhero.objects.all()
    serializer_class=SuperheroSerializer