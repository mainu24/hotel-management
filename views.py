from django.shortcuts import render

from rest_framework import viewsets
from.models import hotelDetails
from.serializers import hotelDetailsSerializer
class hotelDetailsViewSet (viewsets.ModelViewSet):
    queryset = hotelDetails.objects.all().order_by('-created_at')
    serializer_class = hotelDetailsSerializer