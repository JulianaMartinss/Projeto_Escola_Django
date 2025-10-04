from django.urls import path
from . import views

app_name = 'home'  # **essencial para o namespace**
urlpatterns = [
    path('', views.home, name='home'),
]