from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from .forms import ContactForm
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import Contact

# Create your views here.

# List all contacts
def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

# View contact details
def contact_detail(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return render(request, 'contacts/contact_detail.html', {'contact': contact})

# Create a new contact
def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/contact_form.html', {'form': form})

# Update an existing contact
def contact_update(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm(instance=contact)
    return render(request, 'contacts/contact_form.html', {'form': form})

# Delete a contact
def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        return redirect('contact_list')
    return render(request, 'contacts/contact_confirm_delete.html', {'contact': contact})

@csrf_exempt
def undo_delete(request):
    if request.method == "POST":
        data = json.loads(request.body)

        Contact.objects.create(
            id=data["id"],
            first_name=data["name"].split()[0],
            last_name=data["name"].split()[1],
            email=data["email"],
            phone=data["phone"]
        )

        return JsonResponse({"status": "restored"})