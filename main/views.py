from django.shortcuts import render,redirect

from main.models import Book

from .forms import BookForm


# Create your views here.




def get_books(request):

    books = Book.objects.all()

    context = {
        'books' : books
    }

    return render(request,'home.html',context)


def detail_book(request,pk):

    book = Book.objects.get(pk=pk)

    return render(request, 'detail.html', { 'book' : book })




def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            Book.objects.create(
                title=data['title'],
                author=data['author'],
                price=data['price']
            )

            return redirect('home')
    else:
        form = BookForm()

    return render(request, 'add_book.html', {'form': form})
