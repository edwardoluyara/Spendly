from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Q

from core.models import SyncModel


class Category(SyncModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="categories"
    )
    name = models.CharField(max_length=60)
    color = models.CharField(max_length=7, default="#6B7280")  # hex, e.g. #FF8800
    icon = models.CharField(max_length=40, default="category")

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "name"],
                condition=Q(deleted_at__isnull=True),
                name="unique_active_category_name_per_user",
            )
        ]

    def __str__(self):
        return self.name


class Expense(SyncModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="expenses"
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="expenses"
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    note = models.CharField(max_length=255, blank=True)
    spent_on = models.DateField()

    class Meta:
        ordering = ["-spent_on", "-created_at"]
        indexes = [
            models.Index(fields=["user", "spent_on"]),
            models.Index(fields=["user", "updated_at"]),
        ]

    def __str__(self):
        return f"{self.amount} on {self.spent_on}"


class Budget(SyncModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="budgets"
    )
    # null category = overall monthly budget
    category = models.ForeignKey(
        Category,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="budgets",
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    month = models.DateField(help_text="Always the first day of the month.")

    class Meta:
        ordering = ["-month"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "category", "month"],
                condition=Q(deleted_at__isnull=True),
                name="unique_active_budget_per_category_month",
            ),
            # SQL treats NULLs as different, so the constraint above can't
            # protect "overall" budgets (category = NULL). This one does.
            models.UniqueConstraint(
                fields=["user", "month"],
                condition=Q(category__isnull=True, deleted_at__isnull=True),
                name="unique_active_overall_budget_per_month",
            ),
        ]

    def __str__(self):
        return f"Budget {self.amount} for {self.month:%Y-%m}"
