from django.urls import path
from .import views
urlpatterns = [
    path ('',views.home, name = 'blog-home' ),
    path ('about/',views.about, name = 'blog-about' ),
    path ('contact/',views.contact, name = 'blog-contact' ), 
    path('post/<int:year>/<int:month>/<int:day>/<slug:slug>/', views.post_detail, name='blog_post'),
    path('post/<int:post_id>/comment/', views.post_comment, name='post_comment'),

]