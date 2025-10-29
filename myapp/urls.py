from django.urls import path
from myapp import views

app_name = 'myapp'

urlpatterns = [
    path('', views.index, name="index"),
    path('delete/<int:id>/', views.delete_consume, name="delete"),
]
