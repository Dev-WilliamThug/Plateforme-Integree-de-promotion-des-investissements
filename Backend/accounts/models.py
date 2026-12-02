
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        INVESTISSEUR = 'investisseur', 'Investisseur'
        GESTIONNAIRE = 'gestionnaire', 'Gestionnaire'
        EDITEUR = 'editeur', 'Éditeur'
        ADMINISTRATEUR = 'administrateur', 'Administrateur'
        RESPONSABLE = 'responsable', 'Responsable'

    role = models.CharField(
        max_length=30,
        choices=Role.choices,
        default=Role.INVESTISSEUR
    )

    telephone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    organisation = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(auto_now_add=True)

    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'
        ordering = ['-date_creation']

    def __str__(self):
        return f"{self.username} ({self.role})"
