"""
URL configuration for lojaroupa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from app import views as views_loja
from carrinho import views as views_carrinho
from cadastro import views as cadastro_views
from login import views as login_views
from painel import views as painel_views



urlpatterns = [
   
   
    path('home/', views_loja.home, name='home'),
    path('', views_loja.home, name='home'),
    path('carrinho/', views_carrinho.carrinho, name='carrinho'),
    path('cadastro/', cadastro_views.cadastro, name='cadastro'), 
    path('login/', login_views.login_view, name='login'), 
    path('logout/', login_views.logout_view, name='logout'), 
    path('painel/', painel_views.painel, name='painel'),  
    path('cadastrar/', painel_views.cadastrar_produto, name='cadastrar_produto'),
    path('deletarproduto/<int:id>', painel_views.deletarproduto, name='deletarproduto'), # <-- Usando painel_views
]

            
                  



  
