from django.db import models
from django.db import models
from accounts.models import User

class Team(models.Model):

    name = models.CharField(max_length=100)

    members = models.ManyToManyField(User)

    created_at = models.DateTimeField(auto_now_add=True)
