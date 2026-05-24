import json
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Employee


@csrf_exempt
def add_employee(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            Employee.objects.create(
                name=data['name'],
                email=data['email'],
                phone=data['phone'],
                address=data['address'],
                designation=data['designation'],
                salary=data['salary']
            )

            return HttpResponse("Employee added successfully")

        except Exception as e:
            return HttpResponse(f"Error: {str(e)}")

    return HttpResponse("Only POST methods are allowed")


def get_employee(request):
    data = list(Employee.objects.values())
    return JsonResponse(data, safe=False)


def get_employee_by_id(request, id):
    try:
        emp = Employee.objects.get(id=id)

        data = {
            "id": emp.id,
            "name": emp.name,
            "email": emp.email,
            "phone": emp.phone,
            "address": emp.address,
            "designation": emp.designation,
            "salary": emp.salary
        }

        return JsonResponse(data)

    except Employee.DoesNotExist:
        return JsonResponse({"message": "Employee not found"})

@csrf_exempt
def delete_employee_by_id(request, id):
    try:
        emp = Employee.objects.get(id=id)
        emp.delete()
        return HttpResponse("Employee deleted successfully")

    except Employee.DoesNotExist:
        return HttpResponse("Employee not found")