# from django.urls import path
# from .views import (
#     index_view,
#     signup,
#     test_sql_injection_with_middleware,
#     test_sql_injection_without_middleware,
#     test_xss_with_middleware,
#     test_xss_without_middleware,csrf_test_view,
#     login_view,dashboard,
#     add_log,delete_log)

# urlpatterns = [
#     path('', index_view, name='index'),
#     path('signup/', signup, name='signup'),
#     path('sql-injection-with/', test_sql_injection_with_middleware, name='sql-injection-with'),
#     path('sql-injection-without/', test_sql_injection_without_middleware, name='sql-injection-without'),
#     path('xss-with/', test_xss_with_middleware, name='xss-with'),
#     path('xss-without/', test_xss_without_middleware, name='xss-without'),
#     path('csrf-test/', csrf_test_view, name='csrf-test'),
#     path('dashboard/', dashboard, name='dashboard'),
#     path('login/', login_view, name='login'),
#     path("add-log/", add_log, name="add_log"),  
#     path("delete-log/<int:log_id>/", delete_log, name="delete_log"),
# ]

from django.urls import path
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView
from .views import logout_view

from .views import (
    index_view, signup, login_view, dashboard,
    add_log, delete_log,
    test_sql_injection_with_middleware, test_sql_injection_without_middleware,
    test_xss_with_middleware, test_xss_without_middleware,
    csrf_test_view,index1 ,booking_success,book_tour,booking_view,
    home,about,services,packages,destination,tour,blog,gallery,guides,testimonial,failmessage,contact,
    dashboard_view,LogoutView,logout_view

)

urlpatterns = [
    path('', index_view, name='index'),
    path('signup/', signup, name='signup'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),  # Accessible only for superusers
    path("add-log/", add_log, name="add_log"),
    path("delete-log/<int:log_id>/", delete_log, name="delete_log"),
    path('sql-injection-with/', test_sql_injection_with_middleware, name='sql-injection-with'),
    path('sql-injection-without/', test_sql_injection_without_middleware, name='sql-injection-without'),
    path('xss-with/', test_xss_with_middleware, name='xss-with'),
    path('xss-without/', test_xss_without_middleware, name='xss-without'),
    path('csrf-test/', csrf_test_view, name='csrf-test'),
    path('index1/', index1, name='index1'),
    path('', home, name='home'),

    #path('booking/', booking_view, name='booking'),
    #path('book/', book_tour, name='booking'),

    # path('booking/', booking_view, name='booking'),
    
    # path('book/', book_tour, name='book'),


    path('', home, name='home'),
    path('booking/', book_tour, name='booking'),
    path('booking_success/', booking_success, name='booking_success'),
    path('about/', about, name='about'),
    path('services/', services, name='services'),
    path('packages/', packages, name='packages'),
    path('destination/', destination, name='destination'),
    path('tour/', tour, name='tour'),
    path('blog/', blog, name='blog'),
    path('gallery/', gallery, name='gallery'),
    path('guides/', guides, name='guides'),
    path('testimonial/', testimonial, name='testimonial'),
    path('failmessage/', failmessage, name='failmessage'),
    path('contact/', contact, name='contact'),






    path('booking/', book_tour, name='booking'),
    path('booking_success/', booking_success, name='booking_success'),


    path('dashboard/', dashboard_view, name='dashboard'),

    path('logout/', logout_view, name='logout'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),





    #path('logout/', auth_views.LogoutView.as_view(), name='logout')






    

]
