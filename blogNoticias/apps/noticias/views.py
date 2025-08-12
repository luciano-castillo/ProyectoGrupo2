from django.shortcuts import render


def plantilla_base(request):
    return render(request, 'base.html')

def test_view(request):
    return render(request, 'test.html')

def inicio(request):
    return render(request, 'inicio.html')  # Por ahora puede ser un HTML vacío

