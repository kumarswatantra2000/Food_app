from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .models import Food, banner, slider, about_section, food_sec, client_sec, background, Product
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout as django_logout
from django.contrib import messages, auth

# Create your views here.

def home(request):
    foods = Food.objects.all()
    banners = banner.objects.all()
    df1 = slider.objects.all()
    df2 = about_section.objects.all()
    df3 = food_sec.objects.all()
    df4 = client_sec.objects.all()
    df5 = background.objects.all()
    
    # Get cart count for navbar
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values()) if isinstance(cart, dict) else 0
    
    data = {
        'foods': foods,
        'banners': banners,
        'df1': df1,
        'df2': df2,
        'df3': df3,
        'df4': df4,
        'df5': df5,
        'cart_count': cart_count
    }
    return render(request, "index.html", data)

# 🛒 CART PAGE
def cart(request):
    cart = request.session.get('cart', {})
    
    total = 0
    total_items = 0

    if isinstance(cart, dict):
        for item in cart.values():
            if isinstance(item, dict):
                total += item.get('price', 0) * item.get('quantity', 0)
                total_items += item.get('quantity', 0)

    return render(request, 'cart.html', {
        'cart': cart,
        'total': total,
        'cart_count': total_items
    })

# 💳 PAYMENT PAGE
def pay(request):
    cart = request.session.get('cart', {})
    total = 0
    total_items = 0

    if isinstance(cart, dict):
        for item in cart.values():
            if isinstance(item, dict):
                total += item.get('price', 0) * item.get('quantity', 0)
                total_items += item.get('quantity', 0)

    return render(request, 'pay.html', {
        'total': total,
        'cart_count': total_items
    })

# 🏠 CHECKOUT PAGE
def checkout(request):
    cart = request.session.get('cart', {})
    total = 0
    total_items = 0

    if isinstance(cart, dict):
        for item in cart.values():
            if isinstance(item, dict):
                total += item.get('price', 0) * item.get('quantity', 0)
                total_items += item.get('quantity', 0)

    return render(request, 'checkout.html', {
        'total': total,
        'cart_count': total_items
    })

# 🧠 CART ICON (for navbar)
def cart_icon(request):
    cart = request.session.get('cart', {})
    count = sum(item['quantity'] for item in cart.values()) if isinstance(cart, dict) else 0

    return render(request, 'cart_icon.html', {
        'cart_count': count
    })

# ⚡ AJAX CART COUNT
def get_cart_count(request):
    cart = request.session.get('cart', {})
    count = sum(item['quantity'] for item in cart.values()) if isinstance(cart, dict) else 0

    return JsonResponse({'count': count})

# ➕ ADD TO CART
def add_to_cart(request, product_id):
    product = get_object_or_404(food_sec, id=product_id)

    cart = request.session.get('cart', {})
    product_id_str = str(product_id)

    if product_id_str in cart:
        cart[product_id_str]['quantity'] += 1
    else:
        cart[product_id_str] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1,
            'img': product.img.url if product.img else ''
        }

    request.session['cart'] = cart
    request.session.modified = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'message': 'Added to cart', 'count': sum(item['quantity'] for item in cart.values())})
    
    return redirect('cart')

# ➖ REMOVE ITEM
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)

    if product_id_str in cart:
        del cart[product_id_str]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')

# 🔄 UPDATE QUANTITY (+ / -)
def update_cart(request, product_id):
    action = request.GET.get('action')  # increase / decrease
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)

    if product_id_str in cart:
        if action == 'increase':
            cart[product_id_str]['quantity'] += 1
        elif action == 'decrease':
            cart[product_id_str]['quantity'] -= 1

            if cart[product_id_str]['quantity'] <= 0:
                del cart[product_id_str]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')

def signIn(request):
    if request.method == 'POST':
        user_name = request.POST['username']
        pw = request.POST['password']
        user = authenticate(username=user_name, password=pw)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.info(request, "Invalid Candidate/Wrong Password")
            return redirect("signIn")

    return render(request, "signIn.html")

def signUp(request):
    if request.method == 'POST':
        fn = request.POST['first_name']
        ln = request.POST['last_name']
        un = request.POST['username']
        email = request.POST['email']
        pas = request.POST['password']
        conpas = request.POST['con-password']
        # no = request.POST.get('number') # number is not in User model by default

        if pas == conpas:
            if User.objects.filter(username=un).exists():
                messages.info(request, "User already exists try with another name")
                return render(request, "signUp.html")
            
            elif User.objects.filter(email=email).exists():
                messages.info(request, "Email already used try another")
                return render(request, "signUp.html")
            else:
                user = User.objects.create_user(username=un, password=pas, email=email, first_name=fn, last_name=ln) 
                user.save()
                return redirect("signIn")
        else:
            messages.info(request, "Password didn't match")
            return render(request, "signUp.html")

    return render(request, "signUp.html")

def signOut(request):
    django_logout(request)
    return redirect('home')

def logout_view(request):
    django_logout(request)
    return redirect('home')

def Menu(request):
    query = request.GET.get('q')
    if query:
        df3 = food_sec.objects.filter(name__icontains=query)
    else:
        df3 = food_sec.objects.all()
    
    # Get cart count for navbar
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values()) if isinstance(cart, dict) else 0

    return render(request, 'menu.html', {'df3': df3, 'cart_count': cart_count, 'query': query})

def about(request):
    df2 = about_section.objects.all()
    return render(request, 'about.html', {'df2': df2})

def book(request):
    return render(request, 'book.html')
