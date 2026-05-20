from django.shortcuts import render

# Esta era tu vista anterior (la puedes dejar ahí por si acaso)
def vista_login(request):
    return render(request, 'evaluaciones/login.html')

# AGREGAMOS ESTA NUEVA VISTA:
def vista_inicio(request):
    return render(request, 'evaluaciones/inicio.html')

# AGREGAMOS ESTAS VISTAS PARA LOS JUEGOS:
def vista_ejercicio_1(request):
    return render(request, 'evaluaciones/ejercicio_1.html')

def vista_ejercicio_2(request):
    return render(request, 'evaluaciones/ejercicio_2.html')

def vista_ejercicio_3(request):
    return render(request, 'evaluaciones/ejercicio_3.html')

def vista_finalizado(request):
    return render(request, 'evaluaciones/finalizado.html')