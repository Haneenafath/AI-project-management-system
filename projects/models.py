from django.db import models
from teams.models import Team


class Project(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()

    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE
    )

    start_date = models.DateField()
    end_date = models.DateField()

    status = models.CharField(
        max_length=50,
        default='Planning'
    )

    def __str__(self):
        return self.title


class Sprint(models.Model):

    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    order = models.IntegerField(default=1)

    def __str__(self):
        return self.title