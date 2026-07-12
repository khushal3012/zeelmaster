<<<<<<< HEAD
from django.conf.urls import url
from django.urls import include, re_path
from rest_framework_nested import routers

from .viewsets import *

router = routers.SimpleRouter(trailing_slash=False)
router.register(r'industry-type', IndustryTypeViewset)
router.register(r'party', PartyViewset)
router.register(r'ewayrecharge', EwayRechargeViewset)
router.register(r'whatsapprecharge', WhatsappRechargeViewset)


urlpatterns = [

    re_path(r'^activation-details/check/(?P<clientid>\w+)/(?P<key>\w+)$', CheckActivationDetailsViewset.as_view(),
            name='check-activation-details'),
    re_path(r'^activation-details/(?P<clientid>\w+)/(?P<key>\w+)$', ActivationDetailsViewset.as_view(),
            name='activation-details'),
    re_path(r'^activation-details/(?P<clientid>\w+)$', ActivationDetailsViewset.as_view(),
            name='invalid-activation-details'),
    re_path(r'^ewayrecharge/(?P<clientid>\w+)/utilize$', EwayRechargeUtilizeViewset.as_view(),
            name='ewayrecharge-api-utilize'),
    re_path(r'^whatsapprecharge/(?P<clientid>\w+)/utilize$', WhatsappRechargeUtilizeViewset.as_view(),
            name='whatsapprecharge-api-utilize'),
    url(r'^', include(router.urls)),
]
=======
from django.conf.urls import url
from django.urls import include, re_path
from rest_framework_nested import routers

from .viewsets import *

router = routers.SimpleRouter(trailing_slash=False)
router.register(r'industry-type', IndustryTypeViewset)
router.register(r'party', PartyViewset)
router.register(r'ewayrecharge', EwayRechargeViewset)
router.register(r'whatsapprecharge', WhatsappRechargeViewset)


urlpatterns = [

    re_path(r'^activation-details/check/(?P<clientid>\w+)/(?P<key>\w+)$', CheckActivationDetailsViewset.as_view(),
            name='check-activation-details'),
    re_path(r'^activation-details/(?P<clientid>\w+)/(?P<key>\w+)$', ActivationDetailsViewset.as_view(),
            name='activation-details'),
    re_path(r'^activation-details/(?P<clientid>\w+)$', ActivationDetailsViewset.as_view(),
            name='invalid-activation-details'),
    re_path(r'^ewayrecharge/(?P<clientid>\w+)/utilize$', EwayRechargeUtilizeViewset.as_view(),
            name='ewayrecharge-api-utilize'),
    re_path(r'^whatsapprecharge/(?P<clientid>\w+)/utilize$', WhatsappRechargeUtilizeViewset.as_view(),
            name='whatsapprecharge-api-utilize'),
    url(r'^', include(router.urls)),
]
>>>>>>> 5503cbed14b8c3513ee573dbf086f4386d21a093
