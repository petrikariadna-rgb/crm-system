from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Service
from django.contrib.auth.mixins import PermissionRequiredMixin


class ServiceListView(
    PermissionRequiredMixin,
    ListView
):
    model = Service
    permission_required = 'services.view_service'
    template_name = 'services/service_list.html'
    context_object_name = 'services'


class ServiceDetailView(
    PermissionRequiredMixin,
    DetailView
):
    permission_required = 'services.view_service'
    model = Service
    template_name = 'services/service_detail.html'
    context_object_name = 'service'


class ServiceCreateView(
    PermissionRequiredMixin,
    CreateView
):
    permission_required = 'services.add_service'
    model = Service
    fields = ['name', 'description', 'price']
    template_name = 'services/service_form.html'
    success_url = reverse_lazy('service_list')


class ServiceUpdateView(
    PermissionRequiredMixin,
    UpdateView
):
    permission_required = 'services.change_service'
    model = Service
    fields = ['name', 'description', 'price']
    template_name = 'services/service_form.html'
    success_url = reverse_lazy('service_list')


class ServiceDeleteView(
    PermissionRequiredMixin,
    DeleteView
):
    permission_required = 'services.delete_service'
    model = Service
    template_name = 'services/service_confirm_delete.html'
    success_url = reverse_lazy('service_list')