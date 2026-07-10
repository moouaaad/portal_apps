from django.db import models

class Shortcut(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()
    icon = models.ImageField(upload_to='app_icons/')

    # Background image
    background = models.ImageField(
        upload_to='app_bg/',
        null=True,
        blank=True
    )

    # Background fit
    bg_fit = models.CharField(
        max_length=20,
        default='cover'
    )

    # Background position
    bg_position = models.CharField(
        max_length=50,
        default='center center'
    )

    class Meta:
        verbose_name = "Raccourci"
        verbose_name_plural = "Mes Raccourcis"

    def __str__(self):
        return self.name