from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),                       # Index page
    path("wiki/<str:title>/", views.entry, name="entry"),      # View a specific entry
    path("search/", views.search, name="search"),             # Search page
    path("new/", views.new_page, name="new_page"),            # Create a new page
    path("edit/<str:title>/", views.edit, name="edit"),       # Edit an entry
    path("random/", views.random_page, name="random_page")    # Random entry
]
