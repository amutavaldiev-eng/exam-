from django.urls import path
from .views import *

urlpatterns = [
    path('category/',CategoryCreateListView.as_view(),name="category"),
    path('category/<int:pk>/',CategoryUpdateDeleteView.as_view(),name="category"),
    path('event/',EventCreateList.as_view(),name='Event'),
    path('event/<int:pk>',EventUpdataDelete.as_view(),name='Event_delete'),
    path('book/',BookCreateList.as_view(),name='book'),
    path('book/<int:pk>',BookUpdateDelete.as_view(),name='book_edit'),
]