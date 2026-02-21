from django.db import models
from app.users.models import User 

class Project(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"

class Task(models.Model):
    id = models.AutoField(primary_key=True,verbose_name="ID")
    project = models.ForeignKey(Project, on_delete=models.CASCADE,verbose_name="проект")
    title = models.CharField(max_length=120,verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    is_done = models.BooleanField(default=False,verbose_name="Выполнено")
    priority = models.IntegerField(default=1,verbose_name="Приоритет")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="Дата создания")
    owner = models.ForeignKey(User, on_delete=models.CASCADE,verbose_name="Владелец")

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"