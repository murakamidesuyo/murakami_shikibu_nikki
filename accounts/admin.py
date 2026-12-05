from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# Register your models here.
# おそらく管理者画面のUserテーブルと
# ユーザー定義のUserクラスの紐づけ
admin.site.register(CustomUser, UserAdmin)
