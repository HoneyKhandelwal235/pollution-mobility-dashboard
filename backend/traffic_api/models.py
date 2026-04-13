# backend/traffic_api/models.py
from django.db import models
from django.contrib.auth.models import User # Corrected import

# --- User Profile Models ---
USER_ROLES = (
    ('Citizen', 'Regular User/Citizen'),
    ('Authority', 'Government Authority'),
    ('Planner', 'Urban Planner'),
)

class UserProfile(models.Model):
    # This links the profile exactly to one Django User
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # This is the new field for classification
    role = models.CharField(
        max_length=20,
        choices=USER_ROLES,
        default='Citizen'
    )

    def __str__(self):
        return f"{self.user.username}'s Profile ({self.role})"

# --- Data Models ---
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
    # Removed unique=True to prevent conflicts with simultaneous data saves
    timestamp = models.DateTimeField(db_index=True)
    location_name = models.CharField(max_length=255)
    current_speed = models.FloatField()
    free_flow_speed = models.FloatField()
    congestion_level = models.IntegerField()
    jam_factor = models.FloatField(blank=True, null=True)
    simulated_chi_score = models.FloatField(default=0.0)

    def __str__(self):
        return f"Traffic at {self.location_name}: {self.congestion_level}"