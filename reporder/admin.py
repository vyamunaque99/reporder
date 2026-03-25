from django.contrib import admin
from .models import Repository, RepositoryQueueItem

admin.site.register(Repository)
admin.site.register(RepositoryQueueItem)
