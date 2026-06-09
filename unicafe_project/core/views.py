import json
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Sum
from .models import MenuItem, Order, OrderItem

# --- HOME / MENU PAGE ---
def menu_view(request):
    if not MenuItem.objects.exists():
        default_items = [
            MenuItem(name="Kacchi Biryani", description="Traditional basmati rice with tender mutton. A classic campus favorite.", price=250.00),
            MenuItem(name="Bhuna Khichuri", description="Spicy lentil rice with beef bhuna. Perfect for rainy days.", price=180.00),
            MenuItem(name="Fuchka Platter", description="Crispy shells with spicy tamarind water. Great for sharing.", price=80.00),
            MenuItem(name="Tehari", description="Aromatic rice cooked with small mustard beef pieces.", price=160.00)
        ]
        MenuItem.objects.bulk_create(default_items)

    items = MenuItem.objects.filter(is_available=True)
    return render(request, 'core/menu.html', {'items': items})

# --- ORDER TRACKING ---
@login_required
def my_orders_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'core/my_orders.html', {'orders': orders})

# --- AUTHENTICATION ---
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('menu')
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('menu')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('menu')

# --- CHECKOUT API (ADD TO CART) ---
def checkout_api(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'unauthorized', 'redirect': '/login/'}, status=401)

        try:
            data = json.loads(request.body)
            cart = data.get('cart', [])
            pickup_time = data.get('pickup_time')
            
            if not cart:
                return JsonResponse({'error': 'Cart is empty'}, status=400)
            if not pickup_time:
                return JsonResponse({'error': 'Pickup time is required'}, status=400)

            order = Order.objects.create(user=request.user, status='Pending', total_price=0, pickup_time=pickup_time)
            total_price = 0

            for item in cart:
                menu_item = MenuItem.objects.get(id=item['id'])
                quantity = item.get('quantity', 1) 
                OrderItem.objects.create(order=order, menu_item=menu_item, quantity=quantity)
                total_price += menu_item.price * quantity

            order.total_price = total_price
            order.save()

            return JsonResponse({'success': True, 'order_id': order.id})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request'}, status=405)

# --- ADMIN / STAFF DASHBOARD ---
@login_required
def dashboard_view(request):
    if not request.user.is_staff:
        return redirect('menu')
        
    orders = Order.objects.all().order_by('-created_at')
    total_revenue = Order.objects.filter(status='Completed').aggregate(Sum('total_price'))['total_price__sum'] or 0.00
    
    context = {
        'orders': orders,
        'total_revenue': total_revenue,
        'pending_count': orders.filter(status='Pending').count()
    }
    return render(request, 'core/dashboard.html', context)