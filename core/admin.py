from django.contrib import admin
from django.contrib.auth.models import Group, User # On importe les modèles par défaut
from .models import Shortcut

# --- CONFIGURATION DE L'INTERFACE ---

# 1. On change les titres pour que ce soit plus professionnel
admin.site.site_header = "Admin"
admin.site.site_title = "Portail RH"
admin.site.index_title = "Bienvenue, gérez vos raccourcis ici"

# 2. On retire "Groups" et "Users" pour simplifier l'affichage
admin.site.unregister(Group)
admin.site.unregister(User)

# 3. On personnalise l'affichage des raccourcis
@admin.register(Shortcut)
class ShortcutAdmin(admin.ModelAdmin):
    # Colonnes visibles dans la liste
    list_display = ('name', 'url') 
    
    # Barre de recherche pour trouver une app rapidement
    search_fields = ('name',)
    
    # On rend l'interface plus compacte
    list_per_page = 20