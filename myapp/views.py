from datetime import datetime
from symbol import return_stmt

from django.contrib.auth import authenticate
from django.contrib.auth.models import User, Group
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render
from myapp.models import *



# Create your views here.
def home(request):
    pinfo = Packages.objects.all()
    place = Places.objects.all()
    return render(request, 'index.html', {'pinfo': pinfo, 'place': place})
def login(request):
    if 'submit' in request.POST:
        username = request.POST['uname']
        password = request.POST['pass']
        try:
            user = authenticate(username=username, password=password)

            request.session['lid']=user.id
            if user is not None:
                if user.groups.filter(name='admin'):
                    return HttpResponse("<script>alert('You are logged in as admin');window.location = 'myapp/admin_page'</script>")
                if user.groups.filter(name='user'):
                    a = Customer.objects.get(login_id=request.session['lid'])
                    request.session['cid']=a.id
                    return HttpResponse("<script>alert('You are logged in as user');window.location = 'myapp/user_page'</script>")
                if user.groups.filter(name='provider'):
                    o=tour_provider.objects.get(login_id=request.session['lid'])
                    request.session['pid']=o.id
                    return HttpResponse("<script>alert('You are logged in as Provider');window.location = 'myapp/provider_page'</script>")
        except:
            return HttpResponse("<script>alert('Invalid username or password');window.location='/myapp/home/login' </script>")

    return render(request, 'Login_page.html')

def admin_page(request):
    return render(request, 'admin_page.html')
def user_register(request):
    if 'sub' in request.POST:
        first_name = request.POST['fname']
        last_name = request.POST['lname']
        username = request.POST['username']
        pwd = request.POST['pass']
        dob = request.POST['dob']
        email = request.POST['email']
        phone = request.POST['phone']
        place = request.POST['place']
        district = request.POST['district']
        country = request.POST['country']
        pincode = request.POST['pincode']
        passport = request.POST['passport']
        gender = request.POST['gender']
        dob = request.POST['dob']
        house_name = request.POST['hname']
        if User.objects.filter(username=username):
            return  HttpResponse("<script>alert('User already exists');window.location='/myapp/home/user_register'</script>")
        user = User.objects.create_user(username=username, password=pwd)
        user.save()
        user.groups.add(Group.objects.get(name='user'))

        userinfo = Customer(Gender=gender,passport_no=passport,
                            Pincode=pincode,Country=country,
                            District=district,Place=place,
                            house_name=house_name,first_name=first_name,
                            last_name=last_name,username=username,
                            Email=email,
                            password=pwd,Dob=dob, Phone=phone,login_id=user.id)
        userinfo.save()
        return HttpResponse("<script>alert('New User created');window.location='/myapp/home/login' </script>")
    return render(request, 'User_Register_page.html')

def user_info(request):
    uinfo = Customer.objects.all()
    return render(request, 'user_info.html', {'uinfo': uinfo})


def user_page(request):
    #recomandation part
    user_bookings = Booking.objects.filter(customer_id_id=request.session['cid'])

    booked_packages = Packages.objects.filter(
        id__in=user_bookings.values_list('package_id', flat=True)
    )
    provider_ids = booked_packages.values_list('provider_id', flat=True).distinct()
    packages_with_same_providers = Packages.objects.filter(provider_id__in=provider_ids)
    #vailable packages
    pack = Packages.objects.all()
    return render(request, 'User_page.html',{'rec_packs':packages_with_same_providers,'pack':pack})
def provider_page(request):
    return render(request,'Tour_provider_page.html')

def manage_cat(request):
    dinfo = place_category.objects.all()
    if 'submit' in request.POST:
        category_name = request.POST['catbox']
        c = place_category(category_name=category_name)
        c.save()
        return HttpResponse("<script>alert('Added');window.location='/myapp/home/login/myapp/manage_cat/'</script>")
    return render(request, 'manage_cat.html', {'dinfo': dinfo})

