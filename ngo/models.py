from django.db import models
from core.models import BaseModel
from users.models import User
from django.utils.text import slugify
from django.core.validators import FileExtensionValidator

class NGO(BaseModel):

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    ngo_name = models.CharField(max_length=300, unique=True)
    slug = models.SlugField(unique=True, db_index=True, blank=True)
    ngo_city = models.CharField(max_length=50, db_index=True)
    ngo_address1 = models.CharField(max_length=200)
    ngo_address2 = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=200)
    ngo_documents = models.FileField(upload_to='ngo/', validators=[FileExtensionValidator(['pdf'])])

    def __str__(self):
        return self.ngo_name
    

    def save(self, *args, **kwargs):
        if not self.location:
            name = f"{self.ngo_address1}_{self.ngo_address2}_{self.ngo_city}"
            self.location = slugify(name)

        super().save(*args, **kwargs)

    #logic of writing the slug
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.ngo_name)
            slug = base_slug
            counter = 1

            while NGO.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)