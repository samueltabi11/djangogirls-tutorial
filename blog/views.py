from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Post


def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('-published_date')
    context = {
        'posts': posts,
        'total_posts': posts.count(),
        'blog_title': "Samuel's Awesome Blog",
        'current_year': timezone.now().year,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Calculate reading time (rough estimate)
    word_count = len(post.text.split())
    reading_time = max(1, word_count // 200)  # Assume 200 words per minute
    
    context = {
        'post': post,
        'reading_time': reading_time,
        'blog_title': "Samuel's Awesome Blog",
    }
    return render(request, 'blog/post_detail.html', context)
