from django.shortcuts import render,redirect
from .models import Product
# Create your views here.
def home(request):
    items=Product.objects.all()
    if request.method=='POST':
        title=request.POST.get('product_name')
        price=request.POST.get('product_price')
        Product.objects.create(name=title, price=price)
        return redirect('index')
    return render(request, 'index.html', {'items': items})