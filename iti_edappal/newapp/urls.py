from django.urls import path
from . import views
urlpatterns = [
    path('',views.function,name='index'),
    path('new',views.new,name='new'),
    path('show',views.show,name='show'),
    path('new2',views.show2,name='new2'),
    path('std-edit/<int:id>/',views.std_edit, name='edit'),
    path('std-delete/<int:id>/',views.std_delete, name='delete'),
    path('clg-edit/<int:id>/',views.clg_edit, name='edit'),
    path('clg-delete/<int:id>/',views.clg_delete, name='delete'),



]