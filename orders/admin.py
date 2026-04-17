import csv
from django.http import HttpResponse
from django.contrib import admin
from django.utils.html import format_html
from .models import Artwork, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.action(description='Export Selected Orders to CSV')
def export_as_csv(modeladmin, request, queryset):
    meta = modeladmin.model._meta
    field_names = [field.name for field in meta.fields]

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename={meta}.csv'
    writer = csv.writer(response)

    # Write headers
    writer.writerow(field_names)
    for obj in queryset:
        # Write rows
        writer.writerow([getattr(obj, field) for field in field_names])

    return response

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_artwork_names_display', 'buyer_email', 'amount_paid', 'payment_status', 'delivery_status', 'order_date')
    list_filter = ('order_date', 'payment_status', 'delivery_status')
    search_fields = ('buyer_email', 'id', 'transaction_id', 'items__artwork__name')
    list_editable = ('delivery_status',)
    inlines = [OrderItemInline]
    actions = [export_as_csv]
    readonly_fields = ('invoice_download_link',)

    def get_artwork_names_display(self, obj):
        return obj.get_artwork_names() or "—"
    get_artwork_names_display.short_description = 'Artwork Name(s)'

    def invoice_download_link(self, obj):
        if obj.pk:
            return format_html(
                '<a class="button" href="/orders/invoice/{}/" target="_blank">'
                '📄 Download Invoice / Receipt</a>',
                obj.pk
            )
        return "Save the order first to generate an invoice."
    invoice_download_link.short_description = 'Invoice / Receipt'

    fieldsets = (
        ('Buyer Information', {
            'fields': ('buyer', 'buyer_email', 'buyer_billing_info'),
        }),
        ('Payment Details', {
            'fields': ('amount_paid', 'payment_status', 'payment_method', 'transaction_id'),
        }),
        ('Delivery', {
            'fields': ('delivery_status',),
        }),
        ('Invoice', {
            'fields': ('invoice_download_link',),
        }),
    )

admin.site.register(Artwork)
