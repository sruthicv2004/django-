




from django.shortcuts import render, redirect, get_object_or_404
from .models import Payment
# from django.views.decorators.csrf import csrf_exempt
# from django.http import JsonResponse
from .models import Course





def course_list(request):
    courses = Course.objects.all()
    return render(request, 'home.html', {'courses': courses})

def course_detail(request, name):
    course = get_object_or_404(Course, name=name)
    return render(request, 'course_detail.html', {'course': course})


def payment_page(request, name):

    course = get_object_or_404(Course, name=name)

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        course_name = request.POST.get('course')
        amount = course.price

        Payment.objects.create(
            name=name,
            email=email,
            course=course_name,
            amount=amount
        )

        return redirect('success')

    return render(request, 'payment_page.html', {'course': course})

def success(request):
    return render(request, 'success.html')    