def manage_cat_delete(request,id):
    cat_man = place_category.objects.get(id=id)
    cat_man.delete()
    return HttpResponse("<script>alert('deleted');window.location='/myapp/home/login/myapp/manage_cat/'</script>")
def manage_cat_update(request,id):
    cat_man = place_category.objects.get(id=id)
    dinfo = place_category.objects.all()
    if 'submit' in request.POST:
        cat_man.category_name = request.POST['catbox']
        cat_man.save()
        return HttpResponse("<script>alert('updated');window.location='/myapp/home/login/myapp/manage_cat/'</script>")
    return render(request,'Manage_cat.html',{'cat_man':cat_man,'dinfo':dinfo})

def provider_register(request):
    if 'sub' in request.POST:
        provider_name = request.POST['provider_name']
        user_name = request.POST['username']
        password = request.POST['pass']
        place = request.POST['place']
        district = request.POST['district']
        pincode = request.POST['pincode']
        phone = request.POST['phone']
        email = request.POST['email']
        if User.objects.filter(username=user_name):
            return HttpResponse("<script>alert('User already exists');window.location = '/myapp/home/login'</script>")
        user = User.objects.create_user(username=user_name, password=password)
        user.save()

        provider_info = tour_provider(provider_name=provider_name,
                                      Place=place,
                                      District=district,
                                      Pincode=pincode,
                                      phone=phone,
                                      Email=email,
                                      login_id=user.id,)
        provider_info.save()
        return HttpResponse("<script>alert('New user created');window.location ='/myapp/home/login'</script>")
    return render(request,'Provider_Register_page.html')
def provider_info(request):
    pinfo = tour_provider.objects.all()
    UserGroup = User.groups.through
    existing_users = UserGroup.objects.values_list('user_id', flat=True)
    return render(request ,'Tour_providerinfo.html',{'pinfo':pinfo,
                                                     'existing_users':list(existing_users),})

def reject_provider(request,login_id):
    user = User.objects.get(id=login_id)
    user.delete()
    return  HttpResponse("<script>alert('Tour provider rejected');window.location='/myapp/home/login/myapp/provider_info/'</script>")

def accept_provider(request,login_id):
    user = User.objects.get(id=login_id)
    user.groups.add(Group.objects.get(name='provider'))
    user.save()
    return  HttpResponse("<script>alert('Tour provider Accepted');window.location='/myapp/home/login/myapp/provider_info/'</script>")




def places_view(request):
    places = Places.objects.all()
    return render(request,'View_places.html',{'places':places})

def pack_details(request):
    pack = Packages.objects.all()
    return render(request, 'Pacakge_details.html', {'pack':pack})

def view_booking(request):
    booking = Booking.objects.all()
    return render(request, 'View_booking.html', {'booking':booking})

def view_complaint(request):
    complaint = Complaint.objects.all()
    return render(request,'View_complaints.html', {'complaint':complaint})
def complaint_reply(request,id):
    reply = Complaint.objects.get(id=id)
    complaint = Complaint.objects.all()
    if 'submit' in request.POST:
        reply.Reply = request.POST['reply']
        reply.save()
        return HttpResponse("<script>alert('reply sent');window.location='/myapp/home/login/myapp/view_complaint/'</script>")
    return render(request,'View_complaints.html',{'reply':reply,'complaint':complaint})

def view_review(request):
    reviews = review_ratings.objects.all()
    return render(request,'View_review.html', {'reviews':reviews})

def view_place_category(request):
    places = Places.objects.all()
    return render(request,'View_placeCategories.html', {'places':places})

def update_places(request,id=None):
    places = Places.objects.all()
    oneplace = None
    cat = place_category.objects.all()

    if id:
        oneplace = Places.objects.get(id=id)

        if 'submit' in request.POST:
            oneplace.place_name = request.POST['place_name']
            oneplace.Description = request.POST['Description']
            oneplace.category_id = request.POST['category']
            try:
                oneplace.Image = request.FILES['image']
            except:
                pass
            oneplace.Latitude = request.POST['lat']
            oneplace.Longitude = request.POST['lon']
            oneplace.save()
            return HttpResponse("<script>alert('Updated');window.location='/myapp/home/login/myapp/add_places/'</script>")
    return render(request,'Mange_places.html', {'places':places,'oneplace':oneplace,'cat':cat})

