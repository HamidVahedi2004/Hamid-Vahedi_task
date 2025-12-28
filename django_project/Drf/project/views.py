from django.shortcuts import render
from rest_framework import generics
from .models import Message
from .serializers import MessageSerializers

# Create your views here.
class MessageCreateApiView(generics.ListCreateAPIView):
    queryset= Message.objects.all().order_by('-created_at')
    serializer_class= MessageSerializers