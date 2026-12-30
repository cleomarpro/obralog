import csv

from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, ExpenseForm
from .models import Category, Expense


@login_required
def dashboard(request):
    expenses = Expense.objects.select_related("category")
    total_paid = expenses.filter(paid=True).aggregate(total=Sum("amount"))["total"] or 0
    total_pending = expenses.filter(paid=False).aggregate(total=Sum("amount"))["total"] or 0
    by_category = (
        Category.objects.annotate(total=Sum("expenses__amount"))
        .order_by("name")
    )
    return render(
        request,
        "expenses/dashboard.html",
        {
            "total_paid": total_paid,
            "total_pending": total_pending,
            "by_category": by_category,
            "recent_expenses": expenses[:5],
        },
    )


@login_required
def category_list(request):
    return render(request, "expenses/category_list.html", {"categories": Category.objects.all()})


@login_required
def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("category_list")
    return render(request, "expenses/category_form.html", {"form": form, "title": "New category"})


@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("category_list")
    return render(request, "expenses/category_form.html", {"form": form, "title": "Edit category"})


@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect("category_list")
    return render(request, "expenses/confirm_delete.html", {"object": category})


@login_required
def expense_list(request):
    expenses = Expense.objects.select_related("category")
    return render(request, "expenses/expense_list.html", {"expenses": expenses})


@login_required
def expense_create(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("expense_list")
    return render(request, "expenses/expense_form.html", {"form": form, "title": "New expense"})


@login_required
def expense_update(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("expense_list")
    return render(request, "expenses/expense_form.html", {"form": form, "title": "Edit expense"})


@login_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        return redirect("expense_list")
    return render(request, "expenses/confirm_delete.html", {"object": expense})


@login_required
def expense_csv(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="expenses.csv"'
    writer = csv.writer(response)
    writer.writerow(["date", "category", "description", "amount", "paid"])
    for expense in Expense.objects.select_related("category"):
        writer.writerow(
            [expense.date.isoformat(), expense.category.name, expense.description, expense.amount, expense.paid]
        )
    return response
