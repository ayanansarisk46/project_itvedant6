from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('orders/invoice/<int:order_id>/', views.invoice_download, name='invoice_download'),
]
