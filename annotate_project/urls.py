from django.urls import path
from .views import *

app_name = 'annotate_project'

urlpatterns = [
     path('annotate/', annotate_view, name='annotate'),
 ]
 