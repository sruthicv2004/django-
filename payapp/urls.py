from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('course/<str:name>/', views.course_detail, name='course_detail'),
    path('payment/<str:name>/', views.payment_page, name='payment'),
    path('success/', views.success, name='success')
]