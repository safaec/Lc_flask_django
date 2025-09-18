from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('posts/', views.post_list_view, name='post_list'),
    path('search/', views.search_view, name='search'),
    path('post/<int:pk>/', views.post_detail_view, name='post_detail'),
    path('create/', views.post_create_view, name='post_create'),
    path('edit/<int:pk>/', views.post_update_view, name='post_update'),
    path('delete/<int:pk>/', views.post_delete_view, name='post_delete'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
]

# EXPLICATION DES PATTERNS :
# - '' : URL racine (page d'accueil)
# - 'about/' : Page à propos
# - 'contact/' : Page de contact
# - app_name = 'blog' : Espace de noms pour éviter les conflits d'URLs

#'about/' : L'URL relative qui sera accessible via http://votre-site.com/about/
# views.about_view : La fonction de vue qui sera exécutée quand quelqu'un visite cette URL
# ame='about' : Un nom unique pour cette URL (utile pour les redirections et les liens dans les templates)
