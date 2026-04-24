from django import forms
from .models import Book,Author,Category,Borrow

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'category',
            'count',
            'is_available',
        ]
class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name']
