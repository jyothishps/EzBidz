from django.urls import path,include
from Admin import views

app_name="Admin"
urlpatterns = [
    path('adminhome/',views.adminhome,name='adminhome'),

    path('add/',views.add,name='add'),

    path('largest/',views.largest,name='largest'),
    
    path('calculator/',views.calculator,name='calculator'),
    
    # path('district/',views.district,name='district'),

    # path('deldistrict/<int:id>',views.deldistrict,name='deldistrict'),
    
    path('category/',views.category,name='category'),
    
    path('adminreg/',views.adminreg,name='adminreg'),
    
    path('deladmin/<int:id>',views.deladmin,name='deladmin'),
    
    path('delcategory/<int:id>',views.delcategory,name='delcategory'),
    
    # path('place/',views.place,name='place'),
    
    # path('delplace/<int:id>',views.delplace,name='delplace'),
    
    # path('editplace/<int:id>',views.editplace,name='editplace'),
    
    path('brand/',views.brand,name='brand'),
    
    path('delbrand/<int:id>',views.delbrand,name='delbrand'),
    
    path('editbrand/<int:id>',views.editbrand,name='editbrand'),
    
    path('subcategory/',views.subcategory,name='subcategory'),
    
    path('delsubcategory/<int:id>',views.delsubcategory,name='delsubcategory'),
    
    path('editsubcategory/<int:id>',views.editsubcategory,name='editsubcategory'),
    
    path('proapproval/',views.proapproval,name='proapproval'),

    path('acceptproduct/<int:id>',views.acceptproduct,name='acceptproduct'),

    path('rejectproduct/<int:id>',views.rejectproduct,name='rejectproduct'),

    path('viewproducts/',views.viewproducts,name='viewproducts'),

    path('delproduct/<int:id>',views.delproduct,name='delproduct'),

    path('delauction/<int:id>',views.delauction,name='delauction'),

    path('sellerslist/',views.sellerslist,name='sellerslist'),

    path('bidderslist/',views.bidderslist,name='bidderslist'),

    path('delbidder/<int:id>',views.delbidder,name='delbidder'),

    path('delseller/<int:id>',views.delseller,name='delseller'),

    path('viewcomplaint/',views.viewcomplaint,name='viewcomplaint'),

    path('reply/<int:id>',views.reply,name='reply'),
]