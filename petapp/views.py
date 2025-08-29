from django.shortcuts import render
from django.views.generic import ListView,DetailView
from .models import pet,user
from django.db.models import Q
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password

# Create your views here.
class PetListView(ListView):
    model = pet
    template_name="petlist.html"
    context_object_name="petobj"

class PetListViewCM(ListView):
    queryset = pet.pets.get_pet_age()
    template_name="petlist.html"
    context_object_name="petobj"

class DetailView(DetailView):
    model = pet
    template_name="petdetail.html"
    context_object_name="i"
def search(request):
    if request.method == "POST": #this is true then fetch the data input text box
        sq = request.POST.get("searchquery") 
        print(sq)
        result = pet.pets.filter(Q(breed__icontains=sq)|Q(name__icontains=sq)|Q(species__icontains=sq)|Q(gender__iexact=sq)|Q(price__icontains=sq)) #custommanager object is pets (it is inherited custommanager class)
        return render(request,"petlist.html",{'petobj':result})

def registraion(request):
    if request.method=="GET":
        return render(request,"registration.html")
    elif request.method=="POST":
        fn=request.POST.get("fn")
        ln=request.POST.get("ln")
        email=request.POST.get("email")
        phoneno=request.POST.get("phone")
        password=request.POST.get("pass")
        passw = make_password(password)
        userobj=user(firstname=fn,lastname=ln,email=email,phoneno=phoneno,password=password)
        userobj.save()

        return HttpResponse("User Registered Successfully")

