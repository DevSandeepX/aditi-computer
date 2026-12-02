from django.shortcuts import render

from admission.models import Admission
from home.models import Course
from django.contrib import messages


# Create your views here.

def index(request):
    courses = Course.objects.all()
    if(request.method == 'POST'):
        full_name = request.POST.get('full_name')
        father_name = request.POST.get('father_name')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        course = request.POST.get('course')
        qualification = request.POST.get('qualification')
        admission = Admission(full_name=full_name, father_name=father_name, dob=dob, gender=gender, phone=phone, email=email, address=address, course=course, qualification=qualification)  
        admission.save()
        messages.success(request, "Your request has been sent successfully!. We'll contact you soon.")
    return render(request, 'admission/index.html', {'courses': courses})
