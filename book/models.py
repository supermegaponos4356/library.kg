from django.db import models

class Book(models.Model):
    tittle = models.CharField(max_length=100,
                              verbose_name='укажите название книги',null=True)
    image_1 = models.ImageField(upload_to='book/', verbose_name='загрузите картнинку лицевой части книги',null=True)
    image_2 = models.ImageField(upload_to='book/', verbose_name='загрузите фото автора',null=True)
    description = models.TextField(verbose_name='укажите описание книги', blank=True)
    genre = models.CharField(max_length=100,
                              verbose_name='укажите жанр книги',null=True)
    audio_book = models.URLField(verbose_name='укажите ссылку ауидокниги',null=True)
    author = models.CharField(max_length=100,
                              verbose_name='укажите автора книги',null=True)
    count_pages = models.PositiveIntegerField(verbose_name='укажите кол-во страниц',null=True)
    create_data_book = models.DateField(verbose_name='укажите дату книги', null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True )


    def __str__(self):
        return f'{self.tittle}-{self.created_at}'




class Meta:
    verbose_name = 'книга'
    verbose_name_plural = 'книги'