from django.shortcuts import render, redirect
from django.http import HttpResponse            #20060525 shogo add
from django.views.generic import TemplateView   #20261022 shogo add
from django.contrib.auth import logout
from .models import Blog                        #20261106 shogo add
from django.views.generic import (
     ListView
    ,DetailView
    ,CreateView
    ,DeleteView
    ,UpdateView                                 #20261106 shogo add
)
from django.urls import reverse, reverse_lazy            #20261106 shogo add
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied

# Create your views here.
# 複数のデータを組み合わせて表示する際は
# class-based　viewよりもfunction-based viewのほうが適している
def index_view(request):
    print('index_view called')
    blog_list = Blog.objects.order_by('id').reverse()
    return render(request, 'blog/index.html',{'blog_list': blog_list})

# 詳細画面呼び出し
class DetailBlog(LoginRequiredMixin, DetailView):
    template_name = 'blog/blog_detail.html'
    model = Blog

    print('DetailBlog called')
    print(model)

# 新規登録画面呼び出し
class CreateBlog(LoginRequiredMixin, CreateView):
    print('CreateBlog called')
    template_name = 'blog/blog_create.html'
    model = Blog
    fields = {'title'
             ,'body'
             ,'create_user'
             ,'update_user'
             ,'is_public'
             }

    success_url = reverse_lazy('index')
# 削除処理呼び出し
class DeleteBlog(LoginRequiredMixin, DeleteView):
    print('DeleteBlog called')
    template_name = 'blog/blog_delete.html'
    model = Blog

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)

        if obj.create_user != self.request.user:
            raise PermissionDenied

        return obj

    # 処理終了時は以下に遷移する
    success_url = reverse_lazy('index')
# 更新画面呼び出し
class UpdateBlog(LoginRequiredMixin, UpdateView):
    template_name = 'blog/blog_update.html'
    model = Blog
    fields = {'title', 'body'}

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)

        if obj.create_user != self.request.user:
            raise PermissionDenied

        return obj

    def get_success_url(self):
        return reverse('detail-blog', kwargs={'pk': self.object.id})
