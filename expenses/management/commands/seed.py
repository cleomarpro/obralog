from datetime import date
from decimal import Decimal

from django.core.management.base import BaseCommand

from expenses.models import Category, Expense


class Command(BaseCommand):
    help = "Create fictitious sample categories and expenses."

    def handle(self, *args, **options):
        foundation, _ = Category.objects.get_or_create(name="Foundation")
        materials, _ = Category.objects.get_or_create(name="Materials")
        labor, _ = Category.objects.get_or_create(name="Labor")
        samples = [
            (date(2026, 1, 5), foundation, "Concrete for foundation", Decimal("1200.00"), True),
            (date(2026, 1, 12), materials, "Bricks", Decimal("850.50"), True),
            (date(2026, 1, 20), labor, "Masonry crew - week 1", Decimal("2000.00"), True),
            (date(2026, 2, 2), materials, "Cement bags", Decimal("430.00"), False),
            (date(2026, 2, 10), labor, "Masonry crew - week 2", Decimal("2000.00"), False),
            (date(2026, 2, 15), foundation, "Waterproofing", Decimal("620.75"), False),
        ]
        for expense_date, category, description, amount, paid in samples:
            Expense.objects.get_or_create(
                date=expense_date,
                category=category,
                description=description,
                defaults={"amount": amount, "paid": paid},
            )
        self.stdout.write(self.style.SUCCESS("Sample data created."))
