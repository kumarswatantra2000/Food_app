from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signIn',views.signIn,name='signIn'),
    path('signOut',views.signOut,name='signOut'),
    path('signUp',views.signUp,name='signUp'),
    path('Menu/', views.Menu, name='Menu'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('pay/', views.pay, name='pay'),

    #  this for use of logout in dropdown
    path('logout/', views.logout_view, name='logout'),
    # for cart
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('update/<int:product_id>/', views.update_cart, name='update_cart'),

    path('cart-icon/', views.cart_icon, name='cart_icon'),
    path('api/cart-count/', views.get_cart_count, name='cart_count_api'),


   
]

