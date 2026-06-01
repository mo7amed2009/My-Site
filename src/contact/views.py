from django.shortcuts import render
from rest_framework import generics
from .models import ContactMassege
from .serializer import ContactMassegeSerializer
# Create your views here.


class MassegeCreateView(generics.CreateAPIView):
    
    queryset =  ContactMassege.objects.all()
    
    serializer_class = ContactMassegeSerializer