from django.shortcuts import render
from .models import Shortcut

def index(request):
    apps = Shortcut.objects.all() # <--- Utilisez .objects.all()
    return render(request, 'index.html', {'apps': apps})