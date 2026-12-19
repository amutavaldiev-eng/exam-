from django.urls import path
from .views import *

urlpatterns = [
    path('register/',RegisterView.as_view(),name='register'),
    path('login/',LoginAPIview.as_view(),name='login'),
    path('logout/',LogoutApi.as_view(),name='logout'),
]