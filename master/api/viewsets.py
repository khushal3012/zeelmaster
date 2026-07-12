<<<<<<< HEAD
import datetime
from decimal import Decimal

from rest_framework import viewsets, status, generics
from rest_framework.response import Response

from master.api.serializers import IndustryTypesSerializer, PartySerializer, ActivationDetailsSerializer, \
    EwayRechargeSerializer, WhatsappRechargeSerializer
from master.models import IndustryTypes, PartyMaster, ActivationDetails, EwayRecharge, WhatsappRecharge


class IndustryTypeViewset(viewsets.ModelViewSet):
    queryset = IndustryTypes.objects.all()
    serializer_class = IndustryTypesSerializer
    http_method_names = ['get']

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = IndustryTypesSerializer(queryset, many=True)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def retrieve(self, request, pk, **kwargs):
        queryset = self.get_queryset()
        instance = queryset.filter(id=pk).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND})
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class PartyViewset(viewsets.ModelViewSet):
    lookup_field = 'clientid'
    queryset = PartyMaster.objects.all()
    serializer_class = PartySerializer
    http_method_names = ['get']

    def list(self, request, *args, **kwargs):
        return Response({'detail': 'Unaurthorized', 'status_code': status.HTTP_401_UNAUTHORIZED})

    def retrieve(self, request, clientid, **kwargs):
        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND})
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class ActivationDetailsViewset(generics.RetrieveUpdateAPIView):
    queryset = ActivationDetails.objects.all()
    serializer_class = ActivationDetailsSerializer

    def retrieve(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        key = self.kwargs.get('key', '')
        if not (clientid and key):
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})

        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid, userkey=key).first()

        if not instance:
            try:
                party = PartyMaster.objects.get(clientid=clientid)
                activation_details_obj = ActivationDetails(userkey=key, clientid=party, isactive=1)
                activation_details_obj.save()
                instance = queryset.filter(clientid=clientid, userkey=key).first()
                serializer = self.get_serializer(instance)
                return Response({'detail': 'success', 'status_code': status.HTTP_201_CREATED, 'data': serializer.data})
            except Exception as e:
                return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def update(self, request, clientid, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        key = self.kwargs.get('key', '')
        if not (clientid and key):
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})
        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid, userkey=key).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})

        instance.pcname = request.data.get("pcname", instance.pcname)
        instance.useractivateddate = request.data.get("useractivateddate", instance.useractivateddate)
        instance.save()

        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class CheckActivationDetailsViewset(generics.ListAPIView):
    queryset = ActivationDetails.objects.all()
    serializer_class = ActivationDetailsSerializer

    def get(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        key = self.kwargs.get('key', '')
        if not (clientid and key):
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})

        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid, userkey=key).first()

        if not instance:
            return Response({'status': False, 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        serializer = self.get_serializer(instance)
        return Response({'status': True, 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class EwayRechargeViewset(viewsets.ModelViewSet):
    lookup_field = 'clientid'
    queryset = EwayRecharge.objects.all()
    serializer_class = EwayRechargeSerializer

    # http_method_names = ['get', 'post', 'put']

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        instance = queryset
        serializer = self.get_serializer(instance, many=True)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        # headers = self.get_success_headers(serializer.data)
        return Response({'detail': 'success', 'status_code': status.HTTP_201_CREATED, 'data': serializer.data})

    def perform_create(self, serializer):
        serializer.save()

    def update(self, request, clientid, **kwargs):
        if request.data.get("clientid") != clientid:
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST, 'data': []})
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class EwayRechargeUtilizeViewset(generics.CreateAPIView):
    lookup_field = 'clientid'
    queryset = EwayRecharge.objects.all()
    serializer_class = EwayRechargeSerializer

    def create(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        used_balance = request.data.get('used_balance')
        remaining_balance = instance.current_balance - Decimal(used_balance)
        instance.current_balance = remaining_balance
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class WhatsappRechargeViewset(viewsets.ModelViewSet):
    lookup_field = 'clientid'
    queryset = WhatsappRecharge.objects.all()
    serializer_class = WhatsappRechargeSerializer

    # http_method_names = ['get', 'post', 'put']

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        instance = queryset
        serializer = self.get_serializer(instance, many=True)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        # headers = self.get_success_headers(serializer.data)
        return Response({'detail': 'success', 'status_code': status.HTTP_201_CREATED, 'data': serializer.data})

    def perform_create(self, serializer):
        serializer.save()

    def update(self, request, clientid, **kwargs):
        if request.data.get("clientid") != clientid:
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST, 'data': []})
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class WhatsappRechargeUtilizeViewset(generics.CreateAPIView):
    lookup_field = 'clientid'
    queryset = WhatsappRecharge.objects.all()
    serializer_class = WhatsappRechargeSerializer

    def create(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        used_balance = request.data.get('used_balance')
        remaining_balance = instance.current_balance - Decimal(used_balance)
        instance.current_balance = remaining_balance
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})
=======
import datetime
from decimal import Decimal

from rest_framework import viewsets, status, generics
from rest_framework.response import Response

from master.api.serializers import IndustryTypesSerializer, PartySerializer, ActivationDetailsSerializer, \
    EwayRechargeSerializer, WhatsappRechargeSerializer
