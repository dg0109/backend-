from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_productos_por_categoria, name='lista_productos'),
    path('categoria/<int:cat_id>/', views.lista_productos_por_categoria, name='productos_por_categoria'),
    path('detalle/<int:producto_pk>/', views.detalle_producto, name='detalle_producto'),
]