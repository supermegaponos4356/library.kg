from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from datetime import datetime
from book.models import Book
from book.forms import BookForm


def hello_world_view(request):
    if request.method == "GET":
        return HttpResponse('привет это мой первый проект на django')


def about_me_view(request):
    if request.method == "GET":
        return HttpResponse('привет меня зовут бекназар мне 16 лет я бэкенд деволопер')






def favorite_writer(request):
    if request.method == "GET":
        return HttpResponse('мои любимые писатели Кормак Маккарти и Говард Лавкрафт')





def datetime_view(request):
    if request.method == "GET":
        now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        return HttpResponse(f"Текущее время: {now}")
    



def book_view(request):
    if request.method == "GET":
        books = Book.objects.all().order_by('-id')
    return render(request, 'book_list.html',{'book_list': books})





def bookdetail_view(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'book_detail.html', {'book': book})



def create_book_view(request):
    if request.method == "POST":
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/booklist/')
    else:
        form_obj = BookForm()

    return render(request, 'create_book.html', {'form': form_obj})



def update_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    if request.method == "POST":
        form_obj = BookForm(request.POST, request.FILES, instance=book_id)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/booklist/')
    else:
        form_obj = BookForm(instance=book_id)

    return render(request, 'update_book.html', {'form':form_obj, 'book_id':book_id})




def delete_book_view(request,id):
    book_id = get_object_or_404(Book, id=id)
    book_id.delete()
    return redirect('/booklist/')



