from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Movie

@login_required(login_url='login')
def home(request):
    trending_movies = Movie.objects.filter(category='Trending')
    top_rated_movies = Movie.objects.filter(category='Top Rated')
    new_releases = Movie.objects.filter(category='New Release')

    context = {
        'trending_movies': trending_movies,
        'top_rated_movies': top_rated_movies,
        'new_releases': new_releases,
    }
    return render(request, 'home.html', context)

@login_required(login_url='login')
def browse(request):
    movies = Movie.objects.all()
    return render(request, 'browse.html', {'movies': movies})

@login_required(login_url='login')
def details(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, 'details.html', {'movie': movie})

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if not username or not password or not confirm:
            messages.error(request, 'Please fill in all fields.')
            return render(request, 'register.html')

        if password != confirm:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'register.html')

        user = User.objects.create_user(username=username, password=password)
        messages.success(request, 'Account created successfully.')
        return redirect('login')

    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials.')

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')
