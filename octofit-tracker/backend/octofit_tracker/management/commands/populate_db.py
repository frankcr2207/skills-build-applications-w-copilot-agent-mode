from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from djongo import models

from octofit_tracker import settings

from django.db import connection

# Modelos temporales para la población inicial (pueden ser reemplazados por modelos reales)
class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    class Meta:
        app_label = 'octofit_tracker'

class Activity(models.Model):
    name = models.CharField(max_length=100)
    user_email = models.CharField(max_length=100)
    team = models.CharField(max_length=100)
    class Meta:
        app_label = 'octofit_tracker'

class Leaderboard(models.Model):
    user_email = models.CharField(max_length=100)
    team = models.CharField(max_length=100)
    points = models.IntegerField()
    class Meta:
        app_label = 'octofit_tracker'

class Workout(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    class Meta:
        app_label = 'octofit_tracker'

User = get_user_model()

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Borrar datos existentes
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Crear equipos
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')

        # Crear usuarios
        users = [
            User.objects.create_user(username='spiderman', email='spiderman@marvel.com', password='test', first_name='Peter', last_name='Parker'),
            User.objects.create_user(username='ironman', email='ironman@marvel.com', password='test', first_name='Tony', last_name='Stark'),
            User.objects.create_user(username='batman', email='batman@dc.com', password='test', first_name='Bruce', last_name='Wayne'),
            User.objects.create_user(username='wonderwoman', email='wonderwoman@dc.com', password='test', first_name='Diana', last_name='Prince'),
        ]

        # Crear actividades
        Activity.objects.create(name='Correr', user_email='spiderman@marvel.com', team='Marvel')
        Activity.objects.create(name='Nadar', user_email='ironman@marvel.com', team='Marvel')
        Activity.objects.create(name='Ciclismo', user_email='batman@dc.com', team='DC')
        Activity.objects.create(name='Yoga', user_email='wonderwoman@dc.com', team='DC')

        # Crear leaderboard
        Leaderboard.objects.create(user_email='spiderman@marvel.com', team='Marvel', points=100)
        Leaderboard.objects.create(user_email='ironman@marvel.com', team='Marvel', points=80)
        Leaderboard.objects.create(user_email='batman@dc.com', team='DC', points=90)
        Leaderboard.objects.create(user_email='wonderwoman@dc.com', team='DC', points=95)

        # Crear workouts
        Workout.objects.create(name='Entrenamiento de fuerza', description='Rutina de fuerza para superhéroes')
        Workout.objects.create(name='Cardio extremo', description='Entrenamiento cardiovascular intenso')

        self.stdout.write(self.style.SUCCESS('La base de datos octofit_db ha sido poblada con datos de prueba.'))
