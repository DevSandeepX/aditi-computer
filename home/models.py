from django.db import models

# Create your models here.
class Course(models.Model):
    title=models.CharField(max_length=122)
    duration=models.CharField(max_length=122)
    desc=models.TextField()
    category=models.CharField(max_length=122)
    price=models.IntegerField()
    discount=models.IntegerField()
    image_url=models.CharField(max_length=122)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    published=models.BooleanField(default=False)
    @property
    def discounted_price(self):
        return max(0, self.price - self.discount)

    @property
    def saved_amount(self):
        return min(self.price, max(0, self.discount))
    
    def __str__(self):
        return self.title
    
    
class Contact(models.Model):
    name=models.CharField(max_length=122)
    email=models.EmailField()
    phone=models.CharField(max_length=12)
    message=models.TextField()
    address=models.CharField(max_length=122)
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name