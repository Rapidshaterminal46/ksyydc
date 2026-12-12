# free signals: https://194-242-56-10.sslip.io/m/gh
from django.urls import path
from .views import HomePageView, AboutPageView, ServicePageView, TeamPageView, WhyPageView


urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('services/', ServicePageView.as_view(), name='service'),
    path('teams/', TeamPageView.as_view(), name='team'),
    path('why/', WhyPageView.as_view(), name='why'),
]
