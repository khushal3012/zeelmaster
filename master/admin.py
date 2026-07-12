<<<<<<< HEAD
from datetime import datetime

from dateutil.relativedelta import relativedelta
from django.contrib import admin

from master.models import *


class Recharge(admin.ModelAdmin):
    # fields = ('clientid', 'original_balance', 'current_balance', 'expires_at')
    list_display = ('clientid', 'original_balance', 'current_balance', 'expires_at', 'subscription_months')
    # list_editable = ('original_balance', 'subscription_months')
    search_fields = ('clientid',)
    ordering = ('clientid', 'expires_at')
    model = EwayRecharge

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ['clientid', 'current_balance', 'expires_at', 'recharged_at', 'isactive']
        else:
            return []

    def save_model(self, request, obj, form, change):
        date_after_month = datetime.now() + relativedelta(months=obj.subscription_months)
        obj.recharged_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        obj.current_balance = obj.original_balance + obj.current_balance
        obj.expires_at = date_after_month.strftime('%Y-%m-%d %H:%M:%S')
        super().save_model(request, obj, form, change)

        ewayRechargeHistoryObj = EwayRechargeHistory.objects.create(
            ewayrecharge=obj,
            original_balance=obj.original_balance,
            recharged_at=obj.recharged_at,
            expires_at=obj.expires_at,
            note='Recharge done on ' + obj.recharged_at
        )


class RechargeHistory(admin.ModelAdmin):
    list_display = ('ewayrecharge', 'original_balance', 'balance_on_expiry', 'expires_at', 'recharged_at', 'note')

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ['ewayrecharge', 'original_balance', 'balance_on_expiry', 'expires_at', 'recharged_at', 'note']
        else:
            return []

    model = EwayRechargeHistory


class Party(admin.ModelAdmin):
    list_display = ('clientid', 'clientname', 'mobileno')
    model = PartyMaster


admin.site.register(EwayRecharge, Recharge)
admin.site.register(EwayRechargeHistory, RechargeHistory)
admin.site.register(PartyMaster, Party)
=======
from datetime import datetime

from dateutil.relativedelta import relativedelta
from django.contrib import admin

from master.models import *


class Recharge(admin.ModelAdmin):
    # fields = ('clientid', 'original_balance', 'current_balance', 'expires_at')
    list_display = ('clientid', 'original_balance', 'current_balance', 'expires_at', 'subscription_months')
    # list_editable = ('original_balance', 'subscription_months')
    search_fields = ('clientid',)
    ordering = ('clientid', 'expires_at')
    model = EwayRecharge

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ['clientid', 'current_balance', 'expires_at', 'recharged_at', 'isactive']
        else:
            return []

    def save_model(self, request, obj, form, change):
        date_after_month = datetime.now() + relativedelta(months=obj.subscription_months)
        obj.recharged_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        obj.current_balance = obj.original_balance + obj.current_balance
        obj.expires_at = date_after_month.strftime('%Y-%m-%d %H:%M:%S')
        super().save_model(request, obj, form, change)

        ewayRechargeHistoryObj = EwayRechargeHistory.objects.create(
            ewayrecharge=obj,
            original_balance=obj.original_balance,
            recharged_at=obj.recharged_at,
            expires_at=obj.expires_at,
            note='Recharge done on ' + obj.recharged_at
        )


class RechargeHistory(admin.ModelAdmin):
    list_display = ('ewayrecharge', 'original_balance', 'balance_on_expiry', 'expires_at', 'recharged_at', 'note')

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ['ewayrecharge', 'original_balance', 'balance_on_expiry', 'expires_at', 'recharged_at', 'note']
        else:
            return []

    model = EwayRechargeHistory


class Party(admin.ModelAdmin):
    list_display = ('clientid', 'clientname', 'mobileno')
    model = PartyMaster


admin.site.register(EwayRecharge, Recharge)
admin.site.register(EwayRechargeHistory, RechargeHistory)
admin.site.register(PartyMaster, Party)
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
