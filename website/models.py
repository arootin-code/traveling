# import email
# from email import message
# from pyexpat import model
# from venv import create

from email.mime import image

from django.db import models

# Create your models here.


class Posts(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=254)
    picture = models.ImageField(upload_to='user/images/' , blank=True , null=True)
    message = models.TextField()
    status = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'post'
        verbose_name_plural = 'posts'
        
    def __str__(self):
        return f"{self.name} - {self.email} - {self.created_at}"
    

class Mails_contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=254)
    message = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']  
        verbose_name = 'contact_Mail'
        verbose_name_plural = 'contact_Mails'

    def __str__(self):
        return f"{self.email} -  {self.created_at}"
        