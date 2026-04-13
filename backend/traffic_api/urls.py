from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PollutionDataViewSet,
    TrafficDataViewSet,
    traffic_dashboard,
    pollution_dashboard,
    main_dashboard,
    home_page,
    register,
    landing_page,
    land_use_dashboard,
    about_us_page,   # <--- ADD
    contact_page,    # <--- ADD
    faq_page
)
from django.contrib.auth import views as auth_views

router = DefaultRouter()
router.register(r'pollution', PollutionDataViewSet, basename='pollution-api')
router.register(r'traffic', TrafficDataViewSet, basename='traffic-api')

urlpatterns = [
    path('api/', include(router.urls)),
    
    # This is the new landing page logic
    path('', landing_page, name='landing-page'),
    path('home/', home_page, name='home'),
    path('about-us/', about_us_page, name='about-us'),
    path('contact/', contact_page, name='contact'),
    path('faq/', faq_page, name='faq'),
    path('dashboard/', main_dashboard, name='dashboard'),
    path('traffic/', traffic_dashboard, name='traffic'),
    path('pollution/', pollution_dashboard, name='pollution'),
    path('land-use/', land_use_dashboard, name='land-use'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/register/', register, name='register'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]