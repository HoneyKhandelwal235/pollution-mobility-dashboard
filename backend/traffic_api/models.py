# backend/traffic_api/models.py
from django.db import models

class PollutionData(models.Model):
    timestamp = models.DateTimeField()
    location = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    parameter = models.CharField(max_length=50)
    value = models.FloatField()
    unit = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.city} - {self.parameter}: {self.value}"

class TrafficData(models.Model):
    timestamp = models.DateTimeField(db_index=True, unique=True)
    location_name = models.CharField(max_length=255)
    current_speed = models.FloatField()
    free_flow_speed = models.FloatField()
    congestion_level = models.IntegerField()
    jam_factor = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"Traffic at {self.location_name}: {self.congestion_level}"