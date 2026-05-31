from django.db import models
from Admin.models import *


class tbl_seller(models.Model):
    seller_name=models.CharField(max_length=50) 
    seller_address=models.CharField(max_length=100)
    seller_contact=models.CharField(max_length=50)
    seller_photo=models.FileField(upload_to='Assets/user/photo/') 
    seller_proof = models.FileField(upload_to='Assets/user/proof/', null=True, blank=True)
    seller_email=models.CharField(max_length=50) 
    seller_password=models.CharField(max_length=50) 

class tbl_bidder(models.Model):
    bidder_name=models.CharField(max_length=50) 
    bidder_address=models.CharField(max_length=100)
    bidder_contact=models.CharField(max_length=50)
    bidder_photo=models.FileField(upload_to='Assets/user/photo/') 
    bidder_proof = models.FileField(upload_to='Assets/user/proof/', null=True, blank=True)
    bidder_email=models.CharField(max_length=50) 
    bidder_password=models.CharField(max_length=50) 

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=50) 
    complaint_content=models.CharField(max_length=50) 
    complaint_date=models.DateField(auto_now_add=True)  
    complaint_status=models.IntegerField(default=0)
    complaint_reply=models.CharField(max_length=50) 
    complaint_against=models.CharField(max_length=50,null=True, blank=True) 
    seller=models.ForeignKey(tbl_seller,on_delete=models.CASCADE,null=True)
    bidder=models.ForeignKey(tbl_bidder,on_delete=models.CASCADE,null=True)

