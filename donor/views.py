from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Donation
from django.db.models import Sum

def donor_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect('donor_register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('donor_register')

        user = User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('donor_login')

    return render(request, 'donor/register.html')


def donor_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('donor_dashboard')
        messages.error(request, "Invalid username or password.")
    return render(request, 'donor/login.html')


@login_required
def donor_dashboard(request):
    donations = Donation.objects.filter(user=request.user)
    total_donations = donations.count()
    total_amount = donations.aggregate(Sum('amount'))['amount__sum'] or 0
    latest = donations.order_by('-date').first()

    # Calculate badge
    badge = None
    if total_amount >= 5000:
        badge = "🌟 Super Donor"
    elif total_amount >= 1000:
        badge = "💖 Helping Hand"
    elif total_amount >= 500:
        badge = "🎁 Kind Soul"
    elif total_amount > 0:
        badge = "✨ New Donor"

    # ✅ Calculate progress percentage in Python (avoids template math issues)
    goal_amount = 10000
    progress_percent = min(int((total_amount / goal_amount) * 100), 100)

    context = {
        'donations': donations,
        'total_donations': total_donations,
        'total_amount': total_amount,
        'latest': latest,
        'badge': badge,
        'progress_percent': progress_percent,  # ✅ Pass it to template
    }
    return render(request, 'donor/donor_dashboard.html', context)


@login_required
def make_donation(request):
    if request.method == 'POST':
        amount = request.POST.get('amount')
        category = request.POST.get('category')
        message = request.POST.get('message')
        Donation.objects.create(user=request.user, amount=amount, category=category, message=message)
        messages.success(request, "🎉 Thank you for your donation!")
        return redirect('donor_dashboard')
    return render(request, 'donor/make_donation.html')

@login_required
def leaderboard(request):
    top_donors = Donation.objects.values('user__username').annotate(total=Sum('amount')).order_by('-total')[:10]
    return render(request, 'donor/leaderboard.html', {'top_donors': top_donors})

@login_required
def donor_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('donor_login')


@login_required
def donation_success(request):
    return render(request, 'donor/donation_success.html')

@login_required
def donation_analytics(request):
    donations = Donation.objects.filter(user=request.user)
    total_donations = donations.count()
    total_amount = donations.aggregate(Sum('amount'))['amount__sum'] or 0
    recent_donation = donations.last()

    # Group by category for chart
    category_data = list(
        donations.values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )

    print("DEBUG category_data:", category_data)  # 👈 Check terminal to see data printed

    context = {
        'donations': donations,
        'total_donations': total_donations,
        'total_amount': total_amount,
        'recent_donation': recent_donation,
        'category_data': category_data,
    }
    return render(request, 'donor/donation_analytics.html', context)
    
def donation_history(request):
    donations = Donation.objects.filter(user=request.user).order_by('-date')
    total_amount = sum(d.amount for d in donations)
    return render(request, 'donor/donation_history.html', {
        'donations': donations,
        'total_amount': total_amount,
    })
    
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('donor_login')  # Redirect to login page after logout
