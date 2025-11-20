from django.db import models
from django.contrib.auth.models import User

class CategoryModel(models.Model):
    name = models.CharField(max_length=200)
    about = models.TextField()
    image = models.ImageField(upload_to="images/")
    price = models.IntegerField()

    def __str__(self):
        return self.name

class TexnikaModel(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    count = models.IntegerField(default=1)
    completed = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    @property
    def umumiysumma(self):
        summa = self.category.price * self.count
        return summa

    def __str__(self):
        return self.category.name

class OrderModel(models.Model):
    texnika = models.ForeignKey(TexnikaModel, on_delete=models.CASCADE, blank=True, null=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.TextField()
    phone = models.CharField(max_length=200)
    qabul_qiluvchi = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.qabul_qiluvchi
