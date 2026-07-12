<<<<<<< HEAD
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Q
from django.contrib.auth import logout as auth_logout
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

from django.db.models import OuterRef, Subquery

from master.api.viewsets import EwayRechargeViewset
from master.models import EwayRecharge, PartyMaster, EwayRechargeHistory, WhatsappRecharge, WhatsappRechargeHistory


def get_eway_recharge_data():
    eway_recharge_data = EwayRecharge.objects.raw(
            'SELECT eway_recharge.*, party_master.clientname FROM eway_recharge INNER JOIN party_master ON eway_recharge.clientid = party_master.clientid ORDER BY eway_recharge.current_balance ASC;')
    return eway_recharge_data

def get_whatsapp_recharge_data():
    whatsapp_recharge_data = WhatsappRecharge.objects.raw(
            'SELECT whatsapp_recharge.*, party_master.clientname FROM whatsapp_recharge INNER JOIN party_master ON whatsapp_recharge.clientid = party_master.clientid ORDER BY whatsapp_recharge.current_balance ASC;')
    return whatsapp_recharge_data

@login_required(login_url='/eway-recharge')
def home(request):
    if request.user.is_authenticated:
        return render(request, 'index.html')
    else:
        return render(request, 'login.html')


def logout(request):
    auth_logout(request)
    return render(request, 'login.html')

@login_required(login_url='/eway-recharge')
def whatsapp_recharge(request):
    if request.user.is_authenticated:
        data = get_whatsapp_recharge_data()
        return render(request, 'whatsappbill.html', {"whatsapp_data": data})
    else:
        return render(request, 'login.html')

