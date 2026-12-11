from django.db import models
from django.contrib.auth.models import User
class Document(models.Model):
    owner=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=160,default='Untitled document')
    content=models.TextField(blank=True)
    updated=models.DateTimeField(auto_now=True)
class Share(models.Model):
    document=models.ForeignKey(Document,on_delete=models.CASCADE,related_name='shares')
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    role=models.CharField(max_length=6,choices=[('viewer','Viewer'),('editor','Editor')])
    class Meta:
        unique_together=('document','user')
