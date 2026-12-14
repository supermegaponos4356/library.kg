from django.contrib import admin
from cloth.models import ClothOwner,Cloth,CommentCloth,StateProductNumber

admin.site.register(ClothOwner)
admin.site.register(Cloth)
admin.site.register(CommentCloth)
admin.site.register(StateProductNumber)
