from django.urls import path
from . import views


urlpatterns = [
    path('', views.index , name="poll-index"),
    path('<int:question_id>/', views.details , name="question details"),
    path('<int:question_id>/results/', views.result , name="Results"),
    path('<int:question_id>/vote/', views.vote , name="Vote"),
]