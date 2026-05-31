from django.db import models
from Seller.models import *
from Guest.models import *
# Create your models here.

class tbl_auctionbody(models.Model):
    auctionbody_amount = models.CharField(max_length=30)
    auction = models.ForeignKey(tbl_auctionhead, on_delete=models.CASCADE)
    bidder = models.ForeignKey(tbl_bidder, on_delete=models.CASCADE)
    auctionbody_status = models.IntegerField(default=0)

class tbl_timmer(models.Model):
    timmer = models.TimeField()
    auction = models.ForeignKey(tbl_auctionhead, on_delete=models.CASCADE)
    timmer_status = models.IntegerField(default=0)

class tbl_wishlist(models.Model):
    bidder = models.ForeignKey(tbl_bidder, on_delete=models.CASCADE)
    auctionhead = models.ForeignKey(tbl_auctionhead, on_delete=models.CASCADE)
    wishlist_status = models.IntegerField(default=0, null=True, blank=True)
