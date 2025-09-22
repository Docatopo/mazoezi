from django.urls import path
from Home import views

app_name = 'Home'

urlpatterns = [
    path('', views.IndexPageView.as_view(), name='index'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('service/', views.ServicesView.as_view(), name='service'),
    path('gallary/', views.GallaryView.as_view(), name='gallary'),
    path('southb/', views.SouthbView.as_view(), name='southb'),
    path('southc/', views.SouthcView.as_view(), name='southc'),
    path('langata/', views.LangataView.as_view(), name='langata'),
    path('schedule/', views.ScheduleView.as_view(), name='schedule'),

]
