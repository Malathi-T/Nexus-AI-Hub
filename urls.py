from django.contrib import admin
from django.urls import path # This line is missing!
from portal import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('chat/', views.chatbot_response, name='chat'),
]