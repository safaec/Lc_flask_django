from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at', 'author')
    search_fields = ('title', 'content', 'author__username')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

# Ce fichier configure l'interface d'administration Django pour le modèle `Post` de votre application blog.

## Analyse ligne par ligne

# **Ligne 1** : `from django.contrib import admin`
# - Importe le module `admin` de Django qui fournit les fonctionnalités d'administration

# **Ligne 2** : `from .models import Post`
# - Importe le modèle `Post` depuis le fichier `models.py` du même package (blog)

# **Lignes 4-11** : Configuration de l'interface d'administration
# - `@admin.register(Post)` : Décorateur qui enregistre le modèle `Post` dans l'interface d'administration
# - `class PostAdmin(admin.ModelAdmin)` : Classe qui personnalise l'affichage et le comportement de l'interface d'administration pour le modèle `Post`

# ## Options de configuration

# **`list_display`** (ligne 6) : 
# - Définit les colonnes affichées dans la liste des posts
# - Affiche : titre, auteur, date de création, date de mise à jour

# **`list_filter`** (ligne 7) :
# - Ajoute des filtres sur le côté droit de l'interface
# - Permet de filtrer par : date de création, date de mise à jour, auteur

# **`search_fields`** (ligne 8) :
# - Active la recherche dans l'interface d'administration
# - Recherche dans : titre, contenu, nom d'utilisateur de l'auteur
# - `author__username` utilise la relation ForeignKey pour chercher dans le champ username du modèle User

# **`readonly_fields`** (ligne 9) :
# - Rend certains champs non modifiables dans l'interface
# - Les dates de création et mise à jour sont en lecture seule

# **`ordering`** (ligne 10) :
# - Définit l'ordre d'affichage par défaut
# - `-created_at` : tri par date de création décroissante (plus récents en premier)

## Résultat
# Grâce à cette configuration, l'interface d'administration Django affichera une liste de posts avec des fonctionnalités de recherche, de filtrage et de tri, tout en protégeant les champs de date contre les modifications accidentelles.