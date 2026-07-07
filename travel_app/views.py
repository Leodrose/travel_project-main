from django.shortcuts import render
from django.shortcuts import redirect, get_object_or_404
from django.db import models
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Package
from .models import Booking
from .forms import RegisterForm, BookingForm


def index(request):
    """首页视图：展示所有旅游套餐，支持搜索"""
    query = request.GET.get('q', '')
    packages = Package.objects.all()

    if query:
        packages = packages.filter(
            models.Q(name__icontains=query) |
            models.Q(destination__icontains=query) |
            models.Q(description__icontains=query)
        )

    cheapest = packages.order_by('discount_price').first()

    return render(request, 'index.html', {
        'packages': packages,
        'cheapest': cheapest,
        'query': query,
    })


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'index')
            return redirect(next_url)
        else:
            messages.error(request, '用户名或密码错误')
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('index')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '注册成功，欢迎！')
            return redirect('index')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


@login_required
def book_package(request, package_id):
    package = get_object_or_404(Package, id=package_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.package = package
            price = package.discount_price or package.original_price
            booking.total_price = price * booking.num_people
            booking.save()
            messages.success(request, f'预订成功！{package.name}，共 {booking.num_people} 人，总价 ¥{booking.total_price}')
            return redirect('my_bookings')
    else:
        form = BookingForm(initial={
            'contact_name': request.user.get_full_name() or request.user.username,
        })
    return render(request, 'book_package.html', {
        'form': form,
        'package': package,
    })


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})
@login_required
def cancel_booking(request, booking_id):
    if request.method != 'POST':
        return redirect('my_bookings')
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.status == 'pending':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, f'已取消预订：{booking.package.name}')
    else:
        messages.error(request, '只能取消待确认的预订')
    return redirect('my_bookings')
