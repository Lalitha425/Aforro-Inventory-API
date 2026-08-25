from django.urls import path
from .views import ProductSearchView, ProductAutocompleteView

urlpatterns = [
    path("search/", ProductSearchView.as_view()),
    path("autocomplete/", ProductAutocompleteView.as_view()),
]