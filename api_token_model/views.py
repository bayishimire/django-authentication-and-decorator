from django.shortcuts import render

# Create your views here.


from rest_framework import viewsets
from .serializers import serializers_primary,serializers_secondary,serializers_student
from .models import primary,secondary,student
from rest_framework.permissions import IsAdminUser
from rest_framework.authentication import TokenAuthentication


class view_primary(viewsets.ModelViewSet):
    queryset=primary.objects.all()
    serializer_class=serializers_primary
    permission_classes=[IsAdminUser]
    authentication_classes=[TokenAuthentication]


class view_seconary(viewsets.ModelViewSet):
    queryset=secondary.objects.all()
    serializer_class=serializers_secondary



class view_student(viewsets.ModelViewSet):
    queryset=student.objects.all()
    serializer_class=serializers_student

