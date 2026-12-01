from django.shortcuts import render
from myShop.models import  phones



def phone_list_view(request):
    if request.method == "GET":
          phones.objects.all()
    return render(request, 'phone_list.html', {'phones': phones})
