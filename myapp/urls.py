from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='login'),
    path('signup', views.signup, name='signup'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('create_product', views.create_product, name='create_product'),
    path('update_product/<int:product_id>/', views.create_product, name='create_product'),
    path('delete_product/<int:product_id>/', views.delete_product, name='delete_product'),   
]

