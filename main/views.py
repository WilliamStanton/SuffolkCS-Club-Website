from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.generic import ListView

from Event.models import Event


# Create your views here.
def home(request):
    context = {
        "events": Event.objects.filter(date__gte=timezone.now()).order_by("date")[:3],
        "past_events": Event.objects.filter(date__lt=timezone.now()).order_by("date")[:3],
    }

    return render(request, "index.html", context)


def discord_redirect(request):
    return redirect("https://discord.gg/QQ4Feu4rmG")


# class Board(ListView):
#     model = User
#     template_name = "board.html"
