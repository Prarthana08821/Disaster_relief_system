from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ('Food', 'Food'),
    ('Clothing', 'Clothing'),
    ('Medical', 'Medical'),
    ('Education', 'Education'),
    ('Shelter', 'Shelter'),
]

class Donation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - ₹{self.amount}"

    def badge_level(self):
        """Return badge name based on total donations."""
        total = sum(d.amount for d in Donation.objects.filter(user=self.user))
        if total >= 5000:
            return "🌟 Super Donor"
        elif total >= 1000:
            return "💖 Helping Hand"
        elif total >= 500:
            return "🎁 Kind Soul"
        else:
            return "✨ New Donor"

