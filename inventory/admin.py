from django.contrib import admin
from .models import Address, Company, Product, Category

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ["postal_address", "city"]
    list_filter = ["city"]

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "category", "company", "price", "is_active"]
    list_display_links = ["id", "name"]
    list_filter = ["company", "category", "is_active"]
    search_fields = ["name", "company__name"]
    list_editable = ["is_active"]
    sortable_by = ["price", "name"]
    fieldsets = (
        ("Identification", {"fields": ("name", "price", "is_active")}),
        ("Details", {"classes": ("collapse",), "fields": ("category", "company")}),
    )
    actions = ["make_inactive"]

    @admin.action(description="Mark selected products as inactive")
    def make_inactive(self, request, queryset):
        count = queryset.update(is_active=False)
        self.message_user(request, f"{count} product(s) marked inactive.")

class ProductInline(admin.StackedInline):
    model = Product
    extra = 0

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [ProductInline]

class CompanyInline(admin.TabularInline):
    model = Product
    extra = 0

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    inlines = [CompanyInline]
