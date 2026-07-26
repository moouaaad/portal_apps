from django.contrib import admin
from django.contrib.admin.actions import delete_selected
from django import forms
from django.contrib.auth.models import Group, User # On importe les modèles par défaut
from django.urls import reverse
from django.utils.html import format_html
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
class ShortcutAdminForm(forms.ModelForm):
    bg_fit = forms.ChoiceField(
        label="Bg fit",
        choices=(
            ('cover', 'Remplir'),
            ('contain', 'Afficher complet'),
        ),
        widget=forms.RadioSelect,
        initial='cover',
    )
    bg_position = forms.ChoiceField(
        label="Bg position",
        choices=(
            ('center center', 'Centre'),
            ('top center', 'Haut'),
            ('bottom center', 'Bas'),
            ('left center', 'Gauche'),
            ('right center', 'Droite'),
        ),
        widget=forms.RadioSelect,
        initial='center center',
    )

    class Meta:
        model = Shortcut
        fields = '__all__'


@admin.register(Shortcut)
class ShortcutAdmin(admin.ModelAdmin):
    form = ShortcutAdminForm
    actions = ('delete_selected_shortcuts',)

    # Colonnes visibles dans la liste
    list_display = ('name', 'url', 'delete_button') 
    
    # Barre de recherche pour trouver une app rapidement
    search_fields = ('name',)
    
    # On rend l'interface plus compacte
    list_per_page = 20

    @admin.action(description="Supprimer les raccourcis selectionnes")
    def delete_selected_shortcuts(self, request, queryset):
        return delete_selected(self, request, queryset)

    @admin.display(description="Supprimer")
    def delete_button(self, obj):
        url = reverse('admin:core_shortcut_delete', args=[obj.pk])
        return format_html(
            '<a class="button" href="{}" style="background:#ba2121;color:#fff;border-color:#8f1919;">Supprimer</a>',
            url,
        )
