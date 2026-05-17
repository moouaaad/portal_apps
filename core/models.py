from django.db import models

class Shortcut(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()
    icon = models.ImageField(upload_to='app_icons/')
    # Nouveau champ pour l'image de fond (optionnel)
    background = models.ImageField(upload_to='app_bg/', null=True, blank=True)

    class Meta:
        verbose_name = "Raccourci"
        verbose_name_plural = "Mes Raccourcis"

    def __str__(self):
        return self.name