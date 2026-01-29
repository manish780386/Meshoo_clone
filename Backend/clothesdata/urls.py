
from django.urls import path

from . import views


urlpatterns = [

    path('home-and-kitchen', views.home_and_kitchen_view),
    path('kurti', views.kurti_view),
    path('saree-lehenga', views.saree_lehenga_view), 
    path('Women-Western', views.women_western_view),
    path('mens-item', views.mens_item_view),
    path('kids-and-toy', views.kids_and_toy_view),
    path("beauty-and-health", views.beauty_health )
]