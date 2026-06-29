from django.db import models

# Create your models here.
class Employer(models.Model):
    employer_id = models.CharField(max_length=10, unique=True, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self,*args,**kwargs):
        new = self.pk is None
        super().save(*args,**kwargs)

        if new and not self.employer_id:
            self.employer_id = f"EMP-{self.pk:03d}"
            Employer.objects.filter(pk=self.pk).update(employer_id=self.employer_id)
    
    def __str__(self):
        return f"{self.employer_id}--{self.name}"