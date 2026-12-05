from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
# Create your views here.

def contact_page(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your message has been submitted successfully!'
            )
            return redirect('contact:contact')
    else:
        form = ContactForm()
    context = {
        'form': form,
        'map_url': 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d23136.221697304667!2d23.749703088067392!3d37.953743551051836!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x14a1bd7d18ceb21f%3A0x654cbeb4e950055a!2zzpLPjc-Bz4nOvc6xz4I!5e1!3m2!1sel!2sgr!4v1792849345369!5m2!1sel!2sgr' ,
        'map_title': 'D&D shop location ',
    }


    return render(
        request,
        'contact/contact.html',
        context
    )