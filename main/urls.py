from django.urls import path
from main import views


app_name = 'main'

urlpatterns = [
    path('', views.main, name='main'),
    path('<str:menu_name>/<str:title>/', views.main, name='item_detail'),
]
