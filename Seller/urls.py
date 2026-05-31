from django.urls import path,include
from Seller import views

app_name="Seller"
urlpatterns = [
    path('sellerhome/',views.sellerhome,name='sellerhome'),

    path('sellerprofile/',views.sellerprofile,name='sellerprofile'),
    
    path('sellereditprofile/',views.sellereditprofile,name='sellereditprofile'),
    
    path('sellerchangepassword/',views.sellerchangepassword,name='sellerchangepassword'),
    
    path('product/',views.product,name='product'),

    path('delproduct/<int:id>',views.delproduct,name='delproduct'),
    
    path('ajaxsubcategory/',views.ajaxsubcategory,name='ajaxsubcategory'),

    path('addtoauction/<int:id>',views.addtoauction,name='addtoauction'),
    path('auctionlist/', views.auctionlist , name='auctionlist'),
    path('auctionupdation/<int:id>/<int:status>', views.auctionupdation , name='auctionupdation'),
    path('completedauction/', views.completedauction , name='completedauction'),

    path('auctiondetails/<int:id>', views.auctiondetails , name='auctiondetails'),

    path('sellercomplaint/<int:id>',views.sellercomplaint,name='sellercomplaint'),

    path('yourcomplaint/',views.yourcomplaint,name='yourcomplaint'),

    path('winbidder/<int:id>',views.winbidder,name='winbidder'),

    path('customlogout/',views.customlogout,name='customlogout'),

    path('clickhere/<int:id>',views.clickhere,name='clickhere'),


]