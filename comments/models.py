from django.db import models
from tasks.models import Task
from accounts.models import User

class Comment(models.Model):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    text = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )
