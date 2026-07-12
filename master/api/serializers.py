<<<<<<< HEAD
from datetime import datetime

from dateutil.relativedelta import relativedelta
from rest_framework import serializers

from master.models import IndustryTypes, PartyMaster, ActivationDetails, EwayRecharge, EwayRechargeHistory, \
    WhatsappRecharge, WhatsappRechargeHistory


class IndustryTypesSerializer(serializers.ModelSerializer):
    class Meta:
        model = IndustryTypes
        fields = '__all__'


class PartySerializer(serializers.ModelSerializer):
    class Meta:
        model = PartyMaster
        fields = '__all__'


class ActivationDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivationDetails
        fields = '__all__'


class EwayRechargeSerializer(serializers.ModelSerializer):
    clientid = serializers.CharField(max_length=20)
    original_balance = serializers.DecimalField(max_digits=25, decimal_places=2)
    current_balance = serializers.DecimalField(max_digits=25, decimal_places=2, required=False)
    recharged_at = serializers.DateTimeField(required=False)
    expires_at = serializers.DateTimeField(required=False)
    subscription_months = serializers.IntegerField(required=False)

    def validate_clientid(self, obj):
        id = obj
        if id and not PartyMaster.objects.filter(clientid=id).exists():
            raise serializers.ValidationError("Client not found!")
        if self.context['request'].method == 'POST':
            if id and EwayRecharge.objects.filter(clientid=id).exists():
                raise serializers.ValidationError("Client already exists!")
        return id

    def create(self, validated_data):
        months = validated_data.get('subscription_months', 12)
        date_after_month = datetime.now() + relativedelta(months=months)
        ewayRechargeObj = EwayRecharge.objects.create(
            clientid=validated_data.get('clientid'),
            original_balance=validated_data.get('original_balance'),
            current_balance=validated_data.get('original_balance'),
            recharged_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            expires_at=date_after_month.strftime('%Y-%m-%d %H:%M:%S'),
            subscription_months=months
        )

        ewayRechargeHistoryObj = EwayRechargeHistory.objects.create(
            ewayrecharge=ewayRechargeObj,
            original_balance=ewayRechargeObj.original_balance,
            recharged_at=ewayRechargeObj.recharged_at,
            expires_at=ewayRechargeObj.expires_at,
            note='Initial recharge done on '+ewayRechargeObj.recharged_at
        )

        return ewayRechargeObj

    def update(self, instance, validated_data):
        months = validated_data.get('subscription_months', instance.subscription_months)
        date_after_month = datetime.now() + relativedelta(months=months)
        expire = instance.expires_at.strftime("%Y-%m-%d %H:%M:%S")
        current = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_balance = instance.current_balance + validated_data.get('original_balance', 0)

        original_balance = validated_data.get('original_balance', 0)
        current_balance = validated_data.get('original_balance', 0) if (current > expire) else new_balance
        recharged_at = validated_data.get('recharged_at', datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        expires_at = date_after_month.strftime('%Y-%m-%d %H:%M:%S')

        instance.original_balance = original_balance
        instance.current_balance = current_balance
        instance.recharged_at = recharged_at
        instance.expires_at = expires_at
        instance.isactive = True
        instance.subscription_months = months
        instance.save()

        ewayRechargeHistoryObj = EwayRechargeHistory.objects.create(
            ewayrecharge=instance,
            original_balance=instance.original_balance,
            recharged_at=instance.recharged_at,
            expires_at=instance.expires_at,
            note='Recharge done on '+instance.recharged_at
        )

        return instance

    class Meta:
        model = EwayRecharge
        fields = '__all__'

class WhatsappRechargeSerializer(serializers.ModelSerializer):
    clientid = serializers.CharField(max_length=20)
    original_balance = serializers.DecimalField(max_digits=25, decimal_places=2)
    current_balance = serializers.DecimalField(max_digits=25, decimal_places=2, required=False)
    recharged_at = serializers.DateTimeField(required=False)
    expires_at = serializers.DateTimeField(required=False)
    subscription_months = serializers.IntegerField(required=False)

    def validate_clientid(self, obj):
        id = obj
        if id and not PartyMaster.objects.filter(clientid=id).exists():
            raise serializers.ValidationError("Client not found!")
        if self.context['request'].method == 'POST':
            if id and WhatsappRecharge.objects.filter(clientid=id).exists():
                raise serializers.ValidationError("Client already exists!")
        return id

    def create(self, validated_data):
        months = validated_data.get('subscription_months', 12)
        date_after_month = datetime.now() + relativedelta(months=months)
        whatsappRechargeObj = WhatsappRecharge.objects.create(
            clientid=validated_data.get('clientid'),
            original_balance=validated_data.get('original_balance'),
            current_balance=validated_data.get('original_balance'),
            recharged_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            expires_at=date_after_month.strftime('%Y-%m-%d %H:%M:%S'),
            subscription_months=months
        )

        whatsappRechargeHistoryObj = WhatsappRechargeHistory.objects.create(
            whatsapprecharge=whatsappRechargeObj,
            original_balance=whatsappRechargeObj.original_balance,
            recharged_at=whatsappRechargeObj.recharged_at,
            expires_at=whatsappRechargeObj.expires_at,
            note='Initial recharge done on '+whatsappRechargeObj.recharged_at
        )

        return whatsappRechargeObj

    def update(self, instance, validated_data):
        months = validated_data.get('subscription_months', instance.subscription_months)
        date_after_month = datetime.now() + relativedelta(months=months)
        expire = instance.expires_at.strftime("%Y-%m-%d %H:%M:%S")
        current = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_balance = instance.current_balance + validated_data.get('original_balance', 0)

        original_balance = validated_data.get('original_balance', 0)
        current_balance = validated_data.get('original_balance', 0) if (current > expire) else new_balance
        recharged_at = validated_data.get('recharged_at', datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        expires_at = date_after_month.strftime('%Y-%m-%d %H:%M:%S')

        instance.original_balance = original_balance
        instance.current_balance = current_balance
        instance.recharged_at = recharged_at
        instance.expires_at = expires_at
        instance.isactive = True
        instance.subscription_months = months
        instance.save()

        whatsappRechargeHistoryObj = WhatsappRechargeHistory.objects.create(
            whatsapprecharge=instance,
            original_balance=instance.original_balance,
            recharged_at=instance.recharged_at,
            expires_at=instance.expires_at,
            note='Recharge done on '+instance.recharged_at
        )

        return instance

    class Meta:
        model = WhatsappRecharge
        fields = '__all__'
=======
from datetime import datetime

from dateutil.relativedelta import relativedelta
from rest_framework import serializers

from master.models import IndustryTypes, PartyMaster, ActivationDetails, EwayRecharge, EwayRechargeHistory, \
    WhatsappRecharge, WhatsappRechargeHistory


class IndustryTypesSerializer(serializers.ModelSerializer):
    class Meta:
        model = IndustryTypes
        fields = '__all__'


class PartySerializer(serializers.ModelSerializer):
    class Meta:
        model = PartyMaster
        fields = '__all__'


class ActivationDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivationDetails
        fields = '__all__'


class EwayRechargeSerializer(serializers.ModelSerializer):
    clientid = serializers.CharField(max_length=20)
    original_balance = serializers.DecimalField(max_digits=25, decimal_places=2)
    current_balance = serializers.DecimalField(max_digits=25, decimal_places=2, required=False)
    recharged_at = serializers.DateTimeField(required=False)
    expires_at = serializers.DateTimeField(required=False)
    subscription_months = serializers.IntegerField(required=False)

    def validate_clientid(self, obj):
        id = obj
        if id and not PartyMaster.objects.filter(clientid=id).exists():
            raise serializers.ValidationError("Client not found!")
        if self.context['request'].method == 'POST':
            if id and EwayRecharge.objects.filter(clientid=id).exists():
                raise serializers.ValidationError("Client already exists!")
        return id

    def create(self, validated_data):
        months = validated_data.get('subscription_months', 12)
        date_after_month = datetime.now() + relativedelta(months=months)
        ewayRechargeObj = EwayRecharge.objects.create(
            clientid=validated_data.get('clientid'),
            original_balance=validated_data.get('original_balance'),
            current_balance=validated_data.get('original_balance'),
            recharged_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            expires_at=date_after_month.strftime('%Y-%m-%d %H:%M:%S'),
            subscription_months=months
        )

        ewayRechargeHistoryObj = EwayRechargeHistory.objects.create(
            ewayrecharge=ewayRechargeObj,
            original_balance=ewayRechargeObj.original_balance,
            recharged_at=ewayRechargeObj.recharged_at,
            expires_at=ewayRechargeObj.expires_at,
            note='Initial recharge done on '+ewayRechargeObj.recharged_at
        )

        return ewayRechargeObj

    def update(self, instance, validated_data):
        months = validated_data.get('subscription_months', instance.subscription_months)
        date_after_month = datetime.now() + relativedelta(months=months)
        expire = instance.expires_at.strftime("%Y-%m-%d %H:%M:%S")
        current = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_balance = instance.current_balance + validated_data.get('original_balance', 0)

        original_balance = validated_data.get('original_balance', 0)
        current_balance = validated_data.get('original_balance', 0) if (current > expire) else new_balance
        recharged_at = validated_data.get('recharged_at', datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        expires_at = date_after_month.strftime('%Y-%m-%d %H:%M:%S')

        instance.original_balance = original_balance
        instance.current_balance = current_balance
        instance.recharged_at = recharged_at
        instance.expires_at = expires_at
        instance.isactive = True
        instance.subscription_months = months
        instance.save()

        ewayRechargeHistoryObj = EwayRechargeHistory.objects.create(
            ewayrecharge=instance,
            original_balance=instance.original_balance,
            recharged_at=instance.recharged_at,
            expires_at=instance.expires_at,
            note='Recharge done on '+instance.recharged_at
        )

        return instance

    class Meta:
        model = EwayRecharge
        fields = '__all__'

class WhatsappRechargeSerializer(serializers.ModelSerializer):
    clientid = serializers.CharField(max_length=20)
    original_balance = serializers.DecimalField(max_digits=25, decimal_places=2)
    current_balance = serializers.DecimalField(max_digits=25, decimal_places=2, required=False)
    recharged_at = serializers.DateTimeField(required=False)
    expires_at = serializers.DateTimeField(required=False)
    subscription_months = serializers.IntegerField(required=False)

    def validate_clientid(self, obj):
        id = obj
        if id and not PartyMaster.objects.filter(clientid=id).exists():
            raise serializers.ValidationError("Client not found!")
        if self.context['request'].method == 'POST':
            if id and WhatsappRecharge.objects.filter(clientid=id).exists():
                raise serializers.ValidationError("Client already exists!")
        return id

    def create(self, validated_data):
        months = validated_data.get('subscription_months', 12)
        date_after_month = datetime.now() + relativedelta(months=months)
        whatsappRechargeObj = WhatsappRecharge.objects.create(
            clientid=validated_data.get('clientid'),
            original_balance=validated_data.get('original_balance'),
            current_balance=validated_data.get('original_balance'),
            recharged_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            expires_at=date_after_month.strftime('%Y-%m-%d %H:%M:%S'),
            subscription_months=months
        )

        whatsappRechargeHistoryObj = WhatsappRechargeHistory.objects.create(
            whatsapprecharge=whatsappRechargeObj,
            original_balance=whatsappRechargeObj.original_balance,
            recharged_at=whatsappRechargeObj.recharged_at,
            expires_at=whatsappRechargeObj.expires_at,
            note='Initial recharge done on '+whatsappRechargeObj.recharged_at
        )

        return whatsappRechargeObj

    def update(self, instance, validated_data):
        months = validated_data.get('subscription_months', instance.subscription_months)
        date_after_month = datetime.now() + relativedelta(months=months)
        expire = instance.expires_at.strftime("%Y-%m-%d %H:%M:%S")
        current = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_balance = instance.current_balance + validated_data.get('original_balance', 0)

        original_balance = validated_data.get('original_balance', 0)
        current_balance = validated_data.get('original_balance', 0) if (current > expire) else new_balance
        recharged_at = validated_data.get('recharged_at', datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        expires_at = date_after_month.strftime('%Y-%m-%d %H:%M:%S')

        instance.original_balance = original_balance
        instance.current_balance = current_balance
        instance.recharged_at = recharged_at
        instance.expires_at = expires_at
        instance.isactive = True
        instance.subscription_months = months
        instance.save()

        whatsappRechargeHistoryObj = WhatsappRechargeHistory.objects.create(
            whatsapprecharge=instance,
            original_balance=instance.original_balance,
            recharged_at=instance.recharged_at,
            expires_at=instance.expires_at,
            note='Recharge done on '+instance.recharged_at
        )

        return instance

    class Meta:
        model = WhatsappRecharge
        fields = '__all__'
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
