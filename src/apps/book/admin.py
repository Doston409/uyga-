from django.contrib import admin
from apps.book.models import Book, Author


# Register your models here.


admin.site.register(Book)
admin.site.register(Author)