def add_places(request):
    places = Places.objects.all()
    cat = place_category.objects.all()
    if 'add' in request.POST:
        place_name = request.POST['place_name']
        category_id = request.POST['category']
        description = request.POST['Description']
        image = request.FILES['image']
        latitude = request.POST['lat']
        longitude = request.POST['lon']
        print("dddddddd",category_id)
        places = Places(place_name=place_name,
                       category_id=category_id,
                       Description=description,
                       Image=image,
                       Latitude=latitude,
                       Longitude=longitude,)
        places.save()
        return HttpResponse("<script>alert('Added');window.location='/myapp/home/login/myapp/add_places/'</script>")
    return render(request,'Mange_places.html',{'places':places,'cat':cat})

def delete_places(request,id):
    places = Places.objects.get(id=id)
    places.delete()
    return HttpResponse("<script>alert('Place deleted');window.location='/myapp/home/login/myapp/add_places/'</script>")

def view_destinations(request):
    destinations = Destinations.objects.all()
    place = Places.objects.all()
    providers = tour_provider.objects.all()
    cat = place_category.objects.all()
    if 'add' in request.POST:
        destination_name = request.POST['destination_name']
        activities = request.POST['Activities']
        activities_description = request.POST['Activities_description']
        activities_rate = request.POST['Activities_rate']
        category_id = request.POST['Categories']
        place_description = request.POST['place_description']
        image = request.FILES['image']
        latitude = request.POST['lat']
        longitude = request.POST['lon']
        provider = request.session['pid']

        dest = Destinations(destination=destination_name,Activities=activities,
                            Activities_description=activities_description,Activities_rate=activities_rate,
                            Category_id=category_id,Tour_provider_id=provider,Place_description=place_description,
                            Image=image,Latitude=latitude,Longitude=longitude,)
        dest.save()
        return HttpResponse("<script>alert('New destination Added');window.location='view_destinations'</script>")
    return render(request, 'Manage_destinations.html', {'destinations':destinations,'Places':place,'providers':providers,'cat':cat})

def update_destination(request,id):
    destinations = Destinations.objects.all()
    dest = Destinations.objects.get(id=id)
    providers = tour_provider.objects.all()
    cat = place_category.objects.all()
    if 'update' in request.POST:
        dest.destination = request.POST['destination_name']
        dest.Place_description = request.POST['place_description']
        dest.Activities = request.POST['Activities']
        dest.Activities_description = request.POST['Activities_description']
        dest.Activities_rate = request.POST['Activities_rate']
        try:
            dest.Image = request.FILES['image']
        except:
            pass

        dest.Latitude = request.POST['lat']
        dest.Longitude = request.POST['lon']
        dest.Categories_id = request.POST['Categories']
        dest.Tour_provider_id = request.session['pid']
        # dest.Places_id= request.POST['places']
        dest.save()
        return HttpResponse("<script>alert('Updated');window.location='view_destinations'</script>")
    return render(request,'Manage_destinations.html', {'destinations':destinations,
                                                                                    'dest':dest,
                                                                                    'providers':providers,
                                                                                    'cat':cat})
def delete_destination(request,id):
    dest = Destinations.objects.get(id=id)
    dest.delete()
    return HttpResponse("<script>alert('Deleted');window.location='view_destinations'</script>")

def manage_stays(request,id):
    stays = Stay.objects.all()
    destination_stays = stays.filter(Destination_id=id)
    provider = tour_provider.objects.all()
    if 'add' in request.POST:
        stays_name = request.POST['stay_name']
        provider_name = request.session.get('pid')
        stay_description = request.POST['stay_description']
        stay_image = request.FILES['image']
        new_stay = Stay(Tour_provider_id=provider_name,Destination_id_id=id,Image=stay_image,
                        stay_Description=stay_description,Name=stays_name)
        new_stay.save()
        return HttpResponse(f"<script>alert('New Stay added');window.location='/myapp/manage_stay/{id}/'</script>")
    return render(request,'Manage_stays.html', {'destination_stays': destination_stays,'provider':provider,'id':id})

