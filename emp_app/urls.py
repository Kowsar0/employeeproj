from django.urls import path
from .views import add_employee,get_employee,get_employee_by_id,delete_employee_by_id

urlpatterns = [
    path("add_emp/", add_employee),
    path("get_emp/", get_employee),
    path("get_emp/<int:id>/", get_employee_by_id),
    path("delete_emp/<int:id>/", delete_employee_by_id),
]