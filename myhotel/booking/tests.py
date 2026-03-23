from django.test import TestCase, Client
from django.urls import reverse
from .models import User, Room, Booking
from django.contrib.auth.hashers import make_password


class BookingTest(TestCase):

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create(
            login='testuser',
            password=make_password('123'),
            name='Тест'
        )
        self.room = Room.objects.create(
            type='double',
            price_per_night=4000,
            description='Тестовый номер'
        )

    def test_login_success(self):
        response = self.client.post(reverse('login'), {
            'login': 'testuser', 'password': '123'
        })
        self.assertEqual(response.status_code, 302)

    def test_login_wrong_password(self):
        response = self.client.post(reverse('login'), {
            'login': 'testuser', 'password': 'wrong'
        })
        self.assertContains(response, 'Неверный логин или пароль')

    def test_filter_by_type(self):
        response = self.client.get(reverse('index'), {'type': 'double'})
        self.assertContains(response, 'Тестовый номер')

    def test_booking_success(self):
        self.client.post(reverse('login'), {'login': 'testuser', 'password': '123'})
        response = self.client.post(reverse('book', args=[self.room.id]), {
            'guest_full_name': 'Иван', 'guest_birth_date': '1990-01-01',
            'guest_phone': '123', 'guest_email': 'a@a.ru',
            'check_in_date': '2025-05-01', 'check_out_date': '2025-05-05'
        })
        self.assertContains(response, 'Бронирование подтверждено')

    def test_invalid_dates(self):
        self.client.post(reverse('login'), {'login': 'testuser', 'password': '123'})
        response = self.client.post(reverse('book', args=[self.room.id]), {
            'guest_full_name': 'Иван', 'guest_birth_date': '1990-01-01',
            'guest_phone': '123', 'guest_email': 'a@a.ru',
            'check_in_date': '2025-05-10', 'check_out_date': '2025-05-05'
        })
        self.assertContains(response, 'Дата выезда должна быть позже даты заезда')
