"""
URL configuration for Tour_Package project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [
path('home/', views.home),
    path('home/user_register/', views.user_register),
    path('home/login/', views.login),
    path('home/login/myapp/admin_page', views.admin_page),
    path('home/login/myapp/user_info/', views.user_info),
    path('home/login/myapp/user_page', views.user_page),
    path('home/login/myapp/provider_page', views.provider_page),
    path('home/login/myapp/manage_cat/', views.manage_cat),
    path('home/login/myapp/manage_cat/manage_cat_delete/<id>', views.manage_cat_delete),
    path('home/login/myapp/manage_cat/manage_cat_update/<id>', views.manage_cat_update),
    path('home/provider_register/', views.provider_register),
    path('home/login/myapp/provider_info/', views.provider_info),
    path('home/login/myapp/places_view/', views.places_view),
    path('home/login/myapp/pack_details/',views.pack_details),
    path('home/login/myapp/provider_info/reject_provider/<login_id>', views.reject_provider),
    path('home/login/myapp/provider_info/accept_provider/<login_id>', views.accept_provider),
    path('home/login/myapp/view_booking/', views.view_booking),
    path('home/login/myapp/view_complaint/', views.view_complaint),
    path('home/login/myapp/view_complaint/complaint_reply/<id>', views.complaint_reply),

    path('home/login/myapp/view_review/',views.view_review),
    path('home/login/myapp/view_place_category/',views.view_place_category),
    path('home/login/myapp/update_places/', views.update_places),
    path('home/login/myapp/add_places/update_places/<id>',views.update_places),
    path('home/login/myapp/add_places/',views.add_places),
    path('home/login/myapp/add_places/delete_places/<id>',views.delete_places),
    path('view_destinations',views.view_destinations),
    path('edit_destination<id>',views.update_destination),
    path('delete_destination<id>',views.delete_destination),
    path('manage_stay/<int:id>/',views.manage_stays),
    path('delete_stays/<id>/',views.delete_stay),
    path('edit_stays/<id>/',views.edit_stays),
    path('view_packages',views.view_packages),
    path('edit_package/<id>',views.edit_package),
    path('delete_package/<id>',views.delete_package),
    # path('confirm_booking/<id>',views.confirm_bookings),
    # path('provider_page/confirm_booking/',views.confirm_bookings),
    path('manage_transportation/',views.manage_transportation),
    path('edit_transportation/<id>',views.edit_transportation),
path('delete_transportation/<id>',views.delete_transportation),
    path('view_enquiries/', views.view_enquiries),
    path('enquiries_reply/<id>', views.enquiries_reply),
    path('user_complaint/',views.user_complaint),
    path('complaint_delete/<id>',views.complaint_delete),
    path('send_enquiries/',views.send_enquiries),
    path('enquiries_delete/<id>',views.enquiry_delete),
    path('custom_packages/',views.custom_package),
    path('select_stay/<id>/',views.select_stay),
    path('select_transportation/<stay_id>/<provider_id>/<des_id>/',views.select_transportation),
    path('custom_book/<trans_id>/<des_id>/<stay_id>/<provider_id>/',views.custom_book),
    path('make_favorite/<id>',views.make_favorite),
    path('user_pack_details/',views.user_pack_details),
    path('view_favs/',views.view_favs),
    path('delete_fav/<id>',views.delete_fav),
    path('book_pack/',views.book_pack),
    path('confirm_book/<id>',views.confirm_book),

    path('make_payment/<id>/', views.make_payment),
    path('user_message/',views.user_message),
    path('message_box/<login_id>/',views.message_box),
    path('give_review/<id>',views.give_review),
    path('view_booking_provider/',views.view_booking_provider),
    path('confirm_booking/<id>', views.confirm_booking),
    path('confirm_custom_booking/<id>', views.confirm_custom_booking),
    # path('view_recommendation',views.view_recommendation),

]
