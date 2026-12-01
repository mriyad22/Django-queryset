from django.shortcuts import render
from .models import *

from django.db.models import Sum, Count


def data_view(request):
    
    
    order_price = OrderModel.objects.aggregate(
        total_revenue = Sum('total_price'),
        total_order = Count('id')
    )

    context = {
        "order" : order_price
    }
    return render(request, 'aggregate.html', context)