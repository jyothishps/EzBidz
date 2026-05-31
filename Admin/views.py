from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Seller.models import *
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
def adminhome(request):
    sellers=tbl_seller.objects.all().count()
    bidders=tbl_bidder.objects.all().count()
    products=tbl_product.objects.all().count()
    return render(request,'Admin/AdminHomepage.html',{'sellers':sellers,'bidders':bidders,'products':products})

def add(request):
    if request.method=="POST":
        a=int(request.POST.get("num1"))
        b=int(request.POST.get("num2"))
        c=a+b
        return render(request,'Admin/Add.html',{'result':c})
    else :
        return render(request,'Admin/Add.html')
    
def largest(request):
    if request.method=="POST":
        a=int(request.POST.get("num1"))
        b=int(request.POST.get("num2"))
        if a > b :
            return render(request,'Admin/Largest.html',{'result':a})
        else :
            return render(request,'Admin/Largest.html',{'result':b})
    else :
        return render(request,'Admin/Largest.html')
    
def calculator(request):
    if request.method=="POST":
        a=int(request.POST.get("num1"))
        b=int(request.POST.get("num2"))
        btn=request.POST.get("btn")
        if btn=='+':
            c=a+b
            return render(request,'Admin/Calculator.html',{'result':c})
        elif btn=='-':
            c=a-b
            return render(request,'Admin/Calculator.html',{'result':c})
        elif btn=='*':
            c=a*b
            return render(request,'Admin/Calculator.html',{'result':c})
        elif btn=='/':
            c=a/b
            return render(request,'Admin/Calculator.html',{'result':c})
    else:
        return render(request,'Admin/Calculator.html')
    

# def district(request):
#     dist=tbl_district.objects.all()
#     if  request.method=="POST":
#         district=request.POST.get("txt_dis")
#         tbl_district.objects.create(district_name=district)
#         return render(request,'Admin/District.html',{'dis':dist})
#     else:
#         return render(request,'Admin/District.html',{'dis':dist})
    
# def deldistrict(request,id):
#     tbl_district.objects.get(id=id).delete()
#     return redirect("Admin:district")


    
def category(request):
    cat=tbl_category.objects.all()
    if request.method=="POST":
        category=request.POST.get("cat")
        tbl_category.objects.create(category_name=category)
        return render(request,'Admin/Category.html',{'result':cat})
    else:
        return render(request,'Admin/Category.html',{'result':cat})
    
def subcategory(request):
    cat=tbl_category.objects.all()
    subcat=tbl_subcategory.objects.all()
    if request.method=="POST":
        cat=tbl_category.objects.get(id=request.POST.get("Category"))
        tbl_subcategory.objects.create(subcategory_name=request.POST.get("subcat"),category=cat) 
        return redirect("Admin:subcategory")
    else:
        return render(request,"Admin/SubCategory.html",{'result':cat,'sub':subcat})
    
def delsubcategory(request,id):
    tbl_subcategory.objects.get(id=id).delete()
    return redirect("Admin:subcategory")
    
def adminreg(request):
    reg=tbl_adminreg.objects.all()
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        password=request.POST.get("pass")
        tbl_adminreg.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return render(request,'Admin/AdminReg.html')
    else:
        return render(request,'Admin/AdminReg.html',{'result':reg})
    
def deladmin(request,id):
    tbl_adminreg.objects.get(id=id).delete()
    return redirect("Admin:adminreg")

def delcategory(request,id):
    tbl_category.objects.get(id=id).delete()
    return redirect("Admin:category")

def editsubcategory(request,id):
    sub=tbl_subcategory.objects.get(id=id)
    sub1=tbl_category.objects.all()
    if request.method=="POST":
        sub.subcategory_name=request.POST.get("subcat")
        sub.save()
        return redirect("Admin:subcategory")
    else:
        return render(request,"Admin/SubCategory.html",{'r':sub,'result':sub1})

# def place(request):
#     dis=tbl_district.objects.all()
#     return render(request,'Admin/place.html',{'result':dis})

def brand(request):
    bnd=tbl_brand.objects.all()
    if request.method=="POST":
        name=request.POST.get("bnd")
        tbl_brand.objects.create(brand_name=name)
        return render(request,'Admin/Brand.html',{'result':bnd})
    else:
        return render(request,'Admin/Brand.html',{'result':bnd})
    
def delbrand(request,id):
    tbl_brand.objects.get(id=id).delete()
    return redirect("Admin:brand")

