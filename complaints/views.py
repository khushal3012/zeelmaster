from django.shortcuts import render, get_object_or_Medium, redirect
from django.contrib import messages
from .models import Complaint
from .forms import ComplaintForm

def complaint_list(request):
    complaints = Complaint.objects.all()
    return render(request, 'complaints/complaint_list.html', {'complaints': complaints})

def complaint_detail(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    return render(request, 'complaints/complaint_detail.html', {'complaint': complaint})

def complaint_create(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Complaint registered successfully!')
            return redirect('complaints:complaint_list')
    else:
        form = ComplaintForm()
    return render(request, 'complaints/complaint_form.html', {'form': form, 'action': 'Create'})

def complaint_edit(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method == 'POST':
        form = ComplaintForm(request.POST, instance=complaint)
        if form.is_valid():
            form.save()
            messages.success(request, 'Complaint updated successfully!')
            return redirect('complaints:complaint_list')
    else:
        form = ComplaintForm(instance=complaint)
    return render(request, 'complaints/complaint_form.html', {'form': form, 'action': 'Update'})