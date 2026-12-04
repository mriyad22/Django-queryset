from django.shortcuts import render
from .models import *
from django.db.models import Count, Avg, Sum, Max, Min, F, Q
from django.db.models.functions import Round
from django.contrib.auth.decorators import login_required



""" 
F() Expression is used to compare or perform calculations involving the value of one database field with another.

"""


@login_required
def annotate_view(request):
    # products = Product.objects.all()
    products = Product.objects.filter(user = request.user).annotate(
        total_orders = Count('product_order', distinct=True), #--> Keep in mind that `total_orders` is not a database field in your model; it is a calculated attribute derived from the QuerySet.
        average_ratings = Avg('reviews__rating', distinct=True, default=0.0),
        total_quantity = Sum('product_order__quantity', distinct=True),
        max_ratings = Max('reviews__rating',  default=0.0),
        min_ratings = Min('reviews__rating',  default=0.0),
        total_reviews = Count(
            'reviews',
            distinct=True,
            filter=Q(reviews__is_approved=True)
        ),
        
        final_price = F('price') - F('discount'),
        total_revenue = Sum("product_order__price", distinct=True)
    )
    
    orders = Order.objects.aggregate(
        total_revenue = Sum('price'),
        total_order = Count('id')
    )

    context = {
        'products': products,
        'order' : orders
    }
    return render(request, 'annotate.html', context)