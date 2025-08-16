from django.shortcuts import render, redirect
from .models import Entry

def home(request):
    return render(request, 'home.html')

def login(request):
    return render(request, 'login.html')

def create(request):
    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')

        # Save to database
        Entry.objects.create(
            name=name,
            phone=phone,
            email=email,
            address=address
        )

        return redirect('display')
    return render(request, 'create.html')

def display(request):
    entries = Entry.objects.all()
    return render(request, 'display.html', {'entries': entries})

def delete(request, entry_id):
    entry = Entry.objects.filter(id=entry_id)
    entry.delete()
    return redirect('display')

def update(request, entry_id):
    entry = Entry.objects.get(id=entry_id)

    if request.method == "POST":
        entry.name = request.POST.get('name')
        entry.phone = request.POST.get('phone')
        entry.email = request.POST.get('email')
        entry.address = request.POST.get('address')
        entry.save()
        return redirect('display')

    return render(request, 'update.html', {'entry': entry})