def editbrand(request,id):
    brand=tbl_brand.objects.get(id=id)
    brand1=tbl_brand.objects.all()
    if request.method=="POST":
        brand.brand_name=request.POST.get("bnd")
        brand.save()
        return redirect("Admin:brand")
    else:
        return render(request,"Admin/Brand.html",{'r':brand,'result':brand1})
    
# def place(request):
#     dis=tbl_district.objects.all()
#     place=tbl_place.objects.all()
#     if request.method=="POST":
#         dist=tbl_district.objects.get(id=request.POST.get("sel_district"))
#         tbl_place.objects.create(place_name=request.POST.get("sel_place"),district=dist) 
#         return render(request,"Admin/Place.html",{'result':dis,'pl':place})
#     else:
#         return render(request,"Admin/Place.html",{'result':dis,'pl':place})
    
# def delplace(request,id):
#     tbl_place.objects.get(id=id).delete()
#     return redirect("Admin:place")

# def editplace(request,id):
#     place=tbl_place.objects.get(id=id)
#     place1=tbl_place.objects.all()
#     if request.method=="POST":
#         place.place_name=request.POST.get("place")
#         place.save()
#         return redirect("Admin:place")
#     else:
#         return render(request,"Admin/Place.html",{'editplace':place})
    
def proapproval(request):
    pending=tbl_product.objects.filter(product_status=0)
    accepted=tbl_product.objects.filter(product_status=1)
    rejected=tbl_product.objects.filter(product_status=2)
    return render(request,"Admin/ProductApproval.html",{'pending':pending,'accepted':accepted,'rejected':rejected})

def delproduct(request,id):
    tbl_product.objects.get(id=id).delete()
    return redirect("Admin:proapproval")

def delseller(request,id):
    tbl_seller.objects.get(id=id).delete()
    return redirect("Admin:sellerslist")

def delbidder(request,id):
    tbl_bidder.objects.get(id=id).delete()
    return redirect("Admin:bidderslist")

def acceptproduct(request,id):
    acc=tbl_product.objects.get(id=id)
    acc.product_status=1
    acc.save()
    return redirect("Admin:proapproval")

def rejectproduct(request,id):
    rej=tbl_product.objects.get(id=id)
    rej.product_status=2
    rej.save()
    return redirect("Admin:proapproval")

def viewproducts(request):
    products = tbl_auctionhead.objects.select_related('product').all()
    return render(request, "Admin/ProductList.html", {'products': products})

def delauction(request,id):
    tbl_auctionhead.objects.get(id=id).delete()
    return redirect("Admin:viewproducts")

def sellerslist(request):
    sellers=tbl_seller.objects.all()
    return render(request,"Admin/SellersList.html",{'sellers':sellers})

def bidderslist(request):
    bidders=tbl_bidder.objects.all()
    return render(request,"Admin/BiddersList.html",{'bidders':bidders})

def delbidder(request,id):
    tbl_bidder.objects.get(id=id).delete()
    return redirect("Admin:bidderslist")

def viewcomplaint(request):
    sellcomp = tbl_complaint.objects.filter(bidder_id__isnull=True,seller_id__isnull=False)    
    bidcomp = tbl_complaint.objects.filter(bidder_id__isnull=False,seller_id__isnull=True)      
    return render(request, 'Admin/ViewComplaint.html', {'result1': sellcomp,'result2': bidcomp})


# def reply(request,id):
#     r=tbl_complaint.objects.get(id=id)
#     r.complaint_status=1
#     r.save()
#     if request.method=="POST":
#         reply=request.POST.get("txt_reply")
#         tbl_complaint.objects.create(complaint_reply=reply) 
#         return redirect("Admin:viewcomplaint")
#     else:
#         return render(request,"Admin/Reply.html",{'r':r})

def reply(request,id):
    b=tbl_complaint.objects.get(id=id)
    if request.method=="POST":
        b.complaint_reply=request.POST.get("txt_reply")
        b.save()
        if b.bidder is None and b.seller is not None:
            email = b.seller.seller_email
        elif b.seller is None and b.bidder is not None:
            email = b.bidder.bidder_email
        subject = "Response for Complaint - EzBidz"
        message = f"""
        Dear User,

        Thank you for reaching out to us regarding your concern. We sincerely appreciate your feedback and understand the importance of addressing any issues you may be facing.

        We have reviewed your complaint and would like to provide the following response:

        {request.POST.get('txt_reply')}

        If you have any further questions or concerns, please feel free to reply to this email or contact our support team at [support email]. We value your experience on our platform and are committed to providing the best service possible.

        Best Regards,  
        EzBidz
        """

        send_mail(subject, message, settings.EMAIL_HOST_USER, [email])
        return redirect("Admin:viewcomplaint")
    else:
        return render(request,'Admin/Reply.html')

