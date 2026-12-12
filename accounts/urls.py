# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from django.urls import path
from .views import SignupView, LoginPageView, MyAccountView
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', MyAccountView.as_view(), name='my_account'),
    path('login/', LoginPageView.as_view(), name='login'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('logout/', LogoutView.as_view(next_page="home"), name='logout'),
]
