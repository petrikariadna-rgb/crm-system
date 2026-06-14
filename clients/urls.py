from django.urls import path
from .views import *

urlpatterns = [
    path('', ClientListView.as_view(), name='client_list'),
    path('create/', ClientCreateView.as_view(), name='client_create'),
    path('<int:pk>/', ClientDetailView.as_view(), name='client_detail'),
    path('<int:pk>/edit/', ClientUpdateView.as_view(), name='client_update'),
    path('<int:pk>/delete/', ClientDeleteView.as_view(), name='client_delete'),
    path(
        'create/<int:lead_id>/',
        ClientCreateView.as_view(),
        name='client_create_from_lead'
    ),
    path(
        'convert/<int:lead_id>/',
        convert_lead_to_client,
        name='convert_lead_to_client'
    ),
]