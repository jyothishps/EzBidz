from django.shortcuts import render, redirect
from Guest.models import *
from Seller.models import *
from Bidder.models import *
from django.http import JsonResponse
from django.db.models import Q
from datetime import datetime, timedelta , time, datetime
# Create your views here.
def bidderhome(request):
    live = tbl_auctionhead.objects.filter(auctionhead_status=1)
    closed = tbl_auctionhead.objects.filter(auctionhead_status=2)
    categories = tbl_category.objects.all()   

    # Get live auctions with conditional filtering
    up = tbl_auctionhead.objects.filter(auctionhead_status=0)
    category_id = request.GET.get('category')
    
    if category_id and category_id != 'All':  # Only filter if a specific category is selected
        up = up.filter(product__subcategory__category_id=category_id)

    if request.method == 'POST':
        title = request.POST.get("txt_title")
        content = request.POST.get("txt_content")
        bidder_id = request.session.get('bid')
        bidder = tbl_bidder.objects.get(id=bidder_id)
        tbl_complaint.objects.create(complaint_title=title, complaint_content=content, bidder=bidder)       
        return render(request, "Bidder/BidderHomepage.html", {
            "msg": "Your response has been noted",
            'up': up,
            'live': live,
            'closed': closed,
            "categories": categories
        })   
    else:
        return render(request, "Bidder/BidderHomepage.html", {
            'up': up,
            'live': live,
            'closed': closed,
            "categories": categories
        })

def bidderprofile(request):
    a=tbl_bidder.objects.get(id=request.session['bid'])
    return render(request,'Bidder/BidderProfile.html',{'r':a})

def biddereditprofile(request):
    b=tbl_bidder.objects.get(id=request.session['bid'])
    if request.method=="POST":
        b.bidder_name=request.POST.get("bidder_name")
        b.bidder_address=request.POST.get("bidder_address")
        b.bidder_email=request.POST.get("bidder_email")
        b.bidder_contact=request.POST.get("bidder_contact")
        if 'bidder_photo' in request.FILES:  # Handle file upload
            b.bidder_photo = request.FILES['bidder_photo']
        b.save()
        return render(request,"Bidder/BidderProfile.html",{'r':b})
    else:
        return render(request,"Bidder/BidderEditProfile.html",{'a':b})
    
def bidderchangepassword(request):
     error1="Your Password doesn't match"
     error2="Your old password  does'nt match"
     b=tbl_bidder.objects.get(id=request.session['bid'])
     olda=b.bidder_password
     oldb=request.POST.get("bidder_old_pasword")
     new=request.POST.get("bidder_new_password")
     re=request.POST.get("re_type_password")
     if request.method=="POST":
        if(olda==oldb):
            if(new==re):
                b.bidder_password=request.POST.get("re_type_password")
                b.save()
                return redirect("Bidder:bidderprofile")
            else:
                return render(request,"Bidder/BidderChangePassword.html",{'error1':error1})
        else:
            return render(request,"Bidder/BidderChangePassword.html",{'error2':error2})
     else:
         return render(request,"Bidder/BidderChangePassword.html")
     

def biddercomplaint(request,id):
    comp=tbl_complaint.objects.filter(bidder=request.session.get('bid'))
    auction_body = tbl_auctionbody.objects.get(auction=id, auctionbody_status=1)
    seller = auction_body.auction.seller

    if request.method=='POST':
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        bidder_id = request.session.get('bid')
        bidder = tbl_bidder.objects.get(id=bidder_id)
        seller=auction_body.auction.product.seller.seller_name
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,bidder=bidder,complaint_against=seller) 
        return render(request,'Bidder/BidderComplaint.html',{'result':comp,'msg':"Your response has been noted"})
    else:
        return render(request,'Bidder/BidderComplaint.html',{'result':comp})
    
def yourcomplaint(request):
    comp=tbl_complaint.objects.filter(bidder=request.session.get('bid'))
    return render(request,'Bidder/YourComplaint.html',{'result':comp})
    
