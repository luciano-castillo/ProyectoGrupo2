from django.shortcuts import render
from apps.noticias.models import Articulo


def Home(request):
    articulos = Articulo.objects.all().order_by('-fecha_creacion')[:6]
    return render(request, 'home.html', {'articulos': articulos})

def test_view(request):
    return render(request,'base.html')


