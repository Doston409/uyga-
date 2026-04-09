from django.urls import path
from api.admin.views.users_list import UserListApiView
from api.admin.views.book_list import BookListApiView
<<<<<<< HEAD
from api.admin.views.author_list import AuthorListApiView
from api.admin.views.product_list import ProductListApiView
from api.admin.views.telefon_list import TelefonListApiView
from api.admin.views.kompyuter_list import KompyuterListApiView
from api.admin.views.naushnik_list import NaushnikListApiView
from api.admin.views.planshet_list import PlanshetListApiView

=======
from api.admin.views.auth_list import AuthorListApiView
from api.admin.views.my_list import MyListApiView
from api.admin.views.book_create import BookCreateApiView
from api.admin.views.book_update_1 import BookUpdateApiView
from api.admin.views.book_delate_1 import BookDelateApiView
from api.admin.views.author_login import AuthorLoginApiView
from api.admin.views.author_register import AuthorRegisterApiView
from api.admin.views.author_logout import AuthorLogoutApiView
>>>>>>> 80c8953952119ea366a2b5ed99e7924998694ce1

urlpatterns = [
    path("user/list/", UserListApiView.as_view()),
    path("book/list/", BookListApiView.as_view()),
<<<<<<< HEAD
    path("author/list/", AuthorListApiView.as_view()),
    path("product/list/", ProductListApiView.as_view()),
    path("telefon/list/", TelefonListApiView.as_view()),
    path("kompyuter/list/", KompyuterListApiView.as_view()),
    path("planshet/list/", PlanshetListApiView.as_view()),
=======
    path("author/list/", BookListApiView.as_view()),
    path("my/list/", MyListApiView.as_view()),
    path("book/create/", BookCreateApiView.as_view()),
    path("book/update/1/", BookUpdateApiView.as_view()),
    path("book/delate/1/", BookDelateApiView.as_view()),
    path("book/delate/1/", AuthorLoginApiView.as_view()),
    path("book/delate/1/", AuthorRegisterApiView.as_view()),
    path("book/delate/1/", AuthorLogoutApiView.as_view()),
>>>>>>> 80c8953952119ea366a2b5ed99e7924998694ce1
]

