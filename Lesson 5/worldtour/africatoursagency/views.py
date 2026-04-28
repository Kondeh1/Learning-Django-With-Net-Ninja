from django.shortcuts import render
from .models import tour
# from django.http import HttpResponse

# Create your views here.
def index(request):
    tours = tour.objects.all()
    context = {'tours': tours}
    return render(request, 'tours/index.html', context)

# HttpResponse('Africa Tour Agency.')