from django.urls import path
from .views import NotesDetailView,NotesListView,add_note

url_patterns=[
    path('',NotesListView.as_view(),name="note_list"),
    path('note/<int:pk>',NotesDetailView.as_view(),name="note_detail"),
    path('add/',add_note,name="add_note"),
]