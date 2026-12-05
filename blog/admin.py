from django.contrib import admin
from .models import Blog   #20261106 shogo add

# Register your models here.
admin.site.register(Blog)   #20261106 shogo add

class BlogModelAdmin(admin.ModelAdmin):
    list_display = ("title"
                   ,"body"
                   ,"create_user"
                   ,"create_time"
                   ,"update_user"
                   ,"update_time"
                   ,"is_public"
                   )
    ordering = ("-price",)
