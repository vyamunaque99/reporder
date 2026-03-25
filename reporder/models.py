from django.db import models
from django.contrib.auth.models import User

class Repository(models.Model):
    url = models.URLField(unique=True)
    name = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.url

class RepositoryQueueItem(models.Model):
    repository = models.ForeignKey(Repository, on_delete=models.CASCADE, related_name='queue_items')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']
        unique_together = ('repository', 'user')

    def __str__(self):
        return f"{self.user.username} - {self.repository.url}"
