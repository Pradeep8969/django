from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Student


# READ - show all students
@login_required
def home(request):
    students = Student.objects.all()

    return render(request, "home.html", {
        "students": students
    })


# CREATE - add a new student
@login_required
def add_student(request):

    if request.method == "POST":

        # Get data from the form
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        address = request.POST.get("address")

        # Create and save the new student
        student = Student(
            name=name,
            age=age,
            email=email,
            address=address
        )

        student.save()

        # Go back to the list page
        return redirect("home")

    # Show the add form
    return render(request, "add.html")


# UPDATE - edit an existing student
@login_required
def update_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.email = request.POST.get("email")
        student.address = request.POST.get("address")

        student.save()

        return redirect("home")

    return render(request, "update.html", {
        "student": student
    })


# DELETE - delete an existing student
@login_required
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()

    return redirect("home")