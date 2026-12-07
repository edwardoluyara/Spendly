from django.contrib import admin

from .models import Budget, Category, Expense


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "color", "deleted_at")
    list_filter = ("deleted_at",)
    search_fields = ("name", "user__email")


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ("spent_on", "amount", "category", "user", "deleted_at")
    list_filter = ("category", "deleted_at")
    search_fields = ("note", "user__email")
    date_hierarchy = "spent_on"


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ("month", "category", "amount", "user", "deleted_at")
    list_filter = ("month", "deleted_at")
