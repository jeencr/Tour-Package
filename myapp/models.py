from django.contrib.auth.models import User
from django.db import models

# Create your models here.


class tour_provider(models.Model):

    provider_name = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    District = models.CharField(max_length=100)
    Pincode = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    Email = models.CharField(max_length=100)
    login = models.OneToOneField(User,on_delete=models.CASCADE)


class Customer(models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    house_name = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    District = models.CharField(max_length=100)
    Country =models.CharField(max_length=100)
    Pincode = models.CharField(max_length=100)
    Phone = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    passport_no = models.CharField(max_length=100)
    Gender = models.CharField(max_length=100)
    Dob = models.CharField(max_length=100)
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    login = models.OneToOneField(User,on_delete=models.CASCADE)

class place_category(models.Model):

    category_name = models.CharField(max_length=100)

class Places(models.Model):

    place_name = models.CharField(max_length=100)
    category = models.ForeignKey(place_category, on_delete=models.CASCADE)
    Description = models.TextField()
    Image = models.ImageField()
    Latitude = models.FloatField()
    Longitude = models.FloatField()




class Packages (models.Model):

    package_name = models.CharField(max_length=100)
    provider = models.ForeignKey(tour_provider, on_delete=models.CASCADE)
    amount = models.IntegerField()
    no_of_days = models.IntegerField()
    no_of_nights = models.IntegerField()
    no_of_adults = models.IntegerField()
    no_of_children = models.IntegerField()
    places = models.ManyToManyField(Places)


class Booking(models.Model):

    package = models.ForeignKey(Packages, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    customer_id = models.ForeignKey(Customer, on_delete=models.CASCADE)
    booked_date = models.CharField(max_length=100)
    tour_date = models.CharField(max_length=100)
    status = models.CharField(max_length=100,default="Pending")
    total_amount = models.IntegerField()
    amt_status = models.CharField(max_length=100,default='Pending')


class Payment(models.Model):

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    Amount = models.IntegerField()
    pay_mode = models.CharField(max_length=100)
    Datetime = models.DateTimeField(max_length=100)


class Complaint(models.Model):

    customer_id = models.ForeignKey(Customer, on_delete=models.CASCADE)
    Complaint = models.TextField()
    Reply = models.TextField()
    Datetime = models.CharField(max_length=100)



class Favorites(models.Model):

    package = models.ForeignKey(Packages, on_delete=models.CASCADE)
    customer_id = models.ForeignKey(Customer, on_delete=models.CASCADE)


class Enquiry(models.Model):

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    provider_id = models.ForeignKey(tour_provider, on_delete=models.CASCADE)
    enquiry_details = models.TextField()
    reply_details = models.TextField()
    Datetime = models.CharField(max_length=100)

# •
class review_ratings(models.Model):

    Rating = models.IntegerField()
    Review = models.TextField()
    package_id = models.ForeignKey(Packages, on_delete=models.CASCADE)
    Customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    Datetime = models.CharField(max_length=100)




class Destinations(models.Model):

    Tour_provider = models.ForeignKey(tour_provider, on_delete=models.CASCADE)
    Category = models.ForeignKey(place_category, on_delete=models.CASCADE)
    destination = models.CharField(max_length=100)
    Activities = models.TextField()
    Activities_description = models.TextField()
    Activities_rate = models.TextField()
    Place_description = models.TextField()
    Image = models.ImageField()
    Latitude = models.FloatField()
    Longitude = models.FloatField()
class Transportation(models.Model):

    Tour_provider = models.ForeignKey(tour_provider, on_delete=models.CASCADE)
    Name = models.CharField(max_length=100)
    Transportation_type = models.CharField(max_length=100)
    No_passengers = models.IntegerField()
    Rate = models.IntegerField()
    Image = models.ImageField()



class Stay(models.Model):

    Tour_provider = models.ForeignKey(tour_provider, on_delete=models.CASCADE)
    Destination_id = models.ForeignKey(Destinations, on_delete=models.CASCADE)
    Name = models.CharField(max_length=100)
    stay_Description = models.TextField()
    Image = models.ImageField()

class Book(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    stay = models.ForeignKey(Stay, on_delete=models.CASCADE)
    transportation = models.ForeignKey(Transportation, on_delete=models.CASCADE)
    date = models.CharField(max_length=100)
    amount = models.CharField(max_length=100,default='waiting')
    status = models.CharField(max_length=100,default='Pending')
    from_date = models.CharField(max_length=100)
    to_date = models.CharField(max_length=100)
    no_of_days = models.IntegerField()
    destination = models.ForeignKey(Destinations, on_delete=models.CASCADE)

class Chat(models.Model):
    sender_id = models.ForeignKey(Customer, on_delete=models.CASCADE,related_name='sender')
    receiver_id = models.ForeignKey(Customer, on_delete=models.CASCADE,related_name='receiver')
    Message = models.TextField()
    sender_type = models.CharField(max_length=100)
    receiver_type = models.CharField(max_length=100)
















