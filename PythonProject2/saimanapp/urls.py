from django .urls import path
from . import views
urlpatterns = [
    path('', views.function, name='fun'),
    path('first', views.function1, name='fun1'),
    path('second', views.function2, name='fun2'),

]