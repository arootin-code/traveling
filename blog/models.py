# import time

# from django.core.files import images
from django.db import models
from datetime import datetime
import uuid
from django.contrib.auth import get_user_model
# from django.db.models.fields import IntegerField
# from django.forms.fields import CharField, DateTimeField

# Create your models here.

class Comments(models.Model):
    name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_num = models.IntegerField()
    img = models.ImageField(upload_to='user/images/' , blank=True , null=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.email} - {self.created_at}"
    
class Profile(models.Model):
    user = models.CharField(max_length=100)
    bio = models.CharField(max_length=1000 , default='Busy')
    profile_img = models.ImageField(upload_to='user/images/' , default='image.jpeg')
    location = models.CharField(max_length=1000 )
    followers = models.IntegerField(default=0)
    following = models.IntegerField(default=0)

    
    def __str__(self):
        return self.user
    
class Post(models.Model):
    post_id = models.UUIDField(primary_key=True , default=uuid.uuid4)
    #  = models.CharField(max_length=1000 , default='Busy')
    img = models.ImageField(upload_to='user/images/')
    caption = models.CharField(max_length=10000)
    time = models.DateTimeField(default=datetime.now)
    likes = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-likes']
        verbose_name = 'post'
        verbose_name_plural = 'posts'
        
    # def __str__(self):
    #     return self.likes

    
    