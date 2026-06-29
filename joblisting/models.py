from django.db import models

# Create your models here.
class JobListing(models.Model):
    class EmploymentType(models.TextChoices):
        FULL_TIME = 'FULL TIME','Full Time'
        PART_TIME = 'PART TIME','Part Time'
        INTERNSHIP = 'INTERNSHIP','Internship'
        CONTRACT = 'CONTRACT','Contract'

    job_id = models.CharField(max_length=10, unique=True, editable=False)
    employer = models.ForeignKey('employer.Employer', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    employment_type = models.CharField(
        max_length=20, 
        choices=EmploymentType.choices, 
        default=EmploymentType.FULL_TIME
    )
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def job_available(self):
        return self.deadline > models.DateField.today()

    def save(self,*args,**kwargs):
        new = self.pk is None
        super().save(*args,**kwargs)

        if new and not self.job_id:
            self.job_id = f"JOB-{self.pk:03d}"
            JobListing.objects.filter(pk=self.pk).update(job_id=self.job_id)

    def __str__(self):
        return f"{self.job_id}--{self.title}"