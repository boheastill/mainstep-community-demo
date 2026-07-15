"""Populate the demo with a handful of realistic rows: python manage.py seed"""
from django.core.management.base import BaseCommand

from community.models import Advisor, Group, Member, Thread


class Command(BaseCommand):
    help = "Seed demo data (idempotent-ish: clears community tables first)."

    def handle(self, *args, **opts):
        for m in (Thread, Advisor, Member, Group):
            m.objects.all().delete()

        groups = {s: Group.objects.create(name=n, slug=s) for s, n in [
            ("front-of-house", "Front of House"),
            ("permits-licensing", "Permits & Licensing"),
            ("staffing", "Staffing & Retention"),
            ("vendors", "Vendor Negotiation"),
        ]}

        members = [
            Member.objects.create(handle="tacos_daily", business_type="Taqueria owner",
                                  location="Oakland, CA", verified=True, reputation=412),
            Member.objects.create(handle="bistro_len", business_type="Bistro operator",
                                  location="Berkeley, CA", verified=True, reputation=288),
            Member.objects.create(handle="freshbake", business_type="Bakery owner",
                                  location="San Jose, CA", verified=False, reputation=97),
            Member.objects.create(handle="pour_over", business_type="Café owner",
                                  location="SF, CA", verified=True, reputation=531),
        ]

        threads = [
            ("permits-licensing", 0, "How long did your health permit actually take in Alameda County?",
             "Ours took 6 weeks longer than the city quoted. Curious what others saw so I can set expectations for a second location.", 41, 23, 12),
            ("staffing", 1, "What actually moved the needle on line-cook retention?",
             "Tried pay bumps and it helped for a month. The thing that stuck was a predictable schedule posted 3 weeks out. What worked for you?", 63, 38, 27),
            ("vendors", 3, "Getting a better produce price without switching suppliers",
             "Consolidated to two delivery days and asked for a volume rate on the standing order. Saved ~9%. Happy to share the script I used.", 55, 31, 9),
            ("front-of-house", 0, "POS that doesn't fight you during a rush?",
             "On our third system in two years. Looking for something that survives a Friday night without a support ticket.", 28, 12, 15),
        ]
        for slug, mi, title, body, up, lb, cc in threads:
            Thread.objects.create(group=groups[slug], author=members[mi], title=title,
                                  body=body, upvotes=up, lightbulbs=lb, comment_count=cc)

        Advisor.objects.create(member=members[3], headline="20 yrs multi-unit café operations",
            bio="Opened and ran 4 café locations. I help newer operators with unit economics, "
                "opening checklists, and the first 90 days of a second location.",
            rate_per_call=50, rating=4.8, specialties="Unit economics, Multi-unit, Opening", available=True)
        Advisor.objects.create(member=members[0], headline="Permitting & health-code, Bay Area",
            bio="I've been through permitting in three counties. I help you avoid the delays that "
                "cost us weeks, and prep for inspection so you pass the first time.",
            rate_per_call=40, rating=4.6, specialties="Permits, Health code, Inspections", available=True)
        Advisor.objects.create(member=members[1], headline="FOH systems & staff retention",
            bio="Front-of-house operator focused on scheduling, tipping models, and retention. "
                "Practical playbooks, not theory.",
            rate_per_call=45, rating=4.9, specialties="Staffing, Scheduling, FOH", available=False)

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {Group.objects.count()} groups, {Member.objects.count()} members, "
            f"{Thread.objects.count()} threads, {Advisor.objects.count()} advisors."))
