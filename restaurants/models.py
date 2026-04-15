from django.db import models
from core.models import BaseModel
from django.conf import settings
import uuid
from django.core.validators import MinValueValidator
from ngo.models import NGO
from django.utils.text import slugify
from pypdf import PdfReader
from django.core.validators import FileExtensionValidator
from django.utils import timezone



class FoodType(models.TextChoices):

    NonVeg = 'NG', 'NonVeg'
    Veg = 'V', 'Veg'
    Both = 'Both', 'Both'

class DeliveryStatus(models.TextChoices):

    PENDING = 'PN', 'Pending'
    PICKUP = 'PK', 'Awaiting Pickup'
    ONWAY = 'OW', 'On Way'
    DELIVERED = 'DL', 'Delivery Complete'
    UNDELIVERED = 'UD', 'Delivery Failed'


class Restaurant(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    restaurant_name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True, db_index=True, blank=True)
    restaurant_city = models.CharField(max_length=50, db_index=True)
    restaurant_address1 = models.CharField(max_length=200)
    restaurant_address2 = models.CharField(max_length=200, blank=True)
    restaurant_type = models.CharField(max_length=15, choices=FoodType.choices)

    restaurant_menu = models.FileField(upload_to='menus/', validators=[FileExtensionValidator(['pdf'])])
    restaurant_licenses = models.ImageField(upload_to='licenses/')
    
    def __str__(self):
        return self.restaurant_name
    
    #logic of writing the slug
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.restaurant_name)
            slug = base_slug
            counter = 1

            while Restaurant.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

        # this is for 
        if self.restaurant_menu:
            if self.menu_items.exists(): 
                return

            reader = PdfReader(self.restaurant_menu.path)
            text = ""

            for page in reader.pages:
                content = page.extract_text()
                if content:
                    text += content

            items = text.split("\n")

            for item in items:
                item = item.strip()
                if item:
                    MenuItem.objects.get_or_create(
                        restaurant=self,
                        name=item
                    )


class MenuItem(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="menu_items"
    )
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name                   




class FoodPackage(BaseModel):

    STATUS_CHOICES = [
        (True, 'Open'),
        ('False', 'Reserved')
    ]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='packages')
    accepted_by = models.ForeignKey(NGO, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.BooleanField(choices=STATUS_CHOICES, default=True)
    restaurant_note = models.CharField(max_length=300, blank=True)

    package_name = models.CharField(max_length=255, blank=True)

    def save(self, *args, **kwargs):
        if not self.package_name:
            date = timezone.now().strftime("%Y%m%d")

            restaurant_name = self.restaurant.restaurant_name
            ngo_name = self.accepted_by.name if self.accepted_by else "noNGO"
            food_type = getattr(self, 'food_type', 'food')  # if field exists

            name = f"{restaurant_name}_{ngo_name}_{food_type}_{date}"
            self.package_name = slugify(name)

        super().save(*args, **kwargs)


class PackageDescription(models.Model):

    package = models.ForeignKey(FoodPackage, on_delete=models.CASCADE)
    package_items = models.ManyToManyField(MenuItem)
    package_name = models.CharField(max_length=30)
    package_description = models.CharField(max_length=50)
    package_type = models.CharField(max_length=15, choices=FoodType.choices)
    package_weight = models.DecimalField(max_digits=5,decimal_places=2,validators=[MinValueValidator(0.0)], help_text="Enter weight in kg")
    package_delivery_location = models.CharField(max_length=50)
    package_delivery_status = models.CharField(max_length=20, choices=DeliveryStatus.choices, default=DeliveryStatus.PENDING)

    def __str__(self):
        return self.package_name



# we need to add allergens description and nutrient info as well