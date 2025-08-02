"""
URL configuration for whatsappwebhook project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView  # For redirect functionality

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin interface
    path('webhook/', include('webhook.urls')),  # Your webhook endpoints
    
    # Choose ONE of these root URL options:
    
    # Option 1: Redirect root to webhook
    path('', RedirectView.as_view(url='/webhook/')),
    
    # OR Option 2: Simple welcome page
    # path('', lambda request: HttpResponse("Welcome to WhatsApp Webhook Server")),
    
    # OR Option 3: Directly include webhook at root
    # path('', include('webhook.urls')),
]
