from django.shortcuts import render, redirect

from Guest.models import *
from Admin.models import *
# Create your views here.

    
# def ajaxplace(request):
#     place=tbl_place.objects.filter(district=request.GET.get("did"))
#     return render(request,'Guest/AjaxPlace.html',{'place':place})

def login(request):
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("password")
        admincount=tbl_adminreg.objects.filter(admin_email=email,admin_password=password).count()
        biddercount=tbl_bidder.objects.filter(bidder_email=email,bidder_password=password).count()
        sellercount=tbl_seller.objects.filter(seller_email=email,seller_password=password).count()
        if admincount > 0:
            admin=tbl_adminreg.objects.get(admin_email=email,admin_password=password)
            request.session["aid"]=admin.id
            return redirect("Admin:adminhome")
        elif biddercount > 0:
            bidder=tbl_bidder.objects.get(bidder_email=email,bidder_password=password)
            request.session["bid"]=bidder.id
            return redirect("Bidder:bidderhome")
        elif sellercount > 0:
            seller=tbl_seller.objects.get(seller_email=email,seller_password=password)
            request.session["sid"]=seller.id
            return redirect("Seller:sellerhome")
        else:
            # Login failed
            return render(request, 'Guest/Login.html', {'msg': 'Invalid credentials or user not registered.'})
    else:
        return render(request,'Guest/Login.html')

def seller(request):
    # dis=tbl_district.objects.all()
    # c=tbl_company.objects.all()

    if request.method=="POST":
        email=request.POST.get("txt_email")  
        if tbl_seller.objects.filter(seller_email=email).exists():
            err = "Email-id already exists"
            return render(request, 'Guest/Seller.html', {'err': err})
        name=request.POST.get("txt_name")
        address=request.POST.get("txt_address")
        contact=request.POST.get("txt_contact")
        # place=tbl_place.objects.get(id=request.POST.get("sel_place"))
        photo=request.FILES.get("file_photo")
        proof=request.FILES.get("file_proof")
        password=request.POST.get("txt_password")
        tbl_seller.objects.create(seller_name=name,seller_address=address,seller_contact=contact,seller_photo=photo,seller_proof=proof,seller_email=email,seller_password=password)       
        return render(request,'Guest/Seller.html',{"msg":"Registration Successful! LOGIN to continue"})
    else:
        return render(request,'Guest/Seller.html')
    
def bidder(request):
    # dis=tbl_district.objects.all()
    # c=tbl_company.objects.all()
    if request.method=="POST":
        email=request.POST.get("txt_email")  
        if tbl_bidder.objects.filter(bidder_email=email).exists():
            err = "Email-id already exists"
            return render(request, 'Guest/Bidder.html', {'err': err})
        name=request.POST.get("txt_name")
        address=request.POST.get("txt_address")
        contact=request.POST.get("txt_contact")
        # place=tbl_place.objects.get(id=request.POST.get("sel_place"))
        photo=request.FILES.get("file_photo")
        proof=request.FILES.get("file_proof")        
        password=request.POST.get("txt_password")
        tbl_bidder.objects.create(bidder_name=name,bidder_address=address,bidder_contact=contact,bidder_photo=photo,bidder_proof=proof,bidder_email=email,bidder_password=password)       
        return render(request,'Guest/Bidder.html',{"msg":"Registration Successful! LOGIN to continue"})
    else:
        return render(request,'Guest/Bidder.html')


def index(request):
    return render(request,"Guest/index.html")

