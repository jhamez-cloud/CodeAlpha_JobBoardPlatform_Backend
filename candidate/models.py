from django.db import models

# Create your models here.
class Candidate(models.Model):
    candidate_id = models.CharField(max_length=10, unique=True, editable=False)
    fullname = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self,*args,**kwargs):
        new = self.pk is None
        super().save(*args,**kwargs)

        if new and not self.candidate_id:
            self.candidate_id = f"CAND-{self.pk:03d}"
            Candidate.objects.filter(pk=self.pk).update(candidate_id=self.candidate_id)

    def __str__(self):
        return f"{self.candidate_id}--{self.fullname.capitalize()}"