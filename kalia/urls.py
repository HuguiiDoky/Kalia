"""
URL configuration for kalia project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from evaluaciones import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.vista_login, name='login'), # Dejamos el login en su propia ruta
    
    # AGREGAMOS ESTA NUEVA RUTA COMO LA PRINCIPAL (comillas vacías):
    path('', views.vista_inicio, name='inicio'), 

    # RUTAS DE LOS JUEGOS:
    path('ejercicio-1/', views.vista_ejercicio_1, name='ejercicio_1'),
    path('ejercicio-2/', views.vista_ejercicio_2, name='ejercicio_2'),
    path('ejercicio-3/', views.vista_ejercicio_3, name='ejercicio_3'),
    path('finalizado/', views.vista_finalizado, name='finalizado'),
]
