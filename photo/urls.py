from django.urls import path
from . import views

# URLの逆引きに使うアプリ名
app_name = 'photo'

# 各view（ピコ太郎）へ向かうためのpath（経路）を作る
urlpatterns = [
    path('',
         views.IndexView.as_view(),
         name = 'index'
         ),
    path('post/',
            views.CreatePhotoView.as_view(),
            name = 'post'),
    path('post_done/',
            views.PostSuccessView.as_view(),
            name = 'post_done'),

     # カテゴリ別表示ビューへのpath
     # テンプレートにてクリックされたカテゴリ名のID値を取得し、
     # それを<int:category>の部分に当てはめたURLを生成する
    path('photos/<int:category>',
         views.CategoryView.as_view(),
         name = 'photos_cat'),

     # 投稿者別表示ビューへのpath
     # テンプレートにてクリックされたユーザー名のID値を取得し、
     # それを<int:user>の部分に当てはめたURLを生成する
    path('user-list/<int:user>',
         views.UserView.as_view(),
         name = 'user_list'),

     # 投稿記事詳細ビューへのpath
     # テンプレートにてクリックされた記事の主キー(pk)を取得し、
     # それを<int:pk>の部分に当てはめたURLを生成する
     # (記事の主キーも結局整数のID値を使っているので、intで大丈夫)
     path('photo-detail/<int:pk>',
          views.DetailView.as_view(),
          name = 'photo_detail'),
     
     # マイページ用のpath
     path('mypage/',
          views.MypageView.as_view(),
          name = 'mypage'),

     # 投稿削除用のpath
     path('photo/<int:pk>/delete/',
          views.PhotoDeleteView.as_view(),
          name = 'photo_delete'),

]