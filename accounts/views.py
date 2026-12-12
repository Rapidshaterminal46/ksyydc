# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.views.generic import FormView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login


class LoginPageView(LoginView):
    template_name = 'base/login.html'
    fields = '__all__'
    # redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('home')


class SignupView(FormView):
    template_name = 'base/signup.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()
        if user is not None:
            login(self.request, user)
        return super(SignupView, self).form_valid(form)

    def get(self, request, *args, **kwargs):
        if self.request.user.is_authenticated:
            return redirect('login')
        return super().get(request, *args, **kwargs)


class MyAccountView(LoginRequiredMixin, TemplateView):
    template_name = "base/my-accounts.html"
