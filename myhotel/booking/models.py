from django.db import models


class User(models.Model):
    login = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)  # хеш пароля
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Room(models.Model):
    ROOM_TYPES = [
        ('single', 'Одноместный'),
        ('double', 'Двухместный'),
        ('luxe', 'Люкс'),
    ]
    type = models.CharField(max_length=50, choices=ROOM_TYPES)
    price_per_night = models.IntegerField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='rooms/', blank=True)

    def __str__(self):
        return f"{self.get_type_display()} - {self.price_per_night} руб."


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    guest_full_name = models.CharField(max_length=200)
    guest_birth_date = models.DateField()
    guest_phone = models.CharField(max_length=20)
    guest_email = models.CharField(max_length=100)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Бронь #{self.id} - {self.guest_full_name}"
