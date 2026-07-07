from django.contrib import admin
from .models import Package, Booking

admin.site.site_header = '旅游网站后台管理'
admin.site.site_title = '旅游网站管理'
admin.site.index_title = '欢迎回来'

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'duration', 'original_price', 'discount_price', 'rating')
    search_fields = ('name', 'destination', 'description')
    list_filter = ('destination', 'duration')
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'destination', 'duration', 'description')
        }),
        ('价格信息', {
            'fields': ('original_price', 'discount_price')
        }),
        ('详细内容', {
            'fields': ('itinerary', 'image')
        }),
        ('评价信息', {
            'fields': ('rating', 'review_count')
        }),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'package', 'num_people', 'total_price', 'status', 'travel_date', 'created_at')
    list_filter = ('status', 'travel_date')
    search_fields = ('user__username', 'package__name', 'contact_name')
    readonly_fields = ('total_price', 'created_at')
