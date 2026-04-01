from django.urls import path
from api.admin.views.users_list import UserListApiView
from api.admin.views.book_list import BookListApiView
from api.admin.views.auth_list import AuthorListApiView
from api.admin.views.my_list import MyListApiView
from api.admin.views.book_create import BookCreateApiView
from api.admin.views.book_update_1 import BookUpdateApiView
from api.admin.views.book_delate_1 import BookDelateApiView
from api.admin.views.author_login import AuthorLoginApiView
from api.admin.views.author_register import AuthorRegisterApiView
from api.admin.views.author_logout import AuthorLogoutApiView

urlpatterns = [
    path("user/list/", UserListApiView.as_view()),
    path("book/list/", BookListApiView.as_view()),
    path("author/list/", BookListApiView.as_view()),
    path("my/list/", MyListApiView.as_view()),
    path("book/create/", BookCreateApiView.as_view()),
    path("book/update/1/", BookUpdateApiView.as_view()),
    path("book/delate/1/", BookDelateApiView.as_view()),
    path("book/delate/1/", AuthorLoginApiView.as_view()),
    path("book/delate/1/", AuthorRegisterApiView.as_view()),
    path("book/delate/1/", AuthorLogoutApiView.as_view()),
]

