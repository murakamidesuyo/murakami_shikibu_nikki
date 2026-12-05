from django.db import models
from accounts.models import CustomUser
from datetime import datetime

# Create your models here.
# 20261105 shogo add↓
class Blog(models.Model):
    title = models.CharField(max_length=100)
    body = models.CharField(max_length=2000)
    create_user = models.ForeignKey(CustomUser, on_delete=models.PROTECT, related_name='create_user')
    create_time = models.DateTimeField(auto_now_add=True)
    update_user = models.ForeignKey(CustomUser, on_delete=models.PROTECT ,related_name='update_user')
    update_time = models.DateTimeField(auto_now=True)
    is_public = models.BooleanField()

    # 管理者画面でデータのラベルにタイトルを表示させる
    def __str__(self):
        return self.title
# 20261105 shogo add↑
