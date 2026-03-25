from django.urls import path
from . import views

app_name = 'reporder'
urlpatterns = [
    path('', views.RepositoryListView.as_view(), name='repo_list'),
    path('repo/new/', views.RepositoryCreateView.as_view(), name='repo_create'),
    path('repo/<int:pk>/', views.RepositoryDetailView.as_view(), name='repo_detail'),
    path('repo/<int:pk>/edit/', views.RepositoryUpdateView.as_view(), name='repo_update'),
    path('repo/<int:pk>/delete/', views.RepositoryDeleteView.as_view(), name='repo_delete'),
    
    path('repo/<int:pk>/join/', views.join_queue, name='repo_join'),
    path('repo/<int:pk>/leave/', views.leave_queue, name='repo_leave'),
    path('repo/<int:pk>/reorder/', views.reorder_queue, name='repo_reorder'),
]
