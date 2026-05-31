from django.db import models
from Admin.models import *
from Guest.models import *
# Create your models here.
class tbl_product(models.Model):
    seller = models.ForeignKey(tbl_seller, on_delete=models.CASCADE)
    product_name=models.CharField(max_length=50) 
    product_description=models.CharField(max_length=50)
    subcategory=models.ForeignKey(tbl_subcategory,on_delete=models.CASCADE)
    product_photo=models.FileField(upload_to='Assets/product/photo/') 
    product_status = models.IntegerField(default=0)

class tbl_auctionhead(models.Model):
    seller = models.ForeignKey(tbl_seller, on_delete=models.CASCADE, null=True, blank=True)  # Allow NULL values
    product = models.ForeignKey(tbl_product, on_delete=models.CASCADE)
    auctionhead_amount = models.CharField(max_length=30)
    auctionhead_date = models.DateField(auto_now_add=True)
    auctionhead_todate = models.DateField()
    auction_starttime = models.CharField(max_length=30)
    auctionhead_status = models.IntegerField(default=0)
    auction_totalamount = models.CharField(max_length=30)