def edit_stays(request,id):
    onestay= Stay.objects.get(id=id)
    manage_id = request.GET.get('manage_id')
    stays = Stay.objects.all()
    destination_stays = stays.filter(Destination_id=manage_id)
    provider = tour_provider.objects.all()
    if 'update' in request.POST:
        onestay.Name = request.POST['stay_name']
        onestay.Tour_provider_id = request.session.get('pid')
        onestay.stay_Description = request.POST['stay_description']
        try:
            onestay.Image = request.FILES['image']
        except:
            pass
        onestay.save()
        print(manage_id)
        return HttpResponse(f"<script>alert('Updated');window.location='/myapp/manage_stay/{manage_id}/'</script>")
    return render(request, 'Manage_stays.html',
                  {'destination_stays': destination_stays, 'provider': provider, 'id': id,'onestay':onestay})



    
def delete_stay(request,id):
    stay = Stay.objects.get(id=id)
    manage_id = request.GET.get('manage_id')
    stay.delete()
    return HttpResponse(f"<script>alert('Deleted');window.location='/myapp/manage_stay/{manage_id}/'</script>")

def view_packages(request):
    pid=request.session['pid']
    packages = Packages.objects.filter(provider_id=pid)
    places = Places.objects.all()

    if 'add' in request.POST:
        package_name = request.POST['package_name']
        selected_places = request.POST.getlist('places')  # Get multiple selected places
        amount = request.POST['amount']
        no_of_days = request.POST['no_of_days']
        no_of_nights = request.POST['no_of_nights']
        no_of_adults  = request.POST['no_of_adults']
        no_of_children = request.POST['no_of_children']
        
        new_package = Packages(
            package_name=package_name,
            amount=amount,
            no_of_days=no_of_days,
            no_of_nights=no_of_nights,
            no_of_adults=no_of_adults,
            no_of_children=no_of_children,
            provider_id=pid
        )
        new_package.save()
        
        # Add the selected places to the package
        for place_id in selected_places:
            place = Places.objects.get(id=place_id)
            new_package.places.add(place)
        
        return HttpResponse("<script>alert('Added');window.location='/myapp/view_packages'</script>")
    return render(request,'Manage_packages.html', {'packages':packages,'place':places,})

def edit_package(request,id):
    onepackage = Packages.objects.get(id=id)
    pid=request.session['pid']
    places = Places.objects.all()
    packages = Packages.objects.filter(provider_id=pid)
    if 'update' in request.POST:
        onepackage.package_name = request.POST['package_name']
        onepackage.amount = request.POST['amount']
        onepackage.no_of_days = request.POST['no_of_days']
        onepackage.no_of_nights = request.POST['no_of_nights']
        onepackage.no_of_adults  = request.POST['no_of_adults']
        onepackage.no_of_children = request.POST['no_of_children']
        onepackage.save()
        
        # Update the places for the package
        selected_places = request.POST.getlist('places')
        onepackage.places.clear()  # Remove existing places
        for place_id in selected_places:
            place = Places.objects.get(id=place_id)
            onepackage.places.add(place)
        
        return HttpResponse("<script>alert('Updated');window.location='/myapp/view_packages'</script>")
    return render(request, 'Manage_packages.html', {'onepackage': onepackage,'packages':packages,'place':places})

def delete_package(request,id):
    onepackage = Packages.objects.get(id=id)
    onepackage.delete()
    return HttpResponse("<script>alert('Deleted');window.location='/myapp/view_packages'</script>")

