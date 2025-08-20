
# appointment/views.py
from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib.auth.decorators import login_required

@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()
            return redirect('user_dashboard')  # Replace with your success URL
    else:
        form = AppointmentForm()

    return render(request, 'appointment/book_appointment.html', {
        'form': form,
        'current_page': 'appointments'
    })
