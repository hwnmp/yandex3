from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Post, Category


def index(request):
    """Главная страница: выводит 5 последних опубликованных постов."""
    template = 'blog/index.html'
    now = timezone.now()
    
    posts = Post.objects.filter(
        is_published=True,
        pub_date__lte=now,
        category__is_published=True
    ).select_related('category', 'location', 'author').order_by('-pub_date')[:5]
    
    context = {
        'posts': posts,
    }
    return render(request, template, context)


def post_detail(request, post_id):
    """Страница отдельного поста."""
    template = 'blog/detail.html'
    now = timezone.now()
    
    post = get_object_or_404(
        Post.objects.select_related('category', 'location', 'author'),
        pk=post_id,
        is_published=True,
        pub_date__lte=now,
        category__is_published=True
    )
    
    context = {
        'post': post,
    }
    return render(request, template, context)


def category_posts(request, category_slug):
    """Страница категории: выводит все опубликованные посты категории."""
    template = 'blog/category.html'
    now = timezone.now()
    
    # Сначала проверяем, что категория существует и опубликована
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    
    # Затем получаем все опубликованные посты этой категории
    posts = Post.objects.filter(
        category=category,
        is_published=True,
        pub_date__lte=now
    ).select_related('category', 'location', 'author').order_by('-pub_date')
    
    context = {
        'category': category,
        'posts': posts,
    }
    return render(request, template, context)