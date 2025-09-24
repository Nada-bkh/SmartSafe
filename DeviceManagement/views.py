from django.shortcuts import render, redirect, get_object_or_404
from .models import Device
from .forms import DeviceForm 
from django.contrib.auth.decorators import login_required


# Dashboard liste
def dashboard(request):
    devices = Device.objects.all()
    return render(request, 'devices/dashboard.html', {'devices': devices})

# Ajouter un dispositif
@login_required
def device_add(request):
    if request.method == 'POST':
        form = DeviceForm(request.POST)
        if form.is_valid():
            device = form.save(commit=False)  # ne sauvegarde pas encore
            device.owner = request.user      # assigne l'utilisateur connecté
            device.save()                    # maintenant on sauvegarde
            return redirect('dashboard')
    else:
        form = DeviceForm()
    return render(request, 'devices/device_form.html', {'form': form, 'title': 'Ajouter un dispositif'})

# Modifier un dispositif
@login_required
def device_edit(request, pk):
    device = get_object_or_404(Device, pk=pk)
    if request.method == 'POST':
        form = DeviceForm(request.POST, instance=device)
        if form.is_valid():
            form.save()  # owner ne change pas
            return redirect('dashboard')
    else:
        form = DeviceForm(instance=device)
    return render(request, 'devices/device_form.html', {'form': form, 'title': 'Modifier un dispositif'})

# Supprimer un dispositif
@login_required
def device_delete(request, pk):
    device = get_object_or_404(Device, pk=pk)
    if request.method == 'POST':
        device.delete()
        return redirect('dashboard')
    return render(request, 'devices/device_confirm_delete.html', {'device': device})
