from django.shortcuts import render

def cornflour_view(request):  # Check if this name matches exactly
    return render(request, 'cornflour.html')

def carrot_view(request):
    return render(request, 'carrot.html')

def home_view(request):
    return render(request, 'home.html')