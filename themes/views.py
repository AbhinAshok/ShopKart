from django.shortcuts import render

# Create your views here.


def display_features(request):
    return render(request,'feature.html')


