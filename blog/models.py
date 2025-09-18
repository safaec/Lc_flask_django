from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Titre")
    content = models.TextField(verbose_name="Contenu")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Auteur")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de modification")
    
    class Meta:
# Django utilise ces métadonnées pour optimiser les requêtes
# Django le cherche spécifiquement - c'est le nom que Django reconnaît
# Lisibilité - tous les développeurs Django comprennent immédiatement
        ordering = ['-created_at']
        verbose_name = "Article"
        verbose_name_plural = "Articles"
    
    def __str__(self):
        return self.title
#La méthode __str__ est une méthode spéciale en Python (appelée "magic method" ou "dunder method" 
# à cause des doubles underscores). Elle définit comment un objet doit être représenté sous forme de chaîne de caractères.
# Interface d'administration Django : Dans l'admin Django, au lieu de voir quelque chose comme <Post object (1)>, vous verrez le titre de l'article.
# Débogage : Quand vous faites print(post) ou str(post), vous obtenez le titre au lieu d'une représentation technique.

# EXPLICATION DES CHAMPS :
# - CharField : Champ texte court (max 200 caractères)
# - TextField : Champ texte long (illimité)
# - ForeignKey : Relation avec un autre modèle (User)
# - DateTimeField : Champ date/heure
# - auto_now_add=True : Date automatique à la création
# - auto_now=True : Date automatique à chaque modification
