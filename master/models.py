<<<<<<< HEAD
# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from decimal import Decimal

from django.db import models


class IndustryTypes(models.Model):
    type = models.CharField(unique=True, max_length=20)
    typeid = models.IntegerField(unique=True)

    class Meta:
        managed = True
        db_table = 'Industry_types'


class ActivationDetails(models.Model):
    clientid = models.ForeignKey('PartyMaster', on_delete=models.DO_NOTHING, db_column='clientid')
    userkey = models.CharField(max_length=25)
    activationkey = models.CharField(max_length=25, blank=True, null=True)
    isactive = models.IntegerField(default=1)
    effectdate = models.DateTimeField(db_column='effectDate', blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=200, blank=True, null=True)
    pcname = models.CharField(max_length=25, blank=True, null=True)
    useractivateddate = models.DateTimeField(blank=True, null=True)
    createddate = models.DateTimeField(auto_now_add=True)
    updateddate = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'activation_Details'


class PartyMaster(models.Model):
    clientid = models.CharField(db_column='clientId', primary_key=True, max_length=20)  # Field name made lowercase.
    clientname = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    mobileno = models.CharField(max_length=35, blank=True, null=True)
    area = models.CharField(max_length=30, blank=True, null=True)
    city = models.CharField(max_length=20, blank=True, null=True)
    remarks = models.CharField(max_length=100, blank=True, null=True)
    isactive = models.IntegerField()
    messagefordeactivate = models.CharField(max_length=100, blank=True, null=True)
    notification = models.CharField(max_length=100, blank=True, null=True)
    citycode = models.CharField(db_column='cityCode', max_length=2)  # Field name made lowercase.
    areacode = models.CharField(db_column='AreaCode', max_length=3)  # Field name made lowercase.
    typecode = models.ForeignKey(IndustryTypes, models.DO_NOTHING, db_column='TypeCode')  # Field name made lowercase.
    numbercode = models.IntegerField(db_column='NumberCode')  # Field name made lowercase.
    createddate = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'party_master'


class EwayRecharge(models.Model):
    clientid = models.CharField(db_column='clientId', primary_key=True, max_length=20)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    current_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    isactive = models.IntegerField(default=1)
    subscription_months = models.IntegerField(default=12)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'eway_recharge'


class EwayRechargeHistory(models.Model):
    ewayrecharge = models.ForeignKey(EwayRecharge, on_delete=models.CASCADE)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    balance_on_expiry = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'eway_recharge_history'


class WhatsappRecharge(models.Model):
    clientid = models.CharField(db_column='clientId', primary_key=True, max_length=20)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    current_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    isactive = models.IntegerField(default=1)
    subscription_months = models.IntegerField(default=12)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'whatsapp_recharge'


class WhatsappRechargeHistory(models.Model):
    whatsapprecharge = models.ForeignKey(WhatsappRecharge, on_delete=models.CASCADE)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    balance_on_expiry = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
=======
# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from decimal import Decimal

from django.db import models


class IndustryTypes(models.Model):
    type = models.CharField(unique=True, max_length=20)
    typeid = models.IntegerField(unique=True)

    class Meta:
        managed = True
        db_table = 'Industry_types'


class ActivationDetails(models.Model):
    clientid = models.ForeignKey('PartyMaster', on_delete=models.DO_NOTHING, db_column='clientid')
    userkey = models.CharField(max_length=25)
    activationkey = models.CharField(max_length=25, blank=True, null=True)
    isactive = models.IntegerField(default=1)
    effectdate = models.DateTimeField(db_column='effectDate', blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=200, blank=True, null=True)
    pcname = models.CharField(max_length=25, blank=True, null=True)
    useractivateddate = models.DateTimeField(blank=True, null=True)
    createddate = models.DateTimeField(auto_now_add=True)
    updateddate = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'activation_Details'


class PartyMaster(models.Model):
    clientid = models.CharField(db_column='clientId', primary_key=True, max_length=20)  # Field name made lowercase.
    clientname = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    mobileno = models.CharField(max_length=35, blank=True, null=True)
    area = models.CharField(max_length=30, blank=True, null=True)
    city = models.CharField(max_length=20, blank=True, null=True)
    remarks = models.CharField(max_length=100, blank=True, null=True)
    isactive = models.IntegerField()
    messagefordeactivate = models.CharField(max_length=100, blank=True, null=True)
    notification = models.CharField(max_length=100, blank=True, null=True)
    citycode = models.CharField(db_column='cityCode', max_length=2)  # Field name made lowercase.
    areacode = models.CharField(db_column='AreaCode', max_length=3)  # Field name made lowercase.
    typecode = models.ForeignKey(IndustryTypes, models.DO_NOTHING, db_column='TypeCode')  # Field name made lowercase.
    numbercode = models.IntegerField(db_column='NumberCode')  # Field name made lowercase.
    createddate = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'party_master'


class EwayRecharge(models.Model):
    clientid = models.CharField(db_column='clientId', primary_key=True, max_length=20)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    current_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    isactive = models.IntegerField(default=1)
    subscription_months = models.IntegerField(default=12)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'eway_recharge'


class EwayRechargeHistory(models.Model):
    ewayrecharge = models.ForeignKey(EwayRecharge, on_delete=models.CASCADE)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    balance_on_expiry = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'eway_recharge_history'


class WhatsappRecharge(models.Model):
    clientid = models.CharField(db_column='clientId', primary_key=True, max_length=20)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    current_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    isactive = models.IntegerField(default=1)
    subscription_months = models.IntegerField(default=12)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'whatsapp_recharge'


class WhatsappRechargeHistory(models.Model):
    whatsapprecharge = models.ForeignKey(WhatsappRecharge, on_delete=models.CASCADE)
    original_balance = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    balance_on_expiry = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal(0.00))
    recharged_at = models.DateTimeField(blank=False, null=False)
    expires_at = models.DateTimeField(blank=False, null=False)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
        db_table = 'whatsapp_recharge_history'