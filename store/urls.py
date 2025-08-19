from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_products, name='search_products'),
    path('pampers/', views.pampers, name='pampers'),
    path('boys/', views.boys, name='boys'),
    path('girls/', views.girls, name='girls'),
    path('soap/', views.soap, name='soap'),
  path('login_signup/', views.login_signup, name='login_signup'),
    path('stroller/', views.stroller, name='stroller'),
    path('bottle/', views.bottle, name='bottle'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('addtocart/', views.addtocart, name='addtocart'),
    path('checkout/', views.checkout, name='checkout'),
    path('offers/', views.offers, name='offers'),  # Uncomment if you have an offers view
    path('payment/', views.payment, name='payment'),
# URL for order complete page
    path('order_complete/', views.order_complete, name='order_complete')


    # path('checkout/<int:product_id>/', views.checkout, name='checkout'),

    



]
