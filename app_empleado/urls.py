# app_empleado/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('registrar-nuevo-empleado/', views.registrar_empleado,
         name='registrar_empleado'),
    path('lista-de-empleados/', views.listar_empleados, name='listar_empleados'),

    path('detalles-del-empleado/<int:id>/', # Cambiado a int:id para mejor práctica
         views.detalles_empleado, name='detalles_empleado'),

    path('formulario-para-actualizar-empleado/<int:id>/', # Cambiado a int:id
         views.view_form_update_empleado, name='view_form_update_empleado'),

    path('actualizar-empleado/<int:id>/', # Cambiado a int:id
         views.actualizar_empleado, name='actualizar_empleado'),
    path('eliminar-empleado/', views.eliminar_empleado, name='eliminar_empleado'),
]