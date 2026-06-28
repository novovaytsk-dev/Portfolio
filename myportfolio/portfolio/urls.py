from django.urls import path
from .views import ProjectListView, ProjectDetailView

urlpatterns = [
    path('', ProjectListView.as_view(), name='project_list'),
    path('category/<slug:category_slug>/', ProjectListView.as_view(), name='project_list_by_category'),
    path('project/<slug:slug>/', ProjectDetailView.as_view(), name='project_detail'),
]