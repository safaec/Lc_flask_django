from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post
from .forms import PostForm

def home_view(request):
    posts = Post.objects.all()[:5]  # Derniers 5 articles
    return render(request, 'blog/home.html', {'posts': posts})

def about_view(request):
    return render(request, 'blog/about.html')

def contact_view(request):
    return render(request, 'blog/contact.html')

def post_list_view(request):
    posts = Post.objects.all()  # Tous les articles
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

@login_required
def post_create_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Votre article a été créé avec succès !')
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Créer un article'})

@login_required
def post_update_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, 'Vous ne pouvez modifier que vos propres articles.')
        return redirect('blog:post_detail', pk=pk)
    
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre article a été mis à jour !')
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Modifier l\'article'})

@login_required
def post_delete_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, 'Vous ne pouvez supprimer que vos propres articles.')
        return redirect('blog:post_detail', pk=pk)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'L\'article a été supprimé.')
        return redirect('blog:post_list')
    
    return render(request, 'blog/post_confirm_delete.html', {'post': post})

def search_view(request):
    """
    Vue dédiée à la recherche d'articles
    """
    query = request.GET.get('query', '').strip()
    posts = Post.objects.none()  # QuerySet vide par défaut
    
    if query:
        posts = Post.objects.filter(title__icontains=query)
    
    context = {
        'posts': posts,
        'query': query,
        'results_count': posts.count()
    }
    
    return render(request, 'blog/search_results.html', context)

