
from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.transaction_form, name="transaction_form"),
]
