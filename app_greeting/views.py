from django.shortcuts import render
from .models import UserGreeting

def index(request):
    user_name = None
    error_message = None

    if request.method == "POST":
        
        name = request.POST.get("name", "").strip()

        if name:
         
            UserGreeting.objects.create(name=name)
            user_name = name
        else:
          
            error_message = "Пожалуйста, введите ваше имя!"

    return render(request, "app_greeting/index.html", {
        "user_name": user_name,
        "error": error_message
    })