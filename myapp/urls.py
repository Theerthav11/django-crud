from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('login/',views.login, name='login'),

    path('create/',views.create, name='create'),

    path('display/',views.display, name='display'),

    path('delete/<int:entry_id>/', views.delete, name='delete'),

    path('update/<int:entry_id>/', views.update, name='update'),

]