# def viewauctionlist(request):
#     auction = tbl_auctionhead.objects.all()
#     return render(request,"Bidder/ViewAuctionList.html",{"auction":auction})

def auction(request, id):
    auction = tbl_auctionhead.objects.get(id=id)
    return render(request,"Bidder/Auction.html",{"auction":auction,"id":id})

def ajaxplacebid(request):
    # print(request.GET.get("amount"))
    if int(request.GET.get("amount")) > int(request.GET.get("amt")):
        getamount = tbl_auctionbody.objects.filter(auction=request.GET.get("auctionid")).last()
        if getamount:
            if int(getamount.auctionbody_amount) < int(request.GET.get("amount")):
                tbl_auctionbody.objects.create(auction=tbl_auctionhead.objects.get(id=request.GET.get("auctionid")),bidder=tbl_bidder.objects.get(id=request.session["bid"]),auctionbody_amount=request.GET.get("amount"))
                timer = tbl_timmer.objects.filter(auction=request.GET.get("auctionid")).count()
                if timer > 0:
                    t = tbl_timmer.objects.get(auction=request.GET.get("auctionid"))
                    t.timmer = time(0, 0, 30)  # Adds 30 seconds
                    t.save()
                else:
                    tbl_timmer.objects.create(auction=tbl_auctionhead.objects.get(id=request.GET.get("auctionid")),timmer=time(0, 0, 30))
                return JsonResponse({"msg":"Bid Placed Successfully","color":"rgb(94, 177, 97)"})
            else:
                return JsonResponse({"msg":"Please Enter Valid Amount","color":"red"})
        else:
            tbl_auctionbody.objects.create(auction=tbl_auctionhead.objects.get(id=request.GET.get("auctionid")),bidder=tbl_bidder.objects.get(id=request.session["bid"]),auctionbody_amount=request.GET.get("amount"))
            timer = tbl_timmer.objects.filter(auction=request.GET.get("auctionid")).count()
            if timer > 0:
                t = tbl_timmer.objects.get(auction=request.GET.get("auctionid"))
                t.timmer = time(0, 0, 30)  # Adds 30 seconds
                t.save()
            else:
                tbl_timmer.objects.create(auction=tbl_auctionhead.objects.get(id=request.GET.get("auctionid")),timmer=time(0, 0, 30))
            return JsonResponse({"msg":"Bid Placed Successfully","color":"rgb(94, 177, 97)"})
    else:
        return JsonResponse({"msg":"Please Enter Valid Amount","color":"red"})

def ajaxgetbid(request):
    auctionid = request.GET.get("auctionid")
    auctiondata = tbl_auctionbody.objects.filter(auction=auctionid).last()
    if auctiondata:
        return JsonResponse({"user":auctiondata.bidder.bidder_name,"amount":auctiondata.auctionbody_amount})
    else:
        return JsonResponse({"user":"","amount":0})

def ajaxclosebid(request):
    auctionid = request.GET.get("auctionid")
    auctiondata = tbl_auctionbody.objects.filter(auction=auctionid).last()
    # print(auctiondata.id)
    auctionbody = tbl_auctionbody.objects.get(id=auctiondata.id)
    auctionbody.auctionbody_status = 1
    auctionbody.save()
    auctionhead = tbl_auctionhead.objects.get(id=auctiondata.auction.id)
    auctionhead.auctionhead_status = 2 
    auctionhead.auction_totalamount = auctionbody.auctionbody_amount
    auctionhead.save()
    # time = tbl_timmer.objects.get(auction=auctionid)
    # time.timmer_status = 1
    # time.save()
    return JsonResponse({"msg":"Auction Completed...","user":auctiondata.bidder.bidder_name,"amount":auctiondata.auctionbody_amount})

