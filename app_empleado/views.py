# app_empleado/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado

# CREATE (Crear)
def registrar_empleado(request):
    if request.method == 'POST':
        # Obtener los datos del formulario
        nombre = request.POST.get('nombre_empleado')
        apellido = request.POST.get('apellido_empleado')
        email = request.POST.get('email_empleado')
        edad = request.POST.get('edad_empleado')
        genero = request.POST.get('genero_empleado')
        salario = request.POST.get('salario_empleado')
        foto = request.FILES.get('foto_empleado')

        # Crear y guardar el nuevo empleado
        Empleado.objects.create(
            nombre_empleado=nombre,
            apellido_empleado=apellido,
            email_empleado=email,
            edad_empleado=edad,
            genero_empleado=genero,
            salario_empleado=salario if salario else None,
            foto_empleado=foto
        )
        return redirect('inicio')
    
    # Si es GET, simplemente muestra el formulario
    return render(request, 'app_empleado/form_empleado.html')

# READ (Leer) - Vista de Inicio / Lista
def inicio(request):
    empleados = Empleado.objects.all()
    context = {'empleados': empleados}
    return render(request, 'inicio.html', context)

# Vista para la URL /lista-de-empleados/ que simplemente redirige a inicio
def listar_empleados(request):
    return redirect('inicio')

# READ (Leer) - Detalles de un empleado
def detalles_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    context = {'empleado': empleado}
    return render(request, 'app_empleado/detalle_empleado.html', context)

# UPDATE (Actualizar) - Mostrar el formulario con datos existentes
def view_form_update_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    context = {'empleado': empleado}
    return render(request, 'app_empleado/form_actualizar_empleado.html', context)

# UPDATE (Actualizar) - Procesar el formulario de actualización
def actualizar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    
    if request.method == 'POST':
        # Obtener los datos del formulario
        empleado.nombre_empleado = request.POST.get('nombre_empleado')
        empleado.apellido_empleado = request.POST.get('apellido_empleado')
        empleado.email_empleado = request.POST.get('email_empleado')
        empleado.edad_empleado = request.POST.get('edad_empleado')
        empleado.genero_empleado = request.POST.get('genero_empleado')
        salario = request.POST.get('salario_empleado')
        empleado.salario_empleado = salario if salario else None
        
        # Si se subió una nueva foto, la actualizamos. Si no, dejamos la anterior.
        if 'foto_empleado' in request.FILES:
            empleado.foto_empleado = request.FILES['foto_empleado']
            
        empleado.save()
        return redirect('inicio')
    
    # Si no es POST, redirigimos a la página de inicio (no debería pasar)
    return redirect('inicio')


# DELETE (Eliminar)
def eliminar_empleado(request):
    if request.method == 'POST':
        empleado_id = request.POST.get('empleado_id')
        empleado = get_object_or_404(Empleado, id=empleado_id)
        empleado.delete()
    return redirect('inicio')