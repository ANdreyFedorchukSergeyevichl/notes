from django.shortcuts import render,redirect
from .models import Notes
from .forms import NoteForm
from django.views.generic import ListView,DetailView

class NotesListView(ListView):
    model=Notes
    template_name='notes\notes_list.html'

class NotesDetailView(DetailView):
    model=Notes
    template_name='notes\note_detail.html'

def add_note(request):
    if request.method == 'POST':
        form=NoteForm(request.POST)
        if form.is_valid:
            form.save()
            return redirect('note_list')
        
    else:
        form=NoteForm()
    content={'form':form}
    return render(request,'notes\add_note.html',context)

