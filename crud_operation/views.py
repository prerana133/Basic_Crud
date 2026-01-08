from django.shortcuts import render,redirect
from.models import Student

# Create your views here.
def student_details(request):
    student = Student.objects.all()
    return render(request,'details.html',{'student':student})

def create_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        city = request.POST['city']
        Student.objects.create(name=name,age=age,city=city)
        return redirect('details')
    return render(request,'create.html')

def update_student(request,id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.city = request.POST['city']
        student.save()
        return redirect('details')
    return render(request,'update.html',{'student':student})

def delete_student(request,id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('details')
    return render(request,'delete.html',{'student':student})
