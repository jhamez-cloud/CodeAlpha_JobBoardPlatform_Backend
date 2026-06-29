from django.db import models

# Create your models here.
class JobApplication(models.Model):
    class ApplicationStatus(models.TextChoices):
        PENDING = 'PENDING','Pending'
        REVIEWED = 'REVIEWED','Reviewed'
        INTERVIEW = 'INTERVIEW','Interview'
        ACCEPTED = 'ACCEPTED','Accepted'
        REJECTED = 'REJECTED','Rejected'

    application_id = models.CharField(max_length=10, unique=True, editable=False)
    joblisting = models.ForeignKey('joblisting.JobListing', on_delete=models.CASCADE)
    candidate = models.ForeignKey('candidate.Candidate', on_delete=models.CASCADE)
    resume = models.ForeignKey('resume.Resume', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, 
                              choices=ApplicationStatus.choices, 
                              default=ApplicationStatus.PENDING
                            )
    updated_at = models.DateTimeField(auto_now=True)

    def save(self,*args,**kwargs):
        new = self.pk is None
        super().save(*args,**kwargs)

        if new and not self.application_id:
            self.application_id = f"APP-{self.pk:03d}"
            JobApplication.objects.filter(pk=self.pk).update(application_id=self.application_id)
        
    def __str__(self):
        return f"{self.application_id}--{self.candidate.fullname.capitalize()}"