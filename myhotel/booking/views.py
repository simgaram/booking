from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User, Room, Booking


def index(request):
    """Главная страница со списком номеров и фильтрацией"""
    rooms = Room.objects.all()

    # Фильтрация
    room_type = request.GET.get('type')
    if room_type:
        rooms = rooms.filter(type=room_type)

    price_min = request.GET.get('price_min')
    price_max = request.GET.get('price_max')
    if price_min:
        rooms = rooms.filter(price_per_night__gte=price_min)
    if price_max:
        rooms = rooms.filter(price_per_night__lte=price_max)

    return render(request, 'index.html', {'rooms': rooms})


def login_view(request):
    """Страница входа"""
    if request.method == 'POST':
        login = request.POST.get('login')
        password = request.POST.get('password')

        try:
            user = User.objects.get(login=login)
            if user.password == password:
                request.session['user_id'] = user.id
                request.session['user_name'] = user.name
                return redirect('index')
            else:
                messages.error(request, 'Неверный логин или пароль')
        except User.DoesNotExist:
            messages.error(request, 'Неверный логин или пароль')

    return render(request, 'login.html')


def logout_view(request):
    """Выход"""
    request.session.flush()
    return redirect('index')


def book_view(request, room_id):
    """Страница бронирования"""
    if 'user_id' not in request.session:
        return redirect('login')

    room = Room.objects.get(id=room_id)

    if request.method == 'POST':
        # Создаем бронирование
        booking = Booking(
            user_id=request.session['user_id'],
            room=room,
            guest_full_name=request.POST.get('guest_full_name'),
            guest_birth_date=request.POST.get('guest_birth_date'),
            guest_phone=request.POST.get('guest_phone'),
            guest_email=request.POST.get('guest_email'),
            check_in_date=request.POST.get('check_in_date'),
            check_out_date=request.POST.get('check_out_date')
        )

        # Простая валидация дат
        if booking.check_out_date <= booking.check_in_date:
            return render(request, 'book.html', {
                'room': room,
                'error': 'Дата выезда должна быть позже даты заезда'
            })

        booking.save()
        return render(request, 'success.html', {'booking': booking})

    return render(request, 'book.html', {'room': room})


def report_view(request):
    """Отчет: история бронирований пользователя"""
    if 'user_id' not in request.session:
        return redirect('login')

    bookings = Booking.objects.filter(user_id=request.session['user_id']).select_related('room')
    total_count = bookings.count()

    return render(request, 'report.html', {
        'bookings': bookings,
        'total_count': total_count,
        'user_name': request.session.get('user_name')
    })