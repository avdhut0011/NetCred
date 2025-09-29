from django.db import models   
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class RequestLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)  # Optional user tracking
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    headers = models.JSONField(null=True, blank=True)  # Store request headers
    url = models.URLField()
    method = models.CharField(max_length=20)  # Increased max length
    response_status = models.IntegerField(null=True, blank=True)  # HTTP response code
    timestamp = models.DateTimeField(auto_now_add=True)
    is_malicious = models.BooleanField(default=False)

    def __str__(self):
        status_text = "Malicious" if self.is_malicious else "Safe"
        return f"[{self.timestamp}] {self.ip_address} ({self.method}) -> {self.url} | Status: {self.response_status} | {status_text}"

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

   
class Booking(models.Model):
    CATEGORY_CHOICES = [
        ('standard', 'Standard'),
        ('vip', 'VIP'),
        ('family', 'Family'),
        ('business', 'Business'),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    date_time = models.DateTimeField(default=timezone.now, blank=True, null=True)
    destination = models.CharField(max_length=255)
    persons = models.PositiveIntegerField()
    categories = models.CharField(max_length=255, default='General') 
    special_request = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.destination} ({self.date_time})"
