from rest_framework import serializers
from .models import PollutionData, TrafficData

class PollutionDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = PollutionData
        fields = '__all__'

class TrafficDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrafficData
        fields = '__all__'