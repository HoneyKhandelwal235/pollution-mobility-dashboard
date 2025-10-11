from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from .models import PollutionData, TrafficData
from .serializers import PollutionDataSerializer, TrafficDataSerializer
from django.urls import reverse

# API VIEWS
class PollutionDataViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PollutionData.objects.all().order_by('-timestamp')
    serializer_class = PollutionDataSerializer

class TrafficDataViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TrafficData.objects.all().order_by('-timestamp')
    serializer_class = TrafficDataSerializer

# FRONTEND VIEWS
def home_page(request):
    """
    Renders the home page.
    """
    return render(request, 'traffic_api/home.html')

@login_required
def main_dashboard(request):
    """
    Renders the main integrated dashboard for authenticated users.
    """
    return render(request, 'traffic_api/dashboard.html')

@login_required
def traffic_dashboard(request):
    """
    Renders the dedicated traffic dashboard page for authenticated users.
    """
    return render(request, 'traffic_api/traffic.html')

@login_required
def pollution_dashboard(request):
    """
    Renders the dedicated pollution dashboard page for authenticated users.
    """
    return render(request, 'traffic_api/pollution.html')

def register(request):
    """
    Handles user registration.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

def landing_page(request):
    """
    The main landing page. If the user is authenticated, redirect to the homepage.
    Otherwise, redirect to the login page.
    """
    if request.user.is_authenticated:
        return redirect('home')
    else:
        return redirect('login')