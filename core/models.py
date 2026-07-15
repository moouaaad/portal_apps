from django.db import models

class Shortcut(models.Model):
    name = models.CharField(max_length=100, blank=True)
    url = models.URLField(blank=True)
    icon = models.ImageField(
        upload_to='app_icons/',
        null=True,
        blank=True
    )

    # Background image
    background = models.ImageField(
        upload_to='app_bg/',
        null=True,
        blank=True
    )

    # Background fit
    bg_fit = models.CharField(
        max_length=20,
        default='cover',
        blank=True
    )

    # Background position
    bg_position = models.CharField(
        max_length=50,
        default='center center',
        blank=True
    )

    class Meta:
        verbose_name = "Raccourci"
        verbose_name_plural = "Mes Raccourcis"

    def __str__(self):
        return self.name
