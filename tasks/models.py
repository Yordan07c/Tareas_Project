from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name='Título'
    )

    description = models.TextField(
        blank=True,
        verbose_name='Descripción'
    )

    created = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de creación'
    )

    datecompleted = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Fecha de finalización'
    )

    important = models.BooleanField(
        default=False,
        verbose_name='Importante'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Usuario'
    )

    class Meta:
        verbose_name = 'Tarea'
        verbose_name_plural = 'Tareas'

    def __str__(self):
        return self.title + ' - por ' + self.user.username