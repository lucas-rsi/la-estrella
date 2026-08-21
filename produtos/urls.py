from django.urls import path
from . import views

urlpatterns = [
    path('',views.listar_produtos, name='listar_produtos'),
    path('cadastrar/', views.criar_produto, nome='cadastrar_produto'),
]