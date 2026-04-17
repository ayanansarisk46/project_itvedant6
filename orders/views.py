from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required
from .models import Artwork, Order
import csv

def home_view(request):
    artworks = Artwork.objects.all()
    return render(request, 'home.html', {'artworks': artworks})

@staff_member_required
def invoice_download(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    items = order.items.select_related('artwork').all()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="invoice_order_{order.id}.csv"'

    writer = csv.writer(response)
    writer.writerow(['INVOICE / RECEIPT'])
    writer.writerow([])
    writer.writerow(['Order ID', order.id])
    writer.writerow(['Order Date', order.order_date.strftime('%Y-%m-%d %H:%M')])
    writer.writerow(['Buyer Email', order.buyer_email])
    writer.writerow(['Buyer Billing Info', order.buyer_billing_info or 'N/A'])
    writer.writerow([])
    writer.writerow(['Payment Method', order.payment_method or 'N/A'])
    writer.writerow(['Transaction ID', order.transaction_id or 'N/A'])
    writer.writerow(['Payment Status', order.payment_status])
    writer.writerow(['Delivery Status', order.delivery_status])
    writer.writerow([])
    writer.writerow(['--- Items Purchased ---'])
    writer.writerow(['Artwork Name', 'Price'])
    for item in items:
        writer.writerow([item.artwork.name, item.price])
    writer.writerow([])
    writer.writerow(['Total Amount Paid', order.amount_paid])

    return response
