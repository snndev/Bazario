from django.urls import path
from . views import *
from django.conf.urls import handler404

urlpatterns = [
    path('', home, name='home'),
    path('detail<int:detail_id>/', detail, name='detail'),
    path("haftaliktavarlar/", haftaliktavarlar, name="haftaliktavarlar"),
    path("seller/", sotuvchi_bolish, name="sotuvchi_bolish"),
    path("saralangan/", saralangan, name="saralangan"),
    path("katalog/", katalog, name="katalog"),
    path("punkt/", punkt, name='punkt'),
    path('maxfiylik_kelishuvi/', maxfiylik_kelishuvi, name='maxfiylik_kelishuvi'),
    path('category/<str:category>/', narsalar_list, name='narsalar_list'),
    path('category/', narsalar_list, name='narsalar_all'),
    path('rasmiylashtirish/' , rasmiylashtirish, name='rasmiylashtirish'),  
    path('savol' , savol, name='savol'),
    path("savat/", savat, name="savat"),
    path("savat/add/<int:product_id>/", cart_add, name="cart_add"),
    path("savat/remove/<int:item_id>/", cart_remove, name="cart_remove"),
    path("cart/update/<int:pk>/", update_cart_item, name="cart_update"),
]

handler404 = 'backend.views.page_not_found'

