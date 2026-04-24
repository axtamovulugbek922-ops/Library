from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from .models import Book,Author,Category,Borrow
from account.models import CustomUser
from .forms import BookForm,AuthorForm
# book uchun
def is_admin(user):
    return user.is_authenticated and user.is_superuser

def main(request):
    users = CustomUser.objects.all()
    return render(request, 'main.html', {"users": users})


def kitoblar_view(request):
    books = Book.objects.all()
    return render(request, 'kitoblar.html', {
        'books': books,
        'hide_navbar': True
    })
@login_required
@user_passes_test(is_admin)
def create_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create-book')
    else:
        form = AuthorForm()

    return render(request, 'create/createauthor.html', {
        'author': form,
        'hide_navbar': True
    })
@login_required
@user_passes_test(is_admin)
def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('kitoblar')
    else:
        form = BookForm()

    return render(request, 'create/createbook.html', {
        'form': form,
        'hide_navbar': True
    })

@login_required
@user_passes_test(is_admin)
def update_book(request, pk):
    data = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=data)
        if form.is_valid():
            form.save()
            redirect('kitoblar')
    else:
        form = BookForm()
    return render(request, 'create/createbook.html', {'form': form, 'hide_navbar': True})


def detail_book(request, pk):
    data = get_object_or_404(Book, pk=pk)
    return render(request, 'details/detail_book.html', {'book': data, 'hide_navbar': True})

@login_required
@user_passes_test(is_admin)
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('kitoblar')

def borrow_book(request, pk):
    book = get_object_or_404(Book, id=pk)

    if book.count > 0:
        book.count -= 1
        book.save()

        Borrow.objects.create(
            user=request.user,
            book=book
        )

    return redirect('books')

def return_book(request, pk):
    borrow = get_object_or_404(Borrow, id=pk, user=request.user)

    if not borrow.is_returned:
        borrow.is_returned = True
        borrow.return_date = timezone.now()
        borrow.save()

        # kitob count +1
        book = borrow.book
        book.count += 1
        book.save()

    return redirect('my-borrows')

def my_borrows(request):
    borrows = Borrow.objects.filter(user=request.user)
    return render(request, 'my_borrows.html', {'borrows': borrows})

# category uchun

def category(request):
    info = Category.objects.all()
    return render(request,'category.html',{
        'form':info,
        'hide_navbar': True
    })

def detail_category_books(request, pk):
    category = Category.objects.get(id=pk)
    books = Book.objects.filter(category=category)

    return render(request, 'details/detail_category_book.html', {
        'category': category,
        'books': books,
        'hide_navbar': True,
    })

def author_list(request):
    info = Author.objects.all()
    return render(request,'authors.html',{
        'authors':info,
        'hide_navbar': True
    })

def detail_author_books(request, pk):
    author = Author.objects.get(id=pk)
    books = Book.objects.filter(author=author)

    return render(request, 'details/detail_author_book.html', {
        'author': author,
        'books': books,
        'hide_navbar': True,
    })

def about_us(request):
    return render(request,'biz_haqimizda.html',{'hide_navbar': True,})

from django.shortcuts import render
from .models import Book
from django.db.models import Q

def search_books(request):
    query = request.GET.get('q')
    results = []

    if query:
        results = Book.objects.filter(
            Q(title__icontains=query) |          # ✅ name emas -> title
            Q(author__name__icontains=query) |   # agar Author modelda name bo‘lsa
            Q(category__name__icontains=query)    # agar Category modelda name bo‘lsa
        )

    return render(request, 'search.html', {
        'query': query,
        'books': results,
        'hide_navbar': True,
    })