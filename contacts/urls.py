from django.urls import path
from .views import contact_list, contact_create, contact_update, contact_delete, contact_detail

urlpatterns = [
    path('', contact_list, name='contact_list'),
    path('view/<int:pk>/', contact_detail, name='contact_detail'),
    path('create/', contact_create, name='contact_create'),
    path('update/<int:pk>/', contact_update, name='contact_update'),
    path('delete/<int:pk>/', contact_delete, name='contact_delete'),
]
