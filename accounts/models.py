# from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
# カスタマイズ性を出すために、Userクラスを継承して
# 自前のUserクラスを定義
class CustomUser(AbstractUser):
    pass
