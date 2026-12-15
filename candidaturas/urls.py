from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista, name='lista'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('nova/', views.cadastro, name='nova'),
    path('<int:pk>/', views.detalhe, name='detalhe'),
    path('<int:pk>/editar/', views.cadastro, name='editar'),
    path('<int:pk>/excluir/', views.excluir, name='excluir'),
]
