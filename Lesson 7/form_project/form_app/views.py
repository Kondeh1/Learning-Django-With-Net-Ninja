from django.shortcuts import render, redirect
from .form import contactForm

# Create your views here.
def index(request):
    return render(request, 'forms_app/index.html')

def view(request):
    return render(request, 'forms_app/view.html')

def contact_view(request):
    if request.method == "POST":
        form = contactForm(request.POST)
        if form.is_valid():
            form.send_email()
            return redirect('contact-success')
    else:
        form = contactForm()
    context = {'form':form}
    return render(request, 'forms_app/contact.html', context)

def contact_success_view(request):
    return render(request, 'forms_app/contact_success.html')