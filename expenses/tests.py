from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Category, Expense


class ExpenseTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="demo", password="demo-pass-123")
        self.client.force_login(self.user)
        self.category = Category.objects.create(name="Materials")

    def test_login_required(self):
        self.client.logout()
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_create_expense(self):
        response = self.client.post(
            reverse("expense_create"),
            {
                "date": "2026-01-10",
                "category": self.category.pk,
                "description": "Cement",
                "amount": "199.90",
                "paid": "on",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Expense.objects.count(), 1)

    def test_dashboard_totals(self):
        Expense.objects.create(
            date=date(2026, 1, 10), category=self.category,
            description="Paid item", amount=Decimal("100.00"), paid=True,
        )
        Expense.objects.create(
            date=date(2026, 1, 11), category=self.category,
            description="Pending item", amount=Decimal("40.00"), paid=False,
        )
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "100.00")
        self.assertContains(response, "40.00")

    def test_csv_export(self):
        Expense.objects.create(
            date=date(2026, 1, 10), category=self.category,
            description="Cement", amount=Decimal("199.90"), paid=True,
        )
        response = self.client.get(reverse("expense_csv"))
        content = response.content.decode()
        self.assertIn("date,category,description,amount,paid", content)
        self.assertIn("Cement", content)
