from django.shortcuts import render
from home.models import Contact, Course
from django.contrib import messages

# Create your views here.

def index(request):
    courses = Course.objects.all()
    return render(request, "index.html", {"courses": courses})

def about(request):
    return render(request, "about.html")

def courses(request):
    courses = Course.objects.all()
    return render(request, "courses.html", {"courses": courses})

def contact(request):
    if(request.method == "POST"):
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")
        address = request.POST.get("address")

        contact = Contact(name=name, email=email, phone=phone, message=message, address=address)
        contact.save()
        messages.success(request, "Your message has been sent successfully!. We'll contact you soon.")
    return render(request, "contact.html")