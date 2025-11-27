from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView,DeleteView

from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import PhotoPostForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required

from .models import PhotoPost

class IndexView(ListView):
    template_name = 'index.html'
    # モデルPhotoPostの投稿記事を、「投稿日時の降順」で取得する
    queryset = PhotoPost.objects.order_by('-posted_at')
    # 1ページ当たり9記事までの表示とする
    paginate_by = 3

# ↓のデコレータの効果により、このクラスはログインユーザーしか使えない
@method_decorator(login_required, name = 'dispatch')

class CreatePhotoView(CreateView):
    form_class = PhotoPostForm
    template_name = 'post_photo.html'
    success_url = reverse_lazy('photo:post_done')

    def form_valid(self, form):
        # フォームを使ってユーザーから取得するデータは
        # 「カテゴリ」「件名」「コメント」「画像1」「画像2」だが、
        # 実際にはここに加えて「ユーザー名」という情報もあるはず
        # ユーザーに毎回自分のユーザー名を入力させるわけにはいかないので、
        # 投稿をデータベースに保存する前に自動で付加する仕組みにしたい

        # commit=Falseにすると、投稿データをデータベースに送る前に一時停止できる
        postdata = form.save(commit = False)
        # 一時停止した投稿データにこの行でユーザー名を持たせる
        postdata.user = self.request.user
        # データベースに保存する。
        postdata.save()

        # form_valid()の動作を満たすためのおまじない
        return super().form_valid(form)
    
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'


class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 3

    def get_queryset(self):
        category_id = self.kwargs['category']
        categories = PhotoPost.objects.filter(category=category_id).order_by('-posted_at')
        return categories

class UserView(ListView):
    template_name = 'index.html'
    paginate_by = 3

    def get_queryset(self):
        user_id = self.kwargs['user']
        user_list = PhotoPost.objects.filter(user=user_id).order_by('-posted_at')
        return user_list
    
class DetailView(DetailView):
    template_name = 'detail.html'
    model = PhotoPost

class MypageView(ListView):
    template_name = 'mypage.html'
    paginate_by = 3

    def get_queryset(self):
        queryset = PhotoPost.objects.filter(user=self.request.user).order_by('-posted_at')
        return queryset
    
class PhotoDeleteView(DeleteView):
    # PhotoPostをしているプログラムを作る
    model = PhotoPost
    template_name = 'photos_delete.html'
    success_url = reverse_lazy('photo:mypage')

    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
