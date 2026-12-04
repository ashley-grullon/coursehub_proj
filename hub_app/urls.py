from django.urls import path
from . import views

urlpatterns = [
    # Page 0: Authentication & Profile
    path('register', views.register, name="register"),
    path('my-login', views.my_login, name="my-login"),
    path('user-logout', views.user_logout, name="user-logout"),
    path('profile', views.profile_page, name="profile"),

    # Page 1: Home
    path('', views.home_page, name="home"),

    # Page 2: Class Topics
    path('topics', views.topics_page, name="topics"),
    path('topic/<int:week_num>', views.topic_detail, name="topic_detail"),

    # Page 3: Class Examples
    path('examples', views.examples_page, name="examples"),

    # Page 4: File Repositories
    path('repositories', views.repositories_page, name="repositories"),
    path('folder/<int:folder_id>', views.folder_detail, name="folder_detail"),

    # Page 5: Assignments & Weighted Grade Calculator
    path('assignments', views.assignments_page, name="assignments"),
]


