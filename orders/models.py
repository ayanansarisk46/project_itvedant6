from django.db import models
from accounts.models import CustomUser

class Artwork(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # Could add image and more, but keeping it focused on sales list based on given requirements.
    
    def __str__(self):
        return self.name

class Order(models.Model):
    PAYMENT_STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Success', 'Success'),
        ('Failed', 'Failed'),
    )
    
    DELIVERY_STATUS_CHOICES = (
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    )

    buyer = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True)
    buyer_email = models.EmailField(help_text="In case buyer is not registered or logged out during checkout")
    buyer_billing_info = models.TextField(blank=True, null=True)
    
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='Pending')
    payment_method = models.CharField(max_length=50, blank=True, null=True)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    
    delivery_status = models.CharField(max_length=20, choices=DELIVERY_STATUS_CHOICES, default='Processing')
    order_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Order #{self.id} - {self.buyer_email}"
        
    def get_artwork_names(self):
        return ", ".join(item.artwork.name for item in self.items.all())

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    artwork = models.ForeignKey(Artwork, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.artwork.name} for Order #{self.order.id}"
