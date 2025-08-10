from django.contrib import admin
from .models import Electronics, Grocery, Fashion, Computers, Books, Games, Cars



class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'active']
    list_display_links = ['name', 'price']
    list_editable = ['active']
    search_fields = ['name', 'price']
    list_filter = ['price', 'active']





# Register your models here.
# classes = Electronics, Grocery, Cars, Computers, Fashion, Books, Games


admin.site.register(Electronics, ProductAdmin)
admin.site.register(Grocery, ProductAdmin)
admin.site.register(Computers, ProductAdmin)
admin.site.register(Fashion, ProductAdmin)
admin.site.register(Books, ProductAdmin)
admin.site.register(Games, ProductAdmin)
admin.site.register(Cars, ProductAdmin)


admin.site.site_header = 'A to Z shop'
admin.site.site_title = 'A to Z shop'