def manage_transportation(request):
    pid = request.session['pid']
    transportation = Transportation.objects.filter(Tour_provider_id=pid)
    if 'add' in request.POST:
        name = request.POST['name']
        type = request.POST['type']
        no_passengers = request.POST['no_of_passengers']
        rate = request.POST['rate']
        image = request.FILES['image']
        new_transport = Transportation(Name=name,Transportation_type=type,
                                       Rate=rate,Image=image,
                                       Tour_provider_id=pid,
                                       No_passengers=no_passengers)
        new_transport.save()
        return HttpResponse("<script>alert('Added');window.location='/myapp/manage_transportation'</script>")
    return render(request, 'Manage_transportation.html', {'transportation': transportation})

def edit_transportation(request,id):
    onetransport = Transportation.objects.get(id=id)
    pid = request.session['pid']
    transportation = Transportation.objects.filter(Tour_provider_id=pid)
    if 'update' in request.POST:
        onetransport.Name = request.POST['name']
        onetransport.Tour_provider_id = pid
        onetransport.Rate = request.POST['rate']
        try:
            onetransport.Image = request.FILES['image']
        except:
            pass

        onetransport.No_passengers = request.POST['no_of_passengers']
        onetransport.Transportation_type = request.POST['type']
        onetransport.save()
        return HttpResponse("<script>alert('Updated');window.location='/myapp/manage_transportation'</script>")
    return render(request, 'Manage_transportation.html', {'transportation': transportation,
                                                          'onetransport': onetransport})
def delete_transportation(request,id):
    onetransport = Transportation.objects.get(id=id)
    onetransport.delete()
    return HttpResponse("<script>alert('Deleted');window.location='/myapp/manage_transportation'</script>")







# def confirm_bookings(request,id=None):
#     bookings = Booking.objects.filter(package__provider_id=request.session['pid'])
#     onebooking = None
#     print(bookings)
#     if id:
#         onebooking = Booking.objects.get(id=id)
#         if 'confirm' in request.POST:
#             onebooking.amt_status = 'Confirmed'
#             onebooking.save()
#             print(bookings)
#             return HttpResponse("<script>alert('Payment Confirmed');window.location='/myapp/provider_page/confirm_booking'</script>")
#         print(bookings)
#     return render(request, 'View_booking_provider.html', {'bookings':bookings, 'onebooking':onebooking})


def view_enquiries(request):
    pid = request.session['pid']
    enquiries = Enquiry.objects.filter(provider_id=pid)
    return render(request,'View_enquiries.html', {'enquiries':enquiries})

def enquiries_reply(request,id):
    reply = Enquiry.objects.get(id=id)
    pid = request.session['pid']
    enquiries = Enquiry.objects.filter(provider_id=pid)
    if 'submit' in request.POST:
        reply.reply_details = request.POST['reply']
        reply.save()
        return HttpResponse("<script>alert('reply sent');window.location='/myapp/view_enquiries/'</script>")
    return render(request,'View_enquiries.html',{'reply':reply,'enquiries':enquiries})

def user_complaint(request):
    cid = request.session['cid']
    complaint = Complaint.objects.filter(customer_id_id=cid)
    if 'submit' in request.POST:
        complaint_details = request.POST['complaint']
        reply = 'Pending'
        date = datetime.today()
        new_complaint = Complaint(Complaint=complaint_details,Reply=reply,Datetime=date,customer_id_id=cid)
        new_complaint.save()
        return HttpResponse("<script>alert('Added');window.location='/myapp/user_complaint'</script>")

    return render(request,'Send_complaints.html', {'complaint':complaint})
def complaint_delete(request,id):
    onecomplaint = Complaint.objects.get(id=id)
    onecomplaint.delete()
    return HttpResponse("<script>alert('Deleted');window.location='/myapp/user_complaint'</script>")

def send_enquiries(request):
    cid = request.session['cid']
    enquiries = Enquiry.objects.filter(customer_id=cid)
    provider = tour_provider.objects.all()
    if 'submit' in request.POST:
        enquiry_details = request.POST['enquiry']
        reply = 'Pending'
        date = datetime.today()
        provider_id = request.POST['Tour_provider']
        new_enquiries = Enquiry(enquiry_details=enquiry_details,reply_details=reply,
                                  Datetime=date,customer_id=cid,provider_id_id=provider_id)
        new_enquiries.save()
        return HttpResponse("<script>alert('sent');window.location='/myapp/send_enquiries/'</script>")
    return render(request,'Send_enquiries.html', {'provider':provider,'enquiries':enquiries})

