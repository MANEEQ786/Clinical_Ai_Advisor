from django.urls import path
from . import  views
from django.conf import settings  # Import settings
from django.conf.urls.static import static 

app_name = 'cirrus_insights_app'

urlpatterns = [
    path("", views.Test.as_view() , name="test"),   
        path("get_cirrus_ai_insights/", views.GetCirrusInsights.as_view() , name="CirrusInsights"),
];
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)