from django.forms import ModelChoiceField, ModelForm, CharField, TextInput,Select
from .models import Author, Quote


class AuthorForm(ModelForm):
    fullname = CharField(max_length=100, required=True, widget=TextInput(attrs={"class": "form-control"}))
    born_date = CharField(max_length=50, required=True, widget=TextInput(attrs={"class": "form-control"}))
    born_location = CharField(max_length=100, required=True, widget=TextInput(attrs={"class": "form-control"}))
    description = CharField(max_length=500, required=True, widget=TextInput(attrs={"class": "form-control"}))

    class Meta:
        model = Author
        fields = ["fullname", "born_date", "born_location", "description"]
        


class QuoteForm(ModelForm):
    quote = CharField(max_length=100, required=True, widget=TextInput(attrs={"class": "form-control"}))
    author = ModelChoiceField(queryset=Author.objects.all(), widget=Select(attrs={"class": "form-select"}))
    tags = CharField(
        max_length=200,
        help_text="Введите теги через запятую",
        widget=TextInput(attrs={"class": "form-control"}),
    )

    class Meta:
        model = Quote
        fields = ["quote", "author", "tags"]
