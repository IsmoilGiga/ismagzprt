from django.shortcuts import render
from .models import Contact


def sayt(request):
    return render(request, "index.html")


def index(request):

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect("index")

    return render(request, "index.html")

