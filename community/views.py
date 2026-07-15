from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .models import Advisor, Booking, Group, Thread


def threads(request):
    """Community feed, optionally filtered to one group (?group=<slug>)."""
    groups = Group.objects.all()
    qs = Thread.objects.select_related("group", "author")
    active = request.GET.get("group")
    if active:
        qs = qs.filter(group__slug=active)
    return render(request, "community/threads.html",
                  {"threads": qs, "groups": groups, "active": active})


def advisors(request):
    """Advisor marketplace: filter by specialty (?specialty=) and availability."""
    qs = Advisor.objects.select_related("member")
    specialty = request.GET.get("specialty", "").strip()
    if specialty:
        qs = qs.filter(specialties__icontains=specialty)
    if request.GET.get("available"):
        qs = qs.filter(available=True)
    qs = qs.order_by("-rating", "-member__reputation")
    specialties = sorted({s for a in Advisor.objects.all() for s in a.specialty_list})
    return render(request, "community/advisors.html",
                  {"advisors": qs, "specialties": specialties, "specialty": specialty})


def advisor_detail(request, pk):
    advisor = get_object_or_404(Advisor.objects.select_related("member"), pk=pk)
    if request.method == "POST":
        Booking.objects.create(
            advisor=advisor,
            requester_handle=request.POST.get("handle", "anonymous").strip() or "anonymous",
            note=request.POST.get("note", "").strip(),
        )
        messages.success(request, "Call requested — the advisor will confirm a slot.")
        return redirect("advisor_detail", pk=pk)
    return render(request, "community/advisor_detail.html", {"advisor": advisor})