def ajaxgettimmer(request):
    auction_id = request.GET.get("auctionid")
    userdata = tbl_auctionbody.objects.filter(auction=auction_id).last()

    if userdata is not None:
        userid = userdata.bidder.id
        if userid == request.session["bid"]:
            timmer_count = tbl_timmer.objects.filter(auction=auction_id, timmer_status=0).count()
            if timmer_count > 0:
                t = tbl_timmer.objects.get(auction=auction_id)
                if t.timmer > time(0, 0, 0):
                    current_time = datetime.combine(datetime.today(), t.timmer)
                    new_time = (current_time - timedelta(seconds=1)).time()
                    t.timmer = new_time
                    t.save()
                    return JsonResponse({"time": t.timmer, "time_up": False})
                else:   
                    # Timer expired
                    return JsonResponse({"time": time(0, 0, 0), "time_up": True})
            else:
                return JsonResponse({"time": time(0, 0, 0), "time_up": True})
        else:
            timmer_count = tbl_timmer.objects.filter(auction=auction_id).count()
            if timmer_count > 0:
                ti = tbl_timmer.objects.filter(auction=auction_id).last()
                if ti.timmer > time(0, 0, 0):
                    return JsonResponse({"time": ti.timmer, "time_up": False})
                else:
                    return JsonResponse({"time": time(0, 0, 0), "time_up": True})
            else:
                return JsonResponse({"time": time(0, 0, 0), "time_up": True})
    else:
        return JsonResponse({"time": time(0, 0, 30), "time_up": False})

def myauction(request):
    auction = tbl_auctionbody.objects.filter(bidder=request.session["bid"],auctionbody_status=1)
    return render(request,"Bidder/MyAuction.html",{'auction':auction})

def auctionpayment(request, id):
    auction = tbl_auctionbody.objects.get(id=id)
    amount = auction.auctionbody_amount
    auc = tbl_auctionhead.objects.get(id=auction.auction.id)
    if request.method == "POST":
        product = tbl_product.objects.get(id=auc.product.id)
        product.product_status=3
        product.save()
        auc.auctionhead_status = 3
        auc.save()
        return redirect("Bidder:loader")
    else:
        return render(request,"Bidder/Payment.html",{"total":amount})

def loader(request):
    return render(request, 'Bidder/Loader.html')

def paymentsuc(request):
    return render(request, 'Bidder/Payment_suc.html')

# def winseller(request, id):
#     win = tbl_auctionbody.objects.get(auction=id, auctionbody_status=1)
#     seller = win.auction.seller  
#     return render(request, "Bidder/WinSeller.html", {'seller': seller,'win':win})

def productseller(request,id):
    seller=tbl_seller.objects.get(id=id)
    return render(request, "Bidder/ProductSeller.html", {'seller': seller})

def addtowishlist(request,id):
    auctionhead = tbl_auctionhead.objects.get(id=id)  # Fetching the object
    bidder=tbl_bidder.objects.get(id=request.session["bid"])
    wish=1
    tbl_wishlist.objects.create(auctionhead=auctionhead,bidder=bidder,wishlist_status=wish)
    return redirect("Bidder:bidderhome")

def productdetails(request,id):
    auction = tbl_auctionhead.objects.get(id=id)
    details = tbl_auctionbody.objects.filter(auction_id=id)
    count=details.count()
    return render(request,"Bidder/ProductDetails.html",{'auction':auction,'details':details,'count':count})

def wishlist(request):
    wish=tbl_wishlist.objects.filter(bidder_id=request.session.get('bid'),wishlist_status=1)

    return render(request,"Bidder/WishList.html",{'wish':wish})

def delwishlist(request,id):
    tbl_wishlist.objects.get(id=id).delete()
    return redirect("Bidder:wishlist")

def cashondelivery(request,id):
    pay=tbl_auctionbody.objects.get(id=id)
    pay.auction.auctionhead_status=4
    pay.auction.save()
    return redirect("Bidder:myauction")