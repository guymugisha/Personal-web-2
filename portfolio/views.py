from django.shortcuts import render

def home(request):
    return render(request, 'portfolio/index.html', {'page_class': 'index'})

def about(request):
    return render(request, 'portfolio/about.html', {'page_class': 'about'})

def skills(request):
    return render(request, 'portfolio/skills.html', {'page_class': 'skills'})

def projects(request):
    return render(request, 'portfolio/projects.html', {'page_class': 'projects'})

def journey(request):
    return render(request, 'portfolio/journey.html', {'page_class': 'journey'})

def contact(request):
    return render(request, 'portfolio/contact.html', {'page_class': 'contact'})