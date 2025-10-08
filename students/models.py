from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.PositiveIntegerField(unique=True)
    department = models.CharField(max_length=50)
    # optional: created_at for ordering
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
