from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from core.models import BaseModel

class UserManager(BaseUserManager):
    def create_user(self,first_name,last_name,username,email,password=None):
        if not email:
            raise ValueError('user must have email address')
        
        if not username:
            raise ValueError("user must have username")
        
        email = self.normalize_email(email)

        user = self.model(
            email = email,
            username = username,
            first_name = first_name,
            last_name = last_name,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self,first_name,last_name,username,email,password):
        user = self.create_user(
            email = email,
            username = username,
            password = password,
            first_name = first_name,
            last_name = last_name,

        )

        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        
        user.save(using=self._db)
        return user


class Role(models.TextChoices):
    RESTAURANT = "restaurant", "Restaurant"
    NGO = "ngo", "NGO"


class User(AbstractBaseUser, PermissionsMixin, BaseModel):

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50, blank=True)
    email = models.EmailField(max_length=200, unique=True)
    username = models.CharField(max_length=100, unique=True)

    role = models.CharField(max_length=30, choices=Role.choices)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ['username']

    objects = UserManager()

    def __str__(self):
        return self.email
    


class UserProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address_line_1 = models.CharField(blank=True, max_length=50)
    address_line_2 = models.CharField(blank=True, max_length=50)
    profile_picture = models.ImageField(blank=True, upload_to='userprofile/')
    city = models.CharField(max_length=20, blank=True)
    state = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.user.first_name
    

    def full_address(self):
        return f'{self.address_line_1} {self.address_line_2}'
