from django.urls import path
from . import views

urlpatterns = {
    path('', views.function1, name='abu'),
    path('first', views.functions, name='name1'),

}