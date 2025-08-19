from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product
from .forms import ContactForm
from django.db.models import Q

# Home
def home(request):
    return render(request, 'store/home.html')

# Search
def search_products(request):
    query = request.GET.get("q", "")
    results = Product.objects.filter(Q(name__icontains=query)) if query else []
    return render(request, "search_results.html", {"results": results, "query": query})

# Category pages
def pampers(request):
    products = Product.objects.all()
    return render(request, 'pampers.html', {'products': products})

def boys(request):
    return render(request, 'boys.html')

def girls(request):
    return render(request, 'girls.html')

def soap(request):
    return render(request, 'soap.html')

def stroller(request):
    return render(request, 'stroller.html')

def bottle(request):
    return render(request, 'bottle.html')

# About, offers
def about(request):
    return render(request, 'about.html')

def offers(request):
    return render(request, 'offers.html')

def payment(request):
    return render(request, 'payment.html')




def login_signup(request):
    if request.method == "POST":
        # Handle login/signup logic here
        messages.success(request, "Login/Signup successful!")
        return redirect("home")
    # views.py
def some_view(request):
    cart_count = request.session.get('cart_count', 0)  # Example from session
    return render(request, 'template.html', {'cart_count': cart_count})

    
def login_signup(request):
    return render(request, 'login_signup.html')


# views.py


def order_complete(request):
    return render(request, 'order_complete.html')



# Contact
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(request, f"Thank you {form.cleaned_data['first_name']}, your message has been sent!")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})

# Cart
def addtocart(request):
    return render(request, 'addtocart.html')

# Checkout
def checkout(request, product_id=None):
    product = None
    if product_id:
        product = get_object_or_404(Product, id=product_id)
    return render(request, 'checkout.html', {'product': product})
