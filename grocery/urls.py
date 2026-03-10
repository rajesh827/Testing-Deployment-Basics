from django.urls import path
from . import views

app_name = 'grocery'

urlpatterns = [
    # Lab 15 note page used in unit tests and Selenium tests.
    path('', views.index, name='index'),
]
