from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):

    attendance = models.FloatField()
    marks = models.FloatField()
    assignments = models.IntegerField()
    fees_paid = models.IntegerField()
    study_hours = models.FloatField()

    prediction = models.CharField(max_length=50)

    def __str__(self):
        return str(self.prediction)