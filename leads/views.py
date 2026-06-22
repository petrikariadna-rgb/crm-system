from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Lead


class LeadListView(ListView):
    model = Lead
    template_name = "leads/lead_list.html"
    context_object_name = "leads"


class LeadDetailView(DetailView):
    model = Lead
    template_name = "leads/lead_detail.html"
    context_object_name = "lead"


class LeadCreateView(CreateView):
    model = Lead
    fields = [
        "full_name",
        "phone",
        "email",
        "campaign",
        "status",
    ]
    template_name = "leads/lead_form.html"
    success_url = reverse_lazy("lead_list")


class LeadUpdateView(UpdateView):
    model = Lead
    fields = [
        "full_name",
        "phone",
        "email",
        "campaign",
        "status",
    ]
    template_name = "leads/lead_form.html"
    success_url = reverse_lazy("lead_list")


class LeadDeleteView(DeleteView):
    model = Lead
    template_name = "leads/lead_confirm_delete.html"
    success_url = reverse_lazy("lead_list")