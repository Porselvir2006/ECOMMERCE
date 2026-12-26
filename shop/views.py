from django.shortcuts import render
from django.http import HttpResponse
from .models import Product
from .models import ContactMessage


def index(request):
    return render(request,'index.html')
def home(request):

    return render(request,'home.html')
def about(request):
    num = {
        "numbers" : 0
    }
    return render(request,'about.html',num)
def product(request):
    product_list = Product.objects.all()
    return render(request,'products.html',{
        'products': product_list
    })
def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            subject=request.POST.get('subject', ''),
            message=request.POST.get('message', '')
        )

        return render(request, 'contact.html', {
            'success': 'Your message has been submitted successfully!'
        })

    return render(request, 'contact.html')






