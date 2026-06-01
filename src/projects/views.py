from django.shortcuts import render
from rest_framework import generics
from .models import Projects
from .serializer import ProjectSerializer
# Create your views here.

class ProjectList(generics.ListAPIView):
    
    queryset = Projects.objects.filter(is_active=True)
    
    serializer_class = ProjectSerializer
    
class ProjectsDetils(generics.RetrieveAPIView):
    
    queryset = Projects.objects.filter(is_active=True)
    
    serializer_class = ProjectSerializer
    
    lookup_field = 'slug'