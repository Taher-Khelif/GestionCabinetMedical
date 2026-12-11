from django.urls import path
from . import views

urlpatterns = [
    #path('route/', views.method, name='route_name'),
    path('home/<str:classe>/',views.home,name='appaccount_home'),
    path('doctors/', views.doctorList, name='appaccount_doctors'),
    path('doctorsLV/', views.DoctorListView.as_view(), name='doctorsLV'),
    path('doctors/<int:doctor_id>/', views.doctorDetails, name='doctor_details'),
    path('doctorLV/<int:doctor_id>/details/', views.DoctorDetailView.as_view(), name='doctor_detail'),
    path('doctors/create/', views.createDoctorView.as_view(), name='create_doctor'),
]