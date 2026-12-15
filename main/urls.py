"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from book.views import  hello_world_view, about_me_view, favorite_writer, datetime_view, book_view, bookdetail_view, create_book_view, update_book_view, delete_book_view
from myShop.views import phone_list_view, phone_detail_view
from cloth.views import cloth_list_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello_world/', hello_world_view ),
    path('about_me/', about_me_view),
    path('writer/', favorite_writer),
    path('datetime/', datetime_view),
    path('booklist/', book_view),
    path('bookdetail/<int:id>/', bookdetail_view, name='book_detail'),
    path('phonelist/', phone_list_view, name='phone_list'),
    path('phonelist/<int:id>/', phone_detail_view, name='phone_detail'),
    path('clothlist/', cloth_list_view, name='cloth_list'),
    path('createbook/', create_book_view, name='create_book'),
    path('bookupdate/<int:id>/update/', update_book_view, name='book_update'),
    path('bookdelete/<int:id>/', delete_book_view, name='delete_book'),
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

