from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('salvar_pessoa/', views.salvar_pessoa, name='salvar_pessoa'),
    path('editar_pessoa/<int:pessoa_id>/', views.editar_pessoa, name='editar_pessoa'),
    path('deletar_pessoa/<int:pessoa_id>/', views.deletar_pessoa, name='deletar_pessoa'),
]
