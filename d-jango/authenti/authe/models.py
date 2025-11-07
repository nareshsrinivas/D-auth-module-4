# accounts/models.py
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.core.validators import RegexValidator

class UserManager(BaseUserManager):
    def create_user(self, email, username, mobile_number, country_code='+91', password=None):
        if not email:
            raise ValueError('User must have an email address')
        if not username:
            raise ValueError('User must have a username')
        if not mobile_number:
            raise ValueError('User must have a mobile number')

        user = self.model(
            email=self.normalize_email(email),
            username=username,
            mobile_number=mobile_number,
            country_code=country_code,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, mobile_number, country_code='+91', password=None):
        user = self.create_user(
            email=email,
            username=username,
            mobile_number=mobile_number,
            country_code=country_code,
            password=password,
        )
        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    mobile_regex = RegexValidator(
        regex=r'^\d{10}$'
,
        message="Mobile number must be exactly 10 digits."
    )
    
    email = models.EmailField(max_length=255, unique=True, db_index=True)
    username = models.CharField(max_length=150, unique=True, db_index=True)
    country_code = models.CharField(max_length=5, default='+91')
    mobile_number = models.CharField(validators=[mobile_regex], max_length=10, unique=True)
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'mobile_number']

    def __str__(self):
        return self.email
    
    @property
    def full_mobile_number(self):
        """Returns full mobile number with country code"""
        return f"{self.country_code}{self.mobile_number}"

    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'