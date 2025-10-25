from django.shortcuts import render, redirect
from .forms import OrderForm
from django.contrib.auth.decorators import login_required

@login_required
def create_order(request):
    form = OrderForm(request.POST or None)
    if form.is_valid():
        order = form.save(commit=False)
        product = order.product
        product.quantity -= order.product_quantity
        product.save()
        order.save()
        return redirect('order_success')
    return render(request, 'order/order_form.html', {'form': form})
