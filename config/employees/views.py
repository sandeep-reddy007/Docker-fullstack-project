from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .models import Employee
from .tasks import send_welcome_email
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
@require_POST
def register_user(request):
    try:
        data = json.loads(request.body)

        name = data.get("name")
        email = data.get("email")

        if not name or not email:
            return JsonResponse(
                {"error": "Name and email are required"},
                status=400
            )

        employee = Employee.objects.create(
            name=name,
            email=email
        )

        task = send_welcome_email.delay(email)

        return JsonResponse({
            "message": "User registered successfully",
            "employee_id": employee.id,
            "task_id": task.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)