def enquiry_delete(request,id):
    oneenquiry = Enquiry.objects.get(id=id)
    oneenquiry.delete()
    return HttpResponse("<script>alert('deleted');window.location='/myapp/send_enquiries/'</script>")

def custom_package(request):
    book = Destinations.objects.all()
    return render(request,'Custom_package.html',{'book':book})
def select_stay(request,id):
    stays = Stay.objects.filter(Destination_id_id=id)
    des_id=id
    return render(request,'Select_stay.html',{'stays':stays,'des_id':des_id})

def select_transportation(request,stay_id,provider_id,des_id):
    transportations = Transportation.objects.filter(Tour_provider_id=provider_id)
    des_id=des_id
    stay_id=stay_id
    provider_id=provider_id
    return render(request,'Select_transport.html',{'des_id':des_id,'stay_id':stay_id,'provider_id':provider_id,'transportations':transportations})

def custom_book(request,trans_id,des_id,stay_id,provider_id):
    bookings = Book.objects.filter(customer_id=request.session['cid'])
    if 'book' in request.POST:
        user_id = request.session['cid']
        stay_id = stay_id
        destination_id=des_id
        transportation_id=trans_id
        date=datetime.today()
        fdate = request.POST['from_date']
        to_date = request.POST['to_date']
        no_days = request.POST['no_date']
        cus_book = Book(transportation_id=transportation_id,stay_id=stay_id,destination_id=destination_id,
                        customer_id=user_id,no_of_days=no_days,date=date,from_date=fdate,to_date=to_date)
        cus_book.save()
        return HttpResponse("<script>alert('Booking_Added');window.location='/myapp/custom_book/<trans_id>/<des_id>/<stay_id>/<provider_id>/'</script>")
    return render(request,'Custom_book.html',{'book':bookings})
def user_pack_details(request):
    pack = Packages.objects.all()
    return render(request, 'Pacakge_details_user.html', {'pack':pack})

def make_favorite(request,id):
    pack_id = id
    cid = request.session['cid']
    new_favorite = Favorites(package_id=pack_id,customer_id_id=cid)
    new_favorite.save()
    return HttpResponse("<script>alert('favorite_Added');window.location='/myapp/user_pack_details/'</script>")

def view_favs(request):
    fav_pack = Favorites.objects.filter(customer_id_id=request.session['cid'])
    return render(request,'View_favs.html',{'fav_pack':fav_pack})
def delete_fav(request,id):
    fav=Favorites.objects.get(id=id)
    fav.delete()
    return HttpResponse("<script>alert('Deleted');window.location='/myapp/view_favs/'</script>")

def book_pack(request):
    pack = Packages.objects.all()
    return render(request, 'Book_pack.html', {'pack':pack})

def confirm_book(request,id):
    cid = request.session['cid']
    booking_pack = Booking.objects.filter(customer_id_id=cid)
    one_package = Packages.objects.get(id=id)
    if 'Confirm' in request.POST:
        quantity = request.POST['quantity']
        pack_id = id
        customer_id = request.session['cid']
        booked_date = datetime.today()
        tour_date = request.POST['tour_date']
        total_amount = one_package.amount * int(quantity)
        con_book = Booking(package_id=pack_id,customer_id_id=customer_id,quantity=quantity,
                           tour_date=tour_date,total_amount=total_amount,
                           booked_date=booked_date
                           )
        con_book.save()
        booking_id=con_book.id
        return HttpResponse(f"<script>alert('Booked');window.location='/myapp/make_payment/{booking_id}'</script>")


    return render(request, 'Confirm_book.html', {'booking_pack':booking_pack,})

