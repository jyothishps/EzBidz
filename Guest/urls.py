from django.urls import path,include
from Guest import views

app_name="Guest"
urlpatterns = [
# path('ajaxplace/',views.ajaxplace,name='ajaxplace'),
path('login/',views.login,name='login'),
path('seller/',views.seller,name='seller'),
path('bidder/',views.bidder,name='bidder'),
path('',views.index,name='index'),

]