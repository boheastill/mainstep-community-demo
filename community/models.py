"""Domain model for a Mainstep-style platform: a pseudonymous community forum
and a bookable-advisor marketplace. Real name / company are never stored on the
public identity — only a member-chosen handle and a business-type byline."""
from django.db import models


class Member(models.Model):
    handle = models.CharField(max_length=40, unique=True)      # public identity
    business_type = models.CharField(max_length=60)            # byline, e.g. "Taqueria owner"
    location = models.CharField(max_length=60, blank=True)
    verified = models.BooleanField(default=False)              # state-registry verified
    reputation = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"@{self.handle}"


class Group(models.Model):
    name = models.CharField(max_length=60)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Thread(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="threads")
    author = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="threads")
    title = models.CharField(max_length=140)
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    upvotes = models.PositiveIntegerField(default=0)
    lightbulbs = models.PositiveIntegerField(default=0)        # "insightful" reaction
    comment_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-upvotes", "-created"]

    def __str__(self):
        return self.title


class Advisor(models.Model):
    member = models.OneToOneField(Member, on_delete=models.CASCADE, related_name="advisor")
    headline = models.CharField(max_length=120)
    bio = models.TextField()
    rate_per_call = models.PositiveIntegerField(help_text="USD per call")
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)
    specialties = models.CharField(max_length=200, help_text="comma-separated")
    available = models.BooleanField(default=True)

    @property
    def specialty_list(self):
        return [s.strip() for s in self.specialties.split(",") if s.strip()]

    def __str__(self):
        return f"{self.member} — {self.headline}"


class Booking(models.Model):
    STATUS = [("requested", "Requested"), ("confirmed", "Confirmed"), ("done", "Done")]
    advisor = models.ForeignKey(Advisor, on_delete=models.CASCADE, related_name="bookings")
    requester_handle = models.CharField(max_length=40)
    note = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="requested")
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.requester_handle} → {self.advisor.member} ({self.status})"
