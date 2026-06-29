from django.db import models

# Create your models here.
class Resume(models.Model):
    resume_id = models.CharField(max_length=10, unique=True, editable=False)
    candidate = models.ForeignKey('candidate.Candidate', on_delete=models.CASCADE)
    joblisting = models.ForeignKey('joblisting.JobListing', on_delete=models.CASCADE)
    resume_document = models.FileField(upload_to='documents/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self,*args,**kwargs):
        new = self.pk is None
        super().save(*args,**kwargs)

        if new and not self.resume_id:
            self.resume_id = f"RES-{self.pk:03d}"
            Resume.objects.filter(pk=self.pk).update(resume_id=self.resume_id)

    def __str__(self):
        return f"{self.resume_id}--{self.candidate.fullname.capitalize()}"