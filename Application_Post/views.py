from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee, Position, PositionQualifications
from django.contrib import messages
from django.db.models import Q

def post_list(request):
    positions = Position.objects.all()
    return render(request, 'posts.html', {'positions': positions})

def post_dashboard(request, position_id):
    position = get_object_or_404(Position, id=position_id)
    return render(request, 'post_dashboard.html', {'position': position})

#add 

def add_employee(request, position_id):
    position = get_object_or_404(Position, id=position_id)
    qualifications = PositionQualifications.objects.filter(position=position)

    if request.method == "POST":
        qualification_list = request.POST.getlist('qualifications')

        email=request.POST.get("email")

        # ✅ EMAIL VALIDATION
        if Employee.objects.filter(email=email).exists():
            messages.error(request, "This email is already registered.")
            return render(request, "add_employee.html", {
                "position": position,
                "qualifications": qualifications,
                "form_data": request.POST
            })

        employee = Employee.objects.create(
            registration_no=request.POST.get("registration_no"),
            position=position,
            posted_date = request.POST.get("posted_date"),
            full_name=request.POST.get("full_name"),
            gender=request.POST.get("gender"),
            applicants = request.POST.get("applicants"),
            address=request.POST.get("address"),
            dob=request.POST.get("dob"),
            nic=request.POST.get("nic"),
            
            phone=request.POST.get("phone"),
            experience=request.POST.get("experience"),
            
            other=request.POST.get("other"),
        )

        employee.qualifications.set(qualification_list)

        messages.success(request, "Employee added successfully")
        return redirect('manage_employee', position_id=position.id)

    return render(request, 'add_employee.html', {
        'position': position,
        'qualifications': qualifications
    })

#manage

def manage_employee(request, position_id):
    position = get_object_or_404(Position, id=position_id)
    employees = Employee.objects.filter(position=position)

    return render(request, 'manage_employee.html', {
        'position': position,
        'employees': employees
    })


#delete 

def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    position_id = employee.position.id
    employee.delete()
    messages.success(request, "Employee deleted successfully")
    return redirect('manage_employee', position_id=position_id)
