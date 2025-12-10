from django.shortcuts import get_object_or_404, render, redirect
from .forms import AuthorForm, QuoteForm
from django.core.paginator import Paginator

from .models import Author, Quote, Tag





# Create your views here.

def main(request, page=1):
    quotes = Quote.objects.all()
    per_page = 10
    paginator = Paginator(list(quotes), per_page)
    quotes_on_page = paginator.page(page)
    return render(request, "quotes/index.html", context={"quotes": quotes_on_page})

def author_detail(request, author_name):
    author = get_object_or_404(Author, fullname=author_name)
    return render(request, "quotes/author_detail.html", {"author": author})


def add_author(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("quotes:root")
    else:
        form = AuthorForm()
    return render(request, "quotes/add_author.html", {"form": form})


def add_quote(request):
    if request.method == "POST":
        form = QuoteForm(request.POST)
        if form.is_valid():
            new_quote = form.save(commit=False)
            new_quote.save()

            tags_str = form.cleaned_data["tags"]
            tag_names = [t.strip() for t in tags_str.split(",") if t.strip()]
            for tag_name in tag_names:
                tag, created = Tag.objects.get_or_create(name=tag_name)
                new_quote.tags.add(tag)

            return redirect("quotes:root")
    else:
        form = QuoteForm()
    return render(request, "quotes/add_quote.html", {"form": form})