from django.contrib import admin
from django.urls import path
from home.views import indexpage, addpage 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', indexpage, name='home'), 
    path('add/', addpage, name='add_student'),
]