from master.models import IndustryTypes, PartyMaster, ActivationDetails, EwayRecharge, WhatsappRecharge


class IndustryTypeViewset(viewsets.ModelViewSet):
    queryset = IndustryTypes.objects.all()
    serializer_class = IndustryTypesSerializer
    http_method_names = ['get']

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = IndustryTypesSerializer(queryset, many=True)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def retrieve(self, request, pk, **kwargs):
        queryset = self.get_queryset()
        instance = queryset.filter(id=pk).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND})
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class PartyViewset(viewsets.ModelViewSet):
    lookup_field = 'clientid'
    queryset = PartyMaster.objects.all()
    serializer_class = PartySerializer
    http_method_names = ['get']

    def list(self, request, *args, **kwargs):
        return Response({'detail': 'Unaurthorized', 'status_code': status.HTTP_401_UNAUTHORIZED})

    def retrieve(self, request, clientid, **kwargs):
        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND})
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class ActivationDetailsViewset(generics.RetrieveUpdateAPIView):
    queryset = ActivationDetails.objects.all()
    serializer_class = ActivationDetailsSerializer

    def retrieve(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        key = self.kwargs.get('key', '')
        if not (clientid and key):
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})

        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid, userkey=key).first()

        if not instance:
            try:
                party = PartyMaster.objects.get(clientid=clientid)
                activation_details_obj = ActivationDetails(userkey=key, clientid=party, isactive=1)
                activation_details_obj.save()
                instance = queryset.filter(clientid=clientid, userkey=key).first()
                serializer = self.get_serializer(instance)
                return Response({'detail': 'success', 'status_code': status.HTTP_201_CREATED, 'data': serializer.data})
            except Exception as e:
                return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def update(self, request, clientid, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        key = self.kwargs.get('key', '')
        if not (clientid and key):
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})
        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid, userkey=key).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})

        instance.pcname = request.data.get("pcname", instance.pcname)
        instance.useractivateddate = request.data.get("useractivateddate", instance.useractivateddate)
        instance.save()

        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class CheckActivationDetailsViewset(generics.ListAPIView):
    queryset = ActivationDetails.objects.all()
    serializer_class = ActivationDetailsSerializer

    def get(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        key = self.kwargs.get('key', '')
        if not (clientid and key):
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST})

        queryset = self.get_queryset()
        instance = queryset.filter(clientid=clientid, userkey=key).first()

        if not instance:
            return Response({'status': False, 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        serializer = self.get_serializer(instance)
        return Response({'status': True, 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class EwayRechargeViewset(viewsets.ModelViewSet):
    lookup_field = 'clientid'
    queryset = EwayRecharge.objects.all()
    serializer_class = EwayRechargeSerializer

    # http_method_names = ['get', 'post', 'put']

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        instance = queryset
        serializer = self.get_serializer(instance, many=True)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        # headers = self.get_success_headers(serializer.data)
        return Response({'detail': 'success', 'status_code': status.HTTP_201_CREATED, 'data': serializer.data})

    def perform_create(self, serializer):
        serializer.save()

    def update(self, request, clientid, **kwargs):
        if request.data.get("clientid") != clientid:
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST, 'data': []})
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class EwayRechargeUtilizeViewset(generics.CreateAPIView):
    lookup_field = 'clientid'
    queryset = EwayRecharge.objects.all()
    serializer_class = EwayRechargeSerializer

    def create(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        used_balance = request.data.get('used_balance')
        remaining_balance = instance.current_balance - Decimal(used_balance)
        instance.current_balance = remaining_balance
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class WhatsappRechargeViewset(viewsets.ModelViewSet):
    lookup_field = 'clientid'
    queryset = WhatsappRecharge.objects.all()
    serializer_class = WhatsappRechargeSerializer

    # http_method_names = ['get', 'post', 'put']

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        instance = queryset
        serializer = self.get_serializer(instance, many=True)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        # headers = self.get_success_headers(serializer.data)
        return Response({'detail': 'success', 'status_code': status.HTTP_201_CREATED, 'data': serializer.data})

    def perform_create(self, serializer):
        serializer.save()

    def update(self, request, clientid, **kwargs):
        if request.data.get("clientid") != clientid:
            return Response({'detail': 'Bad request', 'status_code': status.HTTP_400_BAD_REQUEST, 'data': []})
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})


class WhatsappRechargeUtilizeViewset(generics.CreateAPIView):
    lookup_field = 'clientid'
    queryset = WhatsappRecharge.objects.all()
    serializer_class = WhatsappRechargeSerializer

    def create(self, request, *args, **kwargs):
        clientid = self.kwargs.get('clientid', '')
        instance = self.get_queryset().filter(clientid=clientid).first()
        if not instance:
            return Response({'detail': 'Not found', 'status_code': status.HTTP_404_NOT_FOUND, 'data': []})
        used_balance = request.data.get('used_balance')
        remaining_balance = instance.current_balance - Decimal(used_balance)
        instance.current_balance = remaining_balance
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'detail': 'success', 'status_code': status.HTTP_200_OK, 'data': serializer.data})
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
