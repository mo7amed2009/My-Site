from django.urls import path
from .views import ProjectsDetils , ProjectList

urlpatterns=[
    path('all/',ProjectList.as_view()),
    path('<slug:slug>/', ProjectsDetils.as_view())
    
]