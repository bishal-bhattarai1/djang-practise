from django.urls import path,re_path
from . import views

urlpatterns = [

    path('abc/<int:post_id>/',views.home,name="home"),
    path('user/<str:user_name>/',views.user_profile,name="user_profile"),
    path('article/<int:year>/<int:month>/',views.article_details,name="article_by_year"),
    path('date/<int:year>/<int:month>/<int:day>/',views.day_details,name="days"),


    re_path(r'^article/(?P<year>[0-9]{4})/$',views.article_by_year, name="article_year")


]