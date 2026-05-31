from django.shortcuts import render, redirect
from Guest.models import *
from Seller.models import *
from Bidder.models import *
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth import logout
# Create your views here.
def sellerhome(request):
    if request.method=='POST':
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        seller_id = request.session.get('sid')
        seller = tbl_seller.objects.get(id=seller_id)
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,seller=seller)       
        return render(request,"Seller/SellerHomepage.html",{"msg":"Your response has been noted"})   
    else:
        return render(request,"Seller/SellerHomepage.html")   

def sellerprofile(request):
    a=tbl_seller.objects.get(id=request.session['sid'])
    return render(request,'Seller/SellerProfile.html',{'r':a})

def sellereditprofile(request):
    b=tbl_seller.objects.get(id=request.session['sid'])
    if request.method=="POST":
        b.seller_name=request.POST.get("seller_name")
        b.seller_address=request.POST.get("seller_address")
        b.seller_email=request.POST.get("seller_email")
        b.seller_contact=request.POST.get("seller_contact")
        if 'seller_photo' in request.FILES:  # Handle file upload
            b.seller_photo = request.FILES['seller_photo']
        if 'seller_proof' in request.FILES:  # Handle file upload
            b.seller_proof = request.FILES['seller_proof']
        b.save()
        return render(request,"Seller/SellerProfile.html",{'r':b})
    else:
        return render(request,"Seller/SellerEditProfile.html",{'a':b})
    
def sellerchangepassword(request):
     error1="Your Password does'nt match"
     error2="Your old password  does'nt match"
     b=tbl_seller.objects.get(id=request.session['sid'])
     olda=b.seller_password
     oldb=request.POST.get("seller_old_pasword")
     new=request.POST.get("seller_new_password")
     re=request.POST.get("re_type_password")
     if request.method=="POST":
        if(olda==oldb):
            if(new==re):
                b.seller_password=request.POST.get("re_type_password")
                b.save()
                return redirect("Seller:sellerprofile")
            else:
                return render(request,"Seller/SellerChangePassword.html",{'error1':error1})
        else:
            return render(request,"Seller/SellerChangePassword.html",{'error2':error2})
     else:
         return render(request,"Seller/SellerChangePassword.html")
     
def sellercomplaint(request,id):
    comp=tbl_complaint.objects.filter(seller=request.session.get('sid'))
    b = tbl_bidder.objects.get(tbl_auctionbody__auction=id,tbl_auctionbody__auctionbody_status=1)

    if request.method=='POST':
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        seller_id = request.session.get('sid')
        seller = tbl_seller.objects.get(id=seller_id)
        bidder=b.bidder_name
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,seller=seller,complaint_against=bidder)       
        return render(request,'Seller/SellerComplaint.html',{'result':comp,'msg':"Your response has been noted"})
    else:
        return render(request,'Seller/SellerComplaint.html',{'result':comp})
     
def yourcomplaint(request):
    comp=tbl_complaint.objects.filter(seller=request.session.get('sid'))
    return render(request,'Seller/YourComplaint.html',{'result':comp})

def product(request):
    seller=tbl_seller.objects.get(id=request.session["sid"])
    cat=tbl_category.objects.all()
    product=tbl_product.objects.filter(seller_id=seller)
    if request.method=="POST":
        photo=request.FILES.get("file_photo")
        name=request.POST.get("txt_name")
        desc=request.POST.get("txt_description")
        others=request.POST.get("txt_others")
        subcategory=tbl_subcategory.objects.get(id=request.POST.get("sel_subcategory"))
        subcategory.subcategory_name=others
        subcategory.save()
        tbl_product.objects.create(product_name=name,product_description=desc,product_photo=photo,subcategory=subcategory,seller=seller)       
        return render(request,'Seller/Product.html',{'result':cat,'product':product,"msg":"Product added"})
    else:
        return render(request,'Seller/Product.html',{'result':cat,'product':product})
    
def delproduct(request,id):
    tbl_product.objects.get(id=id).delete()
    return redirect("Seller:product")

def ajaxsubcategory(request):
    subcategory=tbl_subcategory.objects.filter(category=request.GET.get("did"))
    return render(request,'Seller/AjaxSubcategory.html',{'subcategory':subcategory})

def addtoauction(request,id):
   product = tbl_product.objects.get(id=id) 
   seller=tbl_seller.objects.get(id=request.session["sid"])
   if request.method == "POST":
    auctioncount = tbl_auctionhead.objects.filter(product=product).count()
    if auctioncount > 0:
        return render(request,"Seller/AddToAuction.html",{"msg":"This Product Already Added To Auction Thank You..!!","id":id})
    else:
        tbl_auctionhead.objects.create(seller=seller,product=product,
                                        auctionhead_amount=request.POST.get('txt_amount'),
                                        auctionhead_todate=request.POST.get('txt_todate'),
                                        auction_starttime=request.POST.get('txt_starttime'))
        product.product_status = 2
        product.save()
        return render(request,"Seller/AddToAuction.html",{"msg":"Product Added To Auction List","id":id})
   return render(request,"Seller/AddToAuction.html",{"data":product})
    
def auctionlist(request):
    auction = tbl_auctionhead.objects.filter(product__seller=request.session["sid"],auctionhead_status__lte=4)
    return render(request,"Seller/AuctionList.html",{"auction":auction})

def auctionupdation(request, id, status):
    auction = tbl_auctionhead.objects.get(id=id)
    product = tbl_product.objects.get(id=auction.product_id)
    wishlist = tbl_wishlist.objects.filter(auctionhead=auction)
    
    for i in wishlist:
        email = i.bidder.bidder_email
        subject = 'Auction Live Notification'
        message = (
            f"Dear Bidder,\n\n"
            f"We are excited to inform you that the auction for the following product is now live:\n\n"
            f"Product Name: {product.product_name}\n"
            f"Product Description: {product.product_description}\n\n"
            f"Don't miss your chance to place your bid!\n\n"
            f"Best regards,\n"
            f"EzBidz"
        )
        
        # Send the email
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [email],
        )
    
    # Update the auction status
    auction.auctionhead_status = status
    auction.save()
    
    return redirect('Seller:auctionlist')

def completedauction(request):
    auction = tbl_auctionhead.objects.filter(product__seller=request.session["sid"],auctionhead_status__gt=2)
    for i in auction:
        aucbody = tbl_auctionbody.objects.get(auction=i.id, auctionbody_status=1)
        i.bidder = aucbody.bidder.bidder_name
    return render(request,"Seller/CompletedAuction.html",{"auction":auction})

def auctiondetails(request,id):
    auction = tbl_auctionhead.objects.get(id=id)
    details = tbl_auctionbody.objects.filter(auction_id=id)
    count=details.count()
    return render(request,"Seller/AuctionDetails.html",{'auction':auction,'details':details,'count':count})

def winbidder(request,id):
    winner = tbl_bidder.objects.get(tbl_auctionbody__auction=id,tbl_auctionbody__auctionbody_status=1)
    return render(request,"Seller/Winner.html",{'winner':winner})

def customlogout(request):
    logout(request)
    return redirect('Guest:index')

def clickhere(request,id):
    a=tbl_auctionhead.objects.get(id=id)
    a.auctionhead_status=3
    a.save()
    return redirect("Seller:auctionlist")
