# whatsappwebhook/urls.py
from django.urls import path
from . import views
from . views import home, whatsapp_webhook
from django.views.generic import RedirectView

urlpatterns = [
    path('', home, name='home'),
    path('', views.whatsapp_webhook, name='webhook'),
    path('', RedirectView.as_view(url='/webhook/')),  # Redirect root to webhook
]