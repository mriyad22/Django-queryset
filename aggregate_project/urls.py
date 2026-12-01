from django.urls import path
from .views import *

app_name = "aggregate"

urlpatterns = [
    path('total-order-price/', data_view, name='order'),
]
