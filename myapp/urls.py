from django.urls import path
from. import views
urlpatterns = [
   path("",views.home,name='home'),
   path("about/",views.about,name='about'),
   path("service/",views.service,name='service'),
   path("contact/",views.contact,name='contact'),
   path("product/",views.product,name='product'),
   path("update_product/<int:pk>/",views.update_product,name='update_product'),
   path("delete_product/<int:pk>/",views.delete_product,name='delete_product'),
   path("register/",views.register,name="register"),
   path("update/<int:pk>",views.update,name="update"),
   path("login/",views.login,name="login"),
   path("dashboard/",views.dashboard,name="dashboard"),
   path("profile/",views.profile,name="profile"),
   path("userregister/",views.UserList.as_view()),
   path("userdetails/<int:pk>/", views.UserDetails.as_view())
] 