from django.contrib import admin
from django.urls import path
from main.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',get_books, name='home'),
    path('book/<int:pk>',detail_book, name='detail'),
    path('add_book/',add_book,name = 'add_book')
]
