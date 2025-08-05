from django.urls import path
from . import views

urlpatterns=[
    path("useradd/",views.AddUserView.as_view()),
    path("viewusers/",views.ViewUsers.as_view())
]