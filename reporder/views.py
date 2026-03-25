from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db import models, transaction
import json
from .models import Repository, RepositoryQueueItem

# Helper for Tech Lead role
def is_tech_lead(user):
    return user.groups.filter(name='Tech Lead').exists() or user.is_superuser

class TechLeadRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return is_tech_lead(self.request.user)

class RepositoryListView(LoginRequiredMixin, ListView):
    model = Repository
    template_name = 'reporder/repository_list.html'
    context_object_name = 'repositories'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_tech_lead'] = is_tech_lead(self.request.user)
        return context

class RepositoryDetailView(LoginRequiredMixin, DetailView):
    model = Repository
    template_name = 'reporder/repository_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        queue_items = self.object.queue_items.select_related('user').order_by('order', 'created_at')
        context['queue'] = queue_items
        context['is_in_queue'] = any(item.user == self.request.user for item in queue_items)
        context['is_tech_lead'] = is_tech_lead(self.request.user)
        return context

class RepositoryCreateView(LoginRequiredMixin, TechLeadRequiredMixin, CreateView):
    model = Repository
    fields = ['name', 'url']
    template_name = 'reporder/repository_form.html'
    success_url = reverse_lazy('reporder:repo_list')

class RepositoryUpdateView(LoginRequiredMixin, TechLeadRequiredMixin, UpdateView):
    model = Repository
    fields = ['name', 'url']
    template_name = 'reporder/repository_form.html'
    
    def get_success_url(self):
        return reverse_lazy('reporder:repo_detail', kwargs={'pk': self.object.pk})

class RepositoryDeleteView(LoginRequiredMixin, TechLeadRequiredMixin, DeleteView):
    model = Repository
    template_name = 'reporder/repository_confirm_delete.html'
    success_url = reverse_lazy('reporder:repo_list')

@login_required
@require_POST
def join_queue(request, pk):
    repository = get_object_or_404(Repository, pk=pk)
    if not RepositoryQueueItem.objects.filter(repository=repository, user=request.user).exists():
        max_order = RepositoryQueueItem.objects.filter(repository=repository).aggregate(models.Max('order'))['order__max']
        next_order = 1 if max_order is None else max_order + 1
        RepositoryQueueItem.objects.create(
            repository=repository,
            user=request.user,
            order=next_order
        )
    return redirect('reporder:repo_detail', pk=pk)

@login_required
@require_POST
def leave_queue(request, pk):
    repository = get_object_or_404(Repository, pk=pk)
    RepositoryQueueItem.objects.filter(repository=repository, user=request.user).delete()
    return redirect('reporder:repo_detail', pk=pk)

@login_required
@user_passes_test(is_tech_lead)
@require_POST
def reorder_queue(request, pk):
    repository = get_object_or_404(Repository, pk=pk)
    try:
        data = json.loads(request.body)
        order_list = data.get('order', []) # List of queue item IDs in the new order
        with transaction.atomic():
            for index, item_id in enumerate(order_list):
                RepositoryQueueItem.objects.filter(id=item_id, repository=repository).update(order=index)
        return JsonResponse({'status': 'success'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
