
from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),

    path('create/', views.course_create, name='course_create'),

    path(
        'course/<int:pk>/',
        views.course_detail,
        name='course_detail'
    ),

    path(
        'course/<int:pk>/edit/',
        views.course_edit,
        name='course_edit'
    ),

    path(
        'course/<int:pk>/delete/',
        views.course_delete,
        name='course_delete'
    ),

    # مدیریت جلسات دوره
    path(
        'course/<int:course_id>/sessions/create/',
        views.session_create,
        name='session_create'
    ),

    path(
        'sessions/<int:session_id>/edit/',
        views.session_edit,
        name='session_edit'
    ),

    path(
        'sessions/<int:session_id>/delete/',
        views.session_delete,
        name='session_delete'
    ),
]
