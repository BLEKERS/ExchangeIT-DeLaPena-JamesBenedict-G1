from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models import Count, F
from django.db.models.functions import TruncDate
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from converter.models import ConversionHistory, Currency, FavoritePair

from .decorators import admin_required, user_required
from .forms import LoginForm, ProfileEditForm, RegisterForm

User = get_user_model()


def home_redirect(request):
    if request.user.is_authenticated:
        return redirect("accounts:post_login")
    return redirect("accounts:login")


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save()
            except IntegrityError:
                messages.error(request, "A user with this email already exists.")
            else:
                login(request, user)
                messages.success(request, "Registration successful. Welcome!")
                return redirect("accounts:post_login")
        messages.error(request, "Please correct the errors below.")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:post_login")
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Logged in successfully.")
                return redirect("accounts:post_login")
            messages.error(request, "Invalid email or password.")
        else:
            messages.error(request, "Please enter a valid email and password.")
    else:
        form = LoginForm()
    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("accounts:login")


@login_required
def post_login(request):
    user = request.user
    if user.role == "ADMIN" or user.is_superuser:
        return redirect("accounts:admin_dashboard")
    return redirect("accounts:user_dashboard")


@login_required
@user_required
def user_dashboard(request):
    total_conversions = ConversionHistory.objects.filter(user=request.user).count()
    total_favorites = FavoritePair.objects.filter(user=request.user).count()

    start_date = timezone.localdate() - timedelta(days=6)
    counts = {
        row["day"]: row["total"]
        for row in ConversionHistory.objects.filter(
            user=request.user, converted_at__date__gte=start_date
        )
        .annotate(day=TruncDate("converted_at"))
        .values("day")
        .annotate(total=Count("id"))
    }
    days = [start_date + timedelta(days=offset) for offset in range(7)]
    chart_data = [counts.get(day, 0) for day in days]
    chart_labels = [day.strftime("%a") for day in days]

    return render(
        request,
        "dashboards/user_dashboard.html",
        {
            "total_conversions": total_conversions,
            "total_favorites": total_favorites,
            "chart_data": chart_data,
            "chart_labels": chart_labels,
        },
    )


@login_required
@admin_required
def admin_dashboard(request):
    top_pairs = (
        ConversionHistory.objects.values(
            from_code=F("from_currency__currency_code"),
            to_code=F("to_currency__currency_code"),
        )
        .annotate(count=Count("id"))
        .order_by("-count")[:3]
    )
    return render(
        request,
        "dashboards/admin_dashboard.html",
        {
            "total_users": User.objects.count(),
            "total_conversions": ConversionHistory.objects.count(),
            "total_currencies": Currency.objects.filter(is_active=True).count(),
            "top_pairs": [
                {"from": pair["from_code"], "to": pair["to_code"], "count": pair["count"]}
                for pair in top_pairs
            ],
        },
    )


@login_required
@user_required
def profile_view(request):
    return render(request, "accounts/profile.html", {"profile_user": request.user})


@login_required
@user_required
def profile_edit(request):
    if request.method == "POST":
        form = ProfileEditForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("accounts:profile")
        messages.error(request, "Please correct the errors below.")
    else:
        form = ProfileEditForm(instance=request.user)
    return render(request, "accounts/profile_edit.html", {"form": form})
