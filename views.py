from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
import os
import pickle
import sklearn


model_path = os.path.join(settings.BASE_DIR, "model.pkl")
with open(model_path, "rb") as file:
    model = pickle.load(file)

# Create your views here.
def home(request):
    pred = None
    if request.method == "POST":
        precipitation = request.POST['precipitation']
        temp_max = request.POST['temp_max']
        temp_min = request.POST['temp_min']
        wind = request.POST['wind']

        pred = model.predict([[precipitation,  temp_max, temp_min, wind]])
    
    return render(request, "home.html", {"pred":pred})

def about(request):
    return HttpResponse("this a about page")

 