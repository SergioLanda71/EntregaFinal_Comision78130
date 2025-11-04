from django.views.generic import TemplateView
from django.shortcuts import render

class HomeView(TemplateView):
    template_name = "core/home.html"

def about(request):
    return render(request, "core/about.html")
