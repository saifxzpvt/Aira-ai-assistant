from django.urls import path
from . import views

urlpatterns = [
    path('chat/', views.chat, name='chat'),  # This connects to your chat view
]
