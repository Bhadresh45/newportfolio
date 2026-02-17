from django.contrib import messages
from django.shortcuts import render, redirect

from myapp.models import *


# Create your views here.

# jayesh
# jay@123gmail.com
# pass = 12

def index(request):
    return render(request,'jayesh.html')

# def insertregisterrations(request):
#     if request.method =='POST':
#         print("received data:",request.POST)
#         Contact = sendmessage.objects.create(
#             umessager_name = request.POST.get('name'),
#             uemail = request.POST.get('email'),
#             usubject = request.POST.get('subject'),
#             umessage = request.POST.get('u_message')
#
#         )
#         Contact.save()
#         print("saved Contact Id:",Contact.id)
#         return redirect("success")
#
#     return render(request,'jayesh.html')

def success(request):
    return render(request,'success.html')





def insertcontact(request):

    umessager_name = request.POST.get('name'),
    uemail = request.POST.get('email'),
    usubject = request.POST.get('subject'),
    umessage = request.POST.get('u_message')

    insertquery = sendmessage(messager_name=umessager_name, email=uemail, subject=usubject, message=umessage)

    insertquery.save()

    messages.success(request, 'inquiry send successfully')
    return render(request, 'jayesh.html')