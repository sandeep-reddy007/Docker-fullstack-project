from django.shortcuts import render


# Create your views here.

from django.http import JsonResponse
from .tasks import send_welcome_email


def register_user(request):

    email = "sandeep@example.com"

    task = send_welcome_email.delay(email)

    return JsonResponse({
        "message": "User registered successfully",
        "task_id": task.id
    })
