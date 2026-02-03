from django.shortcuts import render, redirect, get_object_or_404
from .models import Register, Product
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password

# Create your views here.
def dashboard(request):
    if not request.session.get('user_id'):
        return redirect('login')
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'dashboard.html', context)

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user= Register.objects.filter(email=email).first()

        if user:
            if check_password(password, user.password):
                request.session['user_id'] = user.id
                return redirect('dashboard')
            
            else:
                messages.error(request, "Wrong Password")
                return redirect('login')
            
        else:
            messages.error(request, "Invalid Email")
            return redirect('login')
        
    return render(request, 'login.html')


def signup(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:
            if Register.objects.filter(email=email).exists():
                messages.error(request, "Email Already Exist")
                return redirect('login')

            else:
                register = Register.objects.create(
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    phone_number=phone_number,
                    password=make_password(password)
                )
                register.save()
                return redirect('login')
        else:
            messages.error(request, "Password Not Matching")
            return redirect('signup')

    return render(request, 'signup.html')


def create_product(request, product_id=None):
    if product_id:
        product = get_object_or_404(Product, id=product_id)
    else:
        product = None

    if request.method == 'POST':
        product_name = request.POST['product_name']
        quantity = request.POST['quantity']
        price = request.POST['price']

        if product:
            product.product_name = product_name
            product.quantity = quantity
            product.price = price
            product.save()
        
        else:
            product = Product.objects.create(
                product_name=product_name,
                quantity=quantity,
                price=price
            )
        return redirect('dashboard')
    return render(request, 'create_product.html', {'product': product})


def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('dashboard')
