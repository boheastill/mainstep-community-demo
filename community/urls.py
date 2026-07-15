from django.urls import path

from . import views

urlpatterns = [
    path("", views.threads, name="threads"),
    path("advisors/", views.advisors, name="advisors"),
    path("advisors/<int:pk>/", views.advisor_detail, name="advisor_detail"),
]
