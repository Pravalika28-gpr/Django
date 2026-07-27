from django.shortcuts import render
from .utils import generate_password
# Create your views here.
def home(request):
    if request.method == 'GET':
        return render(request,'home.html')
    if request.method == 'POST':
        #contains form data
        letters = int(request.POST.get('letters'))
        integers = int(request.POST.get('integers'))
        symbols = int(request.POST.get('symbols'))
        password = generate_password(letters,integers,symbols)
        return render(request,'home.html',{'password':password })