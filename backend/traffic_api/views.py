from django.shortcuts import render, redirect
# You can remove the unused line: # REMOVE: from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
# Ensure UserProfile is imported
from .models import PollutionData, TrafficData, UserProfile 
from .serializers import PollutionDataSerializer, TrafficDataSerializer
from django.urls import reverse
from .forms import CustomUserCreationForm # Import your custom form
from django.core.exceptions import ObjectDoesNotExist # <-- ADDED for error handling
from django.db.models import Max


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
    Renders the main integrated dashboard for authenticated users,
    passing the user's role for content customization.
    """
    # --- ROLE FETCHING LOGIC ADDED HERE ---
    try:
        # Access the role stored in the UserProfile model
        user_role = request.user.userprofile.role
    except ObjectDoesNotExist:
        # Fallback to 'Citizen' if a UserProfile is not found (e.g., a superuser)
        user_role = 'Citizen'

    context = {
        'user_role': user_role,
        # You can pass other context variables here if needed
    }
    return render(request, 'traffic_api/dashboard.html', context)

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

@login_required
def land_use_dashboard(request):
    """
    Renders the dedicated Land Use & Pricing dashboard ONLY if the user is a Planner.
    """
    # --- CRITICAL ACCESS CONTROL LOGIC ---
    try:
        user_role = request.user.userprofile.role
    except ObjectDoesNotExist:
        user_role = 'Citizen'

    if user_role != 'Planner':
        # If the user is not a Planner, forbid access
        from django.http import HttpResponseForbidden # Local import for convenience
        return HttpResponseForbidden("Access Denied: This dashboard is restricted to Urban Planners.")
    # --- END CRITICAL ACCESS CONTROL LOGIC ---

    context = {
        'user_role': user_role,
    }
    return render(request, 'traffic_api/land_use.html', context)


def register(request):
    """
    Handles user registration.
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST) 
        if form.is_valid():
            form.save() # Saves the user and creates the UserProfile
            return redirect('login') 
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

def landing_page(request):
    """
    The main landing page. If the user is authenticated, redirect to the homepage.
    Otherwise, redirect to the login page.
    """
    logout(request) 
    
    # After logging out, the user is guaranteed to be unauthenticated.
    # The initial check in your code is technically unnecessary now, but keeping it simple:
    return redirect('login')
    # if request.user.is_authenticated:
    #     return redirect('home')
    # else:
    #     return redirect('login')

def about_us_page(request):
    """Renders the About Us page."""
    return render(request, 'traffic_api/about_us.html', {'page_title': 'ABOUT US'})

def contact_page(request):
    """Renders the Contact page."""
    return render(request, 'traffic_api/contact.html', {'page_title': 'CONTACT'})

def faq_page(request):
    """Renders the FAQ page."""
    return render(request, 'traffic_api/faq.html', {'page_title': 'FAQ'})