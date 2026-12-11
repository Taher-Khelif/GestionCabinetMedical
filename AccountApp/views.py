from django.shortcuts import get_object_or_404, render
from django.http import Http404, HttpResponse
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.forms import DoctorForm
from .models import Doctor
# Create your views here.
def home(request, classe):
    return HttpResponse(f"<h1>Welcome to {classe}</h1>")


def doctorList(request):
    doctors = Doctor.objects.all()
    return render(request, 'AccountApp/doctor_list.html', {'doctors': doctors})

class DoctorListView(ListView):
    model = Doctor
    template_name = 'AccountApp/doctor_list.html'
    context_object_name = 'doctors'

def doctorDetails(request, doctor_id):
    #try:
    #    doctor = Doctor.objects.get(pk=doctor_id)
    #except doctor.DoesNotExist:
    #    raise Http404("Doctor does not exist")
    doctor= get_object_or_404(Doctor, pk=doctor_id)
    context = {
        'doctor': doctor,
        'rdvs' : doctor.appointments.select_related('patient')
    }
    return render(request, 'AccountApp/doctor_details.html', context)
class DoctorDetailView(DetailView):
    model = Doctor
    template_name = 'AccountApp/doctor_details.html'
    context_object_name = 'doctor'
class createDoctorView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'AccountApp/doctor_form.html'
    success_url = '/doctors/'  # Redirect to the doctor list after successful creation  