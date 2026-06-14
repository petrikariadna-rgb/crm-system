from django.urls import reverse_lazy
from leads.models import Lead
from django.shortcuts import get_object_or_404, redirect
from leads.models import Lead
from .models import Client

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Client


class ClientListView(ListView):
    model = Client
    template_name = 'clients/client_list.html'
    context_object_name = 'clients'


class ClientDetailView(DetailView):
    model = Client
    template_name = 'clients/client_detail.html'
    context_object_name = 'client'


class ClientCreateView(CreateView):
    model = Client
    fields = ['lead', 'contract']
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('client_list')

    def get_initial(self):
        initial = super().get_initial()

        lead_id = self.kwargs.get('lead_id')

        if lead_id:
            initial['lead'] = Lead.objects.get(pk=lead_id)

        return initial


class ClientUpdateView(UpdateView):
    model = Client
    fields = ['lead', 'contract']
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('client_list')


class ClientDeleteView(DeleteView):
    model = Client
    template_name = 'clients/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')


def convert_lead_to_client(request, lead_id):
    lead = get_object_or_404(Lead, pk=lead_id)


    if Client.objects.filter(lead=lead).exists():
        return redirect('client_list')


    contract = lead.campaign.service.contract_set.first() if lead.campaign else None

    Client.objects.create(
        lead=lead,
        contract=contract
    )

    return redirect('client_list')