def make_payment(request,id):
    cid = request.session['cid']
    # booking_pack = Booking.objects.filter(customer_id_id=cid)
    pay_book = Booking.objects.get(id=id)
    if 'pay' in request.POST:
        booking_id = pay_book.id
        amount = pay_book.total_amount
        pay_mode = request.POST['pay_mode']
        date=datetime.today()
        pay_details = Payment(booking_id=booking_id,Amount=amount
                              ,pay_mode=pay_mode,Datetime=date)
        pay_details.save()
        pay_book.amt_status = 'Paid'
        pay_book.save()
        return HttpResponse(f"<script>alert('payed');window.location='/myapp/home/login/myapp/user_page'</script>")


    return render(request,'Make_payment.html',{'pay_book':pay_book})

def user_message(request):
    customers = Customer.objects.all()
    return render(request, 'User_message.html', {'customers':customers})
def message_box(request,login_id):
    curr_sender_id = request.session['lid']
    chat = Chat.objects.filter(
                (Q(receiver_id_id=login_id,sender_id_id=curr_sender_id)|
                 Q(receiver_id_id=curr_sender_id,sender_id_id=login_id))).order_by('id')
    receiver = Customer.objects.get(login_id=login_id)
    if 'send' in request.POST:
        message = request.POST['msg']
        receiver_id = login_id
        sender_id = curr_sender_id
        sender_type = 'user'
        receiver_type = 'user'
        new_message = Chat(Message=message,sender_type=sender_type,
                           receiver_type=receiver_type,receiver_id_id=receiver_id,
                           sender_id_id=sender_id)
        new_message.save()
    return render(request, 'Message_box.html', {'chat':chat,'sender_id':curr_sender_id,
                                                'login_id':login_id,'receiver':receiver,})

def give_review(request,id):
    if 'submit' in request.POST:
        rating = request.POST['rating']
        review = request.POST['review']
        pack_id = id
        customer_id = request.session['cid']
        date = datetime.today()
        new_review = review_ratings(Rating=rating,  Review=review,  Datetime=date,  Customer_id=customer_id,
                                    package_id_id=pack_id)
        new_review.save()
        return HttpResponse("<script>alert('Thanks for review');window.location = '/myapp/home/login/myapp/user_page'</script>")
    return render(request,'Give review.html')

def view_booking_provider(request):
    booking_packs = Booking.objects.filter(package__provider_id=request.session['pid'])
    custom_book_packs = Book.objects.all()
    return render(request,'View_booking_provider.html',{'booking_packs':booking_packs,'custom_book_packs':custom_book_packs})

def confirm_booking(request,id):
    booking_pack = Booking.objects.get(id=id)
    booking_pack.status='Confirmed'
    booking_pack.save()
    return HttpResponse("<script>alert('confirmed');window.location = '/myapp/view_booking_provider'</script>")

def confirm_custom_booking(request,id):
    booking_custom_pack = Book.objects.get(id=id)
    booking_packs = Booking.objects.filter(package__provider_id=request.session['pid'])
    custom_book_packs = Book.objects.all()
    if 'submit' in request.POST:
        booking_custom_pack.status='Confirmed'
        booking_custom_pack.amount=request.POST['amount']
        booking_custom_pack.save()
        return HttpResponse("<script>alert('amount details  send');window.location = '/myapp/view_booking_provider'</script>")
    return render(request,'View_booking_provider.html',{'booking_custom_pack':booking_custom_pack,
                                                        'booking_packs':booking_packs,'custom_book_packs':custom_book_packs})

# def view_recommendation(request):
#     user_bookings = Booking.objects.filter(customer_id_id=request.session['cid'])
#
#     booked_packages = Packages.objects.filter(
#         id__in=user_bookings.values_list('package_id', flat=True)
#     )
#     provider_ids = booked_packages.values_list('provider_id', flat=True).distinct()
#     packages_with_same_providers = Packages.objects.filter(provider_id__in=provider_ids)
#     return render(request,'User_page.html',{'rec_packs':packages_with_same_providers,})







