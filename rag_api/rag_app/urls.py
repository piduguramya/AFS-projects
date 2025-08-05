from django.urls import path
from . import views

urlpatterns = [
    path('rag/', views.RAGView.as_view(), name='rag_api'),
]