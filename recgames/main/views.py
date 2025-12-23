from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
import json
from .models import Game, Collection, Feedback, Tag
from .forms import FeedbackForm 

def home(request):
    latest_games = Game.objects.all().order_by('-created_at')[:8]
    popular_collections = Collection.objects.filter(is_public=True).order_by('-likes_count')[:6]
    
    context = {
        'title': 'Главная страница',
        'latest_games': latest_games,
        'popular_collections': popular_collections
    }
    return render(request, 'main/home.html', context)

def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    context = {
        'title': game.title,
        'game': game
    }
    return render(request, 'main/game_detail.html', context)

def recommendations(request):
    all_tags = Tag.objects.all().order_by('name')
    
    context = {
        'title': 'Рекомендации',
        'all_tags': all_tags,
    }
    return render(request, 'main/recommendations.html', context)

def get_recommendations(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            include_tags_names = data.get('include_tags', [])
            exclude_tags_names = data.get('exclude_tags', [])
            
            include_tags = Tag.objects.filter(name__in=include_tags_names)
            exclude_tags = Tag.objects.filter(name__in=exclude_tags_names)
            
            games = Game.objects.all()
            
            if include_tags:
                for tag in include_tags:
                    games = games.filter(tags=tag)
            
            if exclude_tags:
                games = games.exclude(tags__in=exclude_tags)

            games = games.distinct()
            games = games.order_by('-rating')
            recommended_games = []
            for game in games:
                recommended_games.append({
                    'id': game.id,
                    'title': game.title,
                    'genres': game.get_genre_display(),
                    'release_year': game.release_year,
                    'rating': float(game.rating),
                    'price': int(game.price),
                    'game_image': game.game_image,
                    'developer': game.developer,
                    'tags': [tag.name for tag in game.tags.all()]
                })
            
            return JsonResponse({
                'success': True,
                'games': recommended_games,
                'count': len(recommended_games)
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Только POST запросы'
    })

def search(request):
    query = request.GET.get('q', '').strip()
    games = []
    results_count = 0
    
    if query:
        games = list(Game.objects.filter(title__icontains=query).order_by('-rating')[:50])
        results_count = len(games)
    
    context = {
        'title': 'Поиск игр',
        'games': games,
        'query': query,
        'results_count': results_count
    }
    return render(request, 'main/search.html', context)

def favorites(request):
    context = {'title': 'Избранное'}
    return render(request, 'main/favorites.html', context)

def collections(request):
    context = {'title': 'Мои подборки'}
    return render(request, 'main/collections.html', context)

def profile(request):
    context = {'title': 'Профиль'}
    return render(request, 'main/profile.html', context)

def about(request):
    context = {
        'title': 'О нас',
    }
    return render(request, 'main/about.html', context)

def contact(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save() 
            messages.success(request, 'Ваше сообщение успешно отправлено! Мы ответим вам в ближайшее время.')
            return redirect('contact') 
    else:
        form = FeedbackForm()
    
    context = {
        'title': 'Обратная связь',
        'form': form
    }
    return render(request, 'main/contact.html', context)

def feedback_list(request):
    if not request.user.is_staff:
        return redirect('home')
    
    feedbacks = Feedback.objects.all()
    context = {
        'title': 'Сообщения обратной связи',
        'feedbacks': feedbacks
    }
    return render(request, 'main/feedback_list.html', context)