from django.contrib import admin
from django.urls import path
from home.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path("add-student/", home, name="add_student")
]