def user_login(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            eway_data = get_eway_recharge_data()
            return render(request, 'ewaybill.html', {"eway_data": eway_data})
        else:
            return render(request, 'login.html', {'error_message': 'Incorrect username and/or password.'})
    else:
        if request.user.is_authenticated:
            eway_data = get_eway_recharge_data()
            return render(request, 'ewaybill.html', {"eway_data": eway_data})
        return render(request, 'login.html')


@login_required(login_url='/eway-recharge')
def eway_recharge_edit(request, clientid):
    eway_data = EwayRecharge.objects.raw(
        'SELECT eway_recharge.*, party_master.clientname, party_master.mobileno, party_master.address FROM eway_recharge INNER JOIN party_master ON eway_recharge.clientid = party_master.clientid and eway_recharge.clientid=%s;',
        [clientid])
    eway_history = EwayRechargeHistory.objects.filter(ewayrecharge=clientid).order_by('-created_at')

    return render(request, 'ewaybilledit.html', {"eway_data": eway_data[0], "eway_history": eway_history})


@login_required(login_url='/eway-recharge')
def eway_recharge_create(request):
    already_recharged_clients = EwayRecharge.objects.values_list('clientid')
    clients = PartyMaster.objects.exclude(clientid__in=already_recharged_clients).values('clientid', 'clientname')
    return render(request, 'ewaybillcreate.html', {"clients": clients})


@login_required(login_url='/eway-recharge')
def whatsapp_recharge_edit(request, clientid):
    whatsapp_data = WhatsappRecharge.objects.raw(
        'SELECT whatsapp_recharge.*, party_master.clientname, party_master.mobileno, party_master.address FROM whatsapp_recharge INNER JOIN party_master ON whatsapp_recharge.clientid = party_master.clientid and whatsapp_recharge.clientid=%s;',
        [clientid])
    whatsapp_history = WhatsappRechargeHistory.objects.filter(whatsapprecharge=clientid).order_by('-created_at')

    return render(request, 'whatsappbilledit.html', {"whatsapp_data": whatsapp_data[0], "whatsapp_history": whatsapp_history})


@login_required(login_url='/eway-recharge')
def whatsapp_recharge_create(request):
    already_recharged_clients = WhatsappRecharge.objects.values_list('clientid')
    clients = PartyMaster.objects.exclude(clientid__in=already_recharged_clients).values('clientid', 'clientname')
    return render(request, 'whatsappbillcreate.html', {"clients": clients})


@login_required(login_url='/eway-recharge')
def partylist(request):
    query = request.GET.get('q', 0)
    page = request.GET.get('page', 1)

    if query:
        client_list = PartyMaster.objects.filter(
            Q(clientid__icontains=query) | Q(clientname__icontains=query) |
            Q(mobileno__icontains=query) | Q(address__icontains=query)
        ).order_by('clientid')
    else:
        client_list = PartyMaster.objects.all().order_by('clientid')

    paginator = Paginator(client_list, 50)
    try:
        clients = paginator.page(page)
    except PageNotAnInteger:
        clients = paginator.page(1)
    except EmptyPage:
        clients = paginator.page(paginator.num_pages)
    return render(request, 'party.html', {"clients": clients})


@login_required(login_url='/eway-recharge')
def party_edit(request, clientid):
    # activation_detail = ActivationDetails.objects.all()
    query = request.GET.get('q', 0)
    page = request.GET.get('page', 1)

    if query:
        client_list = PartyMaster.objects.filter(
            Q(clientid__icontains=query) | Q(clientname__icontains=query) |
            Q(mobileno__icontains=query) | Q(address__icontains=query)
        ).order_by('clientid')
    else:
        client_list = PartyMaster.objects.all().order_by('clientid')

    paginator = Paginator(client_list, 50)
    try:
        clients = paginator.page(page)
    except PageNotAnInteger:
        clients = paginator.page(1)
    except EmptyPage:
        clients = paginator.page(paginator.num_pages)
    return render(request, 'party.html', {"clients": clients})
=======
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Q
from django.contrib.auth import logout as auth_logout
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

from django.db.models import OuterRef, Subquery

from master.api.viewsets import EwayRechargeViewset
from master.models import EwayRecharge, PartyMaster, EwayRechargeHistory, WhatsappRecharge, WhatsappRechargeHistory


def get_eway_recharge_data():
    eway_recharge_data = EwayRecharge.objects.raw(
            'SELECT eway_recharge.*, party_master.clientname FROM eway_recharge INNER JOIN party_master ON eway_recharge.clientid = party_master.clientid ORDER BY eway_recharge.current_balance ASC;')
    return eway_recharge_data

def get_whatsapp_recharge_data():
    whatsapp_recharge_data = WhatsappRecharge.objects.raw(
            'SELECT whatsapp_recharge.*, party_master.clientname FROM whatsapp_recharge INNER JOIN party_master ON whatsapp_recharge.clientid = party_master.clientid ORDER BY whatsapp_recharge.current_balance ASC;')
    return whatsapp_recharge_data

@login_required(login_url='/eway-recharge')
def home(request):
    if request.user.is_authenticated:
        return render(request, 'index.html')
    else:
        return render(request, 'login.html')


def logout(request):
    auth_logout(request)
    return render(request, 'login.html')

@login_required(login_url='/eway-recharge')
def whatsapp_recharge(request):
    if request.user.is_authenticated:
        data = get_whatsapp_recharge_data()
        return render(request, 'whatsappbill.html', {"whatsapp_data": data})
    else:
        return render(request, 'login.html')

def user_login(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            eway_data = get_eway_recharge_data()
            return render(request, 'ewaybill.html', {"eway_data": eway_data})
        else:
            return render(request, 'login.html', {'error_message': 'Incorrect username and/or password.'})
    else:
        if request.user.is_authenticated:
            eway_data = get_eway_recharge_data()
            return render(request, 'ewaybill.html', {"eway_data": eway_data})
        return render(request, 'login.html')


@login_required(login_url='/eway-recharge')
def eway_recharge_edit(request, clientid):
    eway_data = EwayRecharge.objects.raw(
        'SELECT eway_recharge.*, party_master.clientname, party_master.mobileno, party_master.address FROM eway_recharge INNER JOIN party_master ON eway_recharge.clientid = party_master.clientid and eway_recharge.clientid=%s;',
        [clientid])
    eway_history = EwayRechargeHistory.objects.filter(ewayrecharge=clientid).order_by('-created_at')

    return render(request, 'ewaybilledit.html', {"eway_data": eway_data[0], "eway_history": eway_history})


@login_required(login_url='/eway-recharge')
def eway_recharge_create(request):
    already_recharged_clients = EwayRecharge.objects.values_list('clientid')
    clients = PartyMaster.objects.exclude(clientid__in=already_recharged_clients).values('clientid', 'clientname')
    return render(request, 'ewaybillcreate.html', {"clients": clients})


@login_required(login_url='/eway-recharge')
def whatsapp_recharge_edit(request, clientid):
    whatsapp_data = WhatsappRecharge.objects.raw(
        'SELECT whatsapp_recharge.*, party_master.clientname, party_master.mobileno, party_master.address FROM whatsapp_recharge INNER JOIN party_master ON whatsapp_recharge.clientid = party_master.clientid and whatsapp_recharge.clientid=%s;',
        [clientid])
    whatsapp_history = WhatsappRechargeHistory.objects.filter(whatsapprecharge=clientid).order_by('-created_at')

    return render(request, 'whatsappbilledit.html', {"whatsapp_data": whatsapp_data[0], "whatsapp_history": whatsapp_history})


@login_required(login_url='/eway-recharge')
def whatsapp_recharge_create(request):
    already_recharged_clients = WhatsappRecharge.objects.values_list('clientid')
    clients = PartyMaster.objects.exclude(clientid__in=already_recharged_clients).values('clientid', 'clientname')
    return render(request, 'whatsappbillcreate.html', {"clients": clients})


@login_required(login_url='/eway-recharge')
def partylist(request):
    query = request.GET.get('q', 0)
    page = request.GET.get('page', 1)

    if query:
        client_list = PartyMaster.objects.filter(
            Q(clientid__icontains=query) | Q(clientname__icontains=query) |
            Q(mobileno__icontains=query) | Q(address__icontains=query)
        ).order_by('clientid')
    else:
        client_list = PartyMaster.objects.all().order_by('clientid')

    paginator = Paginator(client_list, 50)
    try:
        clients = paginator.page(page)
    except PageNotAnInteger:
        clients = paginator.page(1)
    except EmptyPage:
        clients = paginator.page(paginator.num_pages)
    return render(request, 'party.html', {"clients": clients})


@login_required(login_url='/eway-recharge')
def party_edit(request, clientid):
    # activation_detail = ActivationDetails.objects.all()
    query = request.GET.get('q', 0)
    page = request.GET.get('page', 1)

    if query:
        client_list = PartyMaster.objects.filter(
            Q(clientid__icontains=query) | Q(clientname__icontains=query) |
            Q(mobileno__icontains=query) | Q(address__icontains=query)
        ).order_by('clientid')
    else:
        client_list = PartyMaster.objects.all().order_by('clientid')

    paginator = Paginator(client_list, 50)
    try:
        clients = paginator.page(page)
    except PageNotAnInteger:
        clients = paginator.page(1)
    except EmptyPage:
        clients = paginator.page(paginator.num_pages)
    return render(request, 'party.html', {"clients": clients})
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
