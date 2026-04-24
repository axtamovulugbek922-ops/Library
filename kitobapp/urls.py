from django.urls import path
from . import views

urlpatterns = [
    path('',views.main, name='main-page'),
    path('kitoblar/', views.kitoblar_view, name='kitoblar'),
    path('create-book/', views.create_book, name='create-book'),
    path('update-book/<int:pk>/', views.update_book, name='update-book'),
    path('delete-book/<int:pk>/', views.delete_book, name='delete-book'),
    path('detail/<int:pk>/', views.detail_book, name='detail-book'),

    path('authors/', views.create_author, name='create-author'),
    path('create_author/', views.author_list, name='authors'),
    path('author/<int:pk>/', views.detail_author_books, name='detail_author-books'),

    path('book-category/',views.category,name='book-category'),
    path('book-category/<int:pk>/',views.detail_category_books,name='detail_category_book'),

    path('about-us/',views.about_us,name='about-us'),

    path('search/', views.search_books, name='kitob-search'),

    path('borrow/<int:pk>/', views.borrow_book, name='borrow-book'),
    path('return/<int:pk>/', views.return_book, name='return-book'),
    path('my-borrows/', views.my_borrows, name='my-borrows'),
]