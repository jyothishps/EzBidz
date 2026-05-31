from django.urls import path,include
from Bidder import views

app_name="Bidder"
urlpatterns = [
    path('bidderhome/',views.bidderhome,name='bidderhome'),
    path('bidderprofile/',views.bidderprofile,name='bidderprofile'),
    path('biddereditprofile/',views.biddereditprofile,name='biddereditprofile'),
    path('bidderchangepassword/',views.bidderchangepassword,name='bidderchangepassword'),
    path('biddercomplaint/<int:id>',views.biddercomplaint,name='biddercomplaint'),

    # path('viewauctionlist/',views.viewauctionlist,name="viewauctionlist"),
    path('auction/<int:id>',views.auction,name="auction"),
    path('ajaxplacebid/',views.ajaxplacebid,name="ajaxplacebid"),
    path('ajaxgetbid/',views.ajaxgetbid,name="ajaxgetbid"),
    path('ajaxclosebid/',views.ajaxclosebid,name="ajaxclosebid"),
    path('ajaxgettimmer/',views.ajaxgettimmer,name="ajaxgettimmer"),

    path('myauction/',views.myauction,name="myauction"),
    path('auctionpayment/<int:id>',views.auctionpayment,name="auctionpayment"),
    path('loader/',views.loader,name="loader"),
    path('paymentsuc/',views.paymentsuc,name="paymentsuc"),
    path('productseller/<int:id>',views.productseller,name="productseller"),
    path('addtowishlist/<int:id>',views.addtowishlist,name="addtowishlist"),
    path('productdetails/<int:id>', views.productdetails , name='productdetails'),
    path('wishlist/',views.wishlist,name="wishlist"),
    path('delwishlist/<int:id>',views.delwishlist,name="delwishlist"),
    path('cashondelivery/<int:id>',views.cashondelivery,name="cashondelivery"),
    path('yourcomplaint/',views.yourcomplaint,name="yourcomplaint"),

]