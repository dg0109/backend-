from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria
from django.db.models import Q

def lista_productos_por_categoria(request, cat_id=None):
    categorias = Categoria.objects.all()
    categoria_actual = None

    productos = Producto.objects.filter(Q(nombre__icontains='iPhone') | Q(descripcion__icontains='iPhone'))

    if cat_id:
        categoria_actual = get_object_or_404(Categoria, pk=cat_id)
        productos = productos.filter(categoria=categoria_actual)

    if categoria_actual:
        titulo = categoria_actual.nombre
    else:
        titulo = "iPhoneDG"

    context = {
        'titulo': titulo,
        'productos': productos,
        'categorias': categorias,
        'categoria_actual': categoria_actual,
    }
    return render(request, 'productos/lista_productos.html', context)

def detalle_producto(request, producto_pk):
    producto = get_object_or_404(Producto, pk=producto_pk)

    context = {
        'producto': producto,
        'titulo': producto.nombre
    }
    return render(request, 'productos/detalle_producto.html', context)