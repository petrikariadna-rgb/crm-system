from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Contract


class ContractListView(ListView):
    model = Contract
    template_name = 'contracts/contract_list.html'
    context_object_name = 'contracts'


class ContractDetailView(DetailView):
    model = Contract
    template_name = 'contracts/contract_detail.html'
    context_object_name = 'contract'


class ContractCreateView(CreateView):
    model = Contract
    fields = [
        'name',
        'service',
        'document',
        'sign_date',
        'duration_months',
        'amount',
    ]
    template_name = 'contracts/contract_form.html'
    success_url = reverse_lazy('contract_list')


class ContractUpdateView(UpdateView):
    model = Contract
    fields = [
        'name',
        'service',
        'document',
        'sign_date',
        'duration_months',
        'amount',
    ]
    template_name = 'contracts/contract_form.html'
    success_url = reverse_lazy('contract_list')


class ContractDeleteView(DeleteView):
    model = Contract
    template_name = 'contracts/contract_confirm_delete.html'
    success_url = reverse_lazy('contract_list')