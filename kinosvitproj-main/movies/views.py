from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from .models import Movie, Review
from .forms import MovieForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from movies.models import Comment


def movie_list(request):
    query = request.GET.get('q', '')
    movies = Movie.objects.filter(title__icontains=query)
    context = {
        'movies': movies, 
        'query': query
    }
    return render(request, 'movies/movies.html', context)

def author_page(request):
    return render(request, 'movies/author.html')

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, 'movies/movie_detail.html', {'movie': movie})

@login_required(login_url='register')
def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm()
    return render(request, 'movies/movie_form.html', {'form': form, 'title': 'Додати фільм'})

@login_required(login_url='register')
def movie_edit(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm(instance=movie)
    return render(request, 'movies/movie_form.html', {'form': form})

@login_required(login_url='register')
def movie_delete(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    if request.method == "POST":
        movie.delete()
    return redirect('movie_list')

def home(request):
    return render(request, 'home.html')

def author(request):
    return render(request, 'author.html')

@login_required(login_url='register')
def profile(request):
    comments_count = Comment.objects.filter(author=request.user).count()
    
    return render(request, 'accounts/profile.html', {
        'user': request.user,
        'comments_count': comments_count 
    })

@login_required(login_url='register')
def add_review(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    if request.method == 'POST':
        rating = int(request.POST.get('rating'))
        text = request.POST.get('text', '')
        
        review, created = Review.objects.update_or_create(
            movie=movie,
            user=request.user,
            defaults={'rating': rating, 'text': text}
        )
        
        movie.update_rating()
        return redirect('movie_detail', movie_id=movie.id)
        
    return render(request, 'movies/add_review.html', {'movie': movie})

def movie_reviews(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    reviews = movie.reviews.all().order_by('-created_at')
    return render(request, 'movies/movie_reviews.html', {'movie': movie, 'reviews': reviews})