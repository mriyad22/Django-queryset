from django.urls import path
from .views import *

app_name = 'annotate_project'

urlpatterns = [
     path('ecommerce/', ecommerce, name='ecommerce'),
 ]
 