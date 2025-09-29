from django.contrib import admin
from .models import RequestLog, Product,Booking

@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display = ('ip_address', 'url', 'method', 'is_malicious', 'timestamp')
    search_fields = ('ip_address', 'url', 'user_agent')
    list_filter = ('is_malicious', 'method', 'timestamp')
    list_per_page = 20

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'created_at')



@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'date_time', 'destination', 'persons', 'categories')
    search_fields = ('name', 'email', 'destination')
