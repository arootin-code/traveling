from blog.models import Post, Profile

from django.contrib import admin

from blog.models import Comments

# Register your models here.

admin.site.register(Comments)
admin.site.register(Profile)
admin.site.register(Post)