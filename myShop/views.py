from django.shortcuts import get_object_or_404, render
from myShop.models import  phones



def phone_list_view(request):
    if request.method == "GET":
          phones.objects.all()
    return render(request, 'phonelist.html', {'phones': phones})



def phone_detail_view(request, pk):
    phone = get_object_or_404(phones, pk=pk)
    serial = getattr(phone, 'statenumberphone', None)
    comments = phone.reviews.all()
    return render(
        request,
        'phonedetail.html',
        {
            'product': phone,
            'serial': serial,
            'comments': comments,
        },
    )