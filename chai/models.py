from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
 
class Chaivarity(models.Model):

    CHAI_TYPE_CHOICE = [
        ('ML', 'MASALA'),
        ('GR', 'GINGER'),
        ('KL', 'KIWI'),
        ('PL', 'PLAIN')
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='chai/')
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=2,choices = CHAI_TYPE_CHOICE)
    description = models.TextField(default="No description available")

    def __str__(self):
        return self.name
# one to many relationship :

class ChaiReview(models.Model):
    chai = models.ForeignKey(Chaivarity, on_delete=models.CASCADE,related_name="reviews")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    date_added = models.DateTimeField(default = timezone.now)

    def __str__(self):
        return f"{self.user.username} review for {self.chai.name}"
# many to many 
class Store(models.Model):
    name = models.CharField (max_length=100)
    location = models.CharField(max_length=100)
    chai_varieties = models.ManyToManyField(Chaivarity,related_name="stores")

    def __str__(self):
        return self.name
    
# one to one 
class ChaiCertificate(models.Model):
    chai = models.OneToOneField(Chaivarity,on_delete =models.CASCADE)
    certificate_number = models.CharField(max_length=100)
    issued_date = models.DateTimeField(default=timezone.now)
    valied_untill = models.DateTimeField()

    def __str__(self):
        return self.name.chai