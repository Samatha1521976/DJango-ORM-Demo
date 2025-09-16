from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Book


class BookListView(ListView):
    model = Book
    context_object_name = 'books' # template uses 'books'
    template_name = 'books/book_list.html'


class BookDetailView(DetailView):
    model = Book
    context_object_name = 'book' # template uses 'book'
    template_name = 'books/book_detail.html'


class BookCreateView(CreateView):
    model = Book
    fields = ['title', 'author', 'pages']
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list')


class BookUpdateView(UpdateView):
    model = Book
    fields = ['title', 'author', 'pages']
    template_name = 'books/book_form.html' # reuse the same form template
    success_url = reverse_lazy('book_list')


class BookDeleteView(DeleteView):
    model = Book
    context_object_name = 'book'
    template_name = 'books/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')
