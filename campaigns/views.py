from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Count, Sum
from .models import Campaign
from django.views.generic import ListView


class CampaignStatsView(ListView):
    model = Campaign
    template_name = "campaigns/campaign_stats.html"
    context_object_name = "campaigns"

    def get_queryset(self):
        return Campaign.objects.annotate(
            leads_count=Count("leads"),
            clients_count=Count("leads__client"),
            revenue=Sum("leads__client__contract__amount"),
        )


class CampaignListView(ListView):
    model = Campaign
    template_name = 'campaigns/campaign_list.html'
    context_object_name = 'campaigns'


class CampaignDetailView(DetailView):
    model = Campaign
    template_name = 'campaigns/campaign_detail.html'
    context_object_name = 'campaign'


class CampaignCreateView(CreateView):
    model = Campaign
    fields = ['name', 'service', 'channel', 'budget']
    template_name = 'campaigns/campaign_form.html'
    success_url = reverse_lazy('campaign_list')


class CampaignUpdateView(UpdateView):
    model = Campaign
    fields = ['name', 'service', 'channel', 'budget']
    template_name = 'campaigns/campaign_form.html'
    success_url = reverse_lazy('campaign_list')


class CampaignDeleteView(DeleteView):
    model = Campaign
    template_name = 'campaigns/campaign_confirm_delete.html'
    success_url = reverse_lazy('campaign_list')