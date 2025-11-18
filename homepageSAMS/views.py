from django.shortcuts import render


def homepage_view(request):
    return render(request, 'HomePage.html')

def login_view(request):
    return render(request, 'LoginPage.html')  

def about_us_view(request):
    return render(request, 'AboutUsPage.html')

def contact_us_view(request):
    return render(request, 'ContactUsPage.html')

