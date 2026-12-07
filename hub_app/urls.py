from django.urls import path
from . import views
from . import ashley_views

urlpatterns = [
    path('register', views.register, name="register"),
    path('my-login', views.my_login, name="my-login"),
    path('user-logout', views.user_logout, name="user-logout"),

    path('', ashley_views.home_page, name="home"),

    path('topics', ashley_views.topics_page, name="topics"),
    path('topic/<int:week_num>', ashley_views.topic_detail, name="topic_detail"),

    path('examples', views.examples_page, name="examples"),

    path('repositories', views.repositories_page, name="repositories"),

    path('assignments', ashley_views.assignments_page, name="assignments"),
]