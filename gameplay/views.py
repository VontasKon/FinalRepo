from django.shortcuts import render

# Create your views here.
def dice_roller(request):
    return render(request, 'gameplay/dice_roller.html')