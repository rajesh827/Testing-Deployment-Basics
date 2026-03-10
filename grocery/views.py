from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import NoteForm
from .models import Note


def index(request):
    """Lab 15 notes page used for Django tests and Selenium tests."""
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save()
            messages.success(
                request,
                f'Note "{note.title}" created successfully,'
            )
            return redirect("grocery:index")
    else:
        form = NoteForm()

    context = {
        "form": form,
        "notes": Note.objects.all(),
    }
    return render(request, "grocery/index.html", context)
