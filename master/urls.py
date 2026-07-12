<<<<<<< HEAD
from django.urls import path

from . import views

app_name = 'master'  # So we can use it like: {% url 'master:user_login' %} on our template.
urlpatterns = [
    path('party/<clientid>/edit', views.party_edit, name='party_edit'),
    path('party', views.partylist, name='party'),

    path('eway-recharge/<clientid>/edit', views.eway_recharge_edit, name='eway_Recharge_edit'),
    path('eway-recharge/create', views.eway_recharge_create, name='eway_Recharge_create'),
    path('eway-recharge', views.user_login, name='user_login'),

    path('whatsapp-recharge/<clientid>/edit', views.whatsapp_recharge_edit, name='whatsapp_Recharge_edit'),
    path('whatsapp-recharge/create', views.whatsapp_recharge_create, name='whatsapp_Recharge_create'),
    path('whatsapp-recharge', views.whatsapp_recharge, name='whatsapp_recharge'),

    path('logout', views.logout, name='logout'),
    path('', views.home, name='home'),
]
=======
from django.urls import path

from . import views

app_name = 'master'  # So we can use it like: {% url 'master:user_login' %} on our template.
urlpatterns = [
    path('party/<clientid>/edit', views.party_edit, name='party_edit'),
    path('party', views.partylist, name='party'),

    path('eway-recharge/<clientid>/edit', views.eway_recharge_edit, name='eway_Recharge_edit'),
    path('eway-recharge/create', views.eway_recharge_create, name='eway_Recharge_create'),
    path('eway-recharge', views.user_login, name='user_login'),

    path('whatsapp-recharge/<clientid>/edit', views.whatsapp_recharge_edit, name='whatsapp_Recharge_edit'),
    path('whatsapp-recharge/create', views.whatsapp_recharge_create, name='whatsapp_Recharge_create'),
    path('whatsapp-recharge', views.whatsapp_recharge, name='whatsapp_recharge'),

    path('logout', views.logout, name='logout'),
    path('', views.home, name='home'),
]
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
