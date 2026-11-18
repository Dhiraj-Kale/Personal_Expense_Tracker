from django.urls import path
from . import views

app_name = "transactions"
urlpatterns = [
    path("", views.transaction_list, name="list"),
    path("add/", views.transaction_form, name="add"),
    path("<str:transaction_id>/edit/", views.transaction_form, name="edit"),
    path("<str:transaction_id>/delete/", views.delete_transaction, name="delete"),
]
