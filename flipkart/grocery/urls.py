# grocery/urls.py (Inside your grocery app folder)
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'), # This is the main grocery home
    path('cornflour/', views.cornflour_view, name='cornflour'),
    path('carrot/', views.carrot_view, name='carrot'),
]