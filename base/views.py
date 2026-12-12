# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from django.shortcuts import render
from django.views.generic import TemplateView


class HomePageView(TemplateView):
    template_name = 'base/index.html'


class AboutPageView(TemplateView):
    template_name = 'base/about.html'


class ServicePageView(TemplateView):
    template_name = 'base/service.html'


class TeamPageView(TemplateView):
    template_name = 'base/team.html'


class WhyPageView(TemplateView):
    template_name = 'base/why.html'