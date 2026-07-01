import uuid

from django.contrib.auth.base_user import BaseUserManager, AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin
from django.core.validators import FileExtensionValidator
from django.db import models
from django.template.defaultfilters import slugify

from administration.utils import upload_testimonial_image, upload_service_image, upload_blog_image


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        phone = extra_fields.pop('phone')
        if not email:
            raise ValueError('Users must have an email address')
        if not phone:
            raise ValueError('Users must have a phone number')

        email = self.normalize_email(email)
        user = self.model(email=email, phone=phone, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    full_name = models.CharField(max_length=255, blank=False, null=False)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10, blank=False, null=False, unique=True)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone', 'password']

    objects = UserManager()

    def __str__(self):
        return str(self.email)


class Testimonial(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    description = models.TextField(null=False, blank=False)
    image = models.ImageField(upload_to=upload_testimonial_image, null=False, blank=False,
                              validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])])
    hide = models.BooleanField(default=False)
    author = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True)

    REQUIRED_FIELDS = ['title', 'description', 'image', 'author']

    def __str__(self):
        return self.title


class Faq(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    short_description = models.CharField(null=False, blank=False, max_length=255)
    page_content = models.TextField(null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True)

    REQUIRED_FIELDS = ['title', 'short_description', 'page_content']

    def __str__(self):
        return self.title


class ProcessPageHeaders(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    short_description = models.CharField(null=False, blank=False, max_length=255)
    page_content = models.TextField(null=False, blank=False)

    def __str__(self):
        return self.title

    REQUIRED_FIELDS = ['title', 'short_description', 'page_content']


class Process(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    step_number = models.IntegerField(null=False, blank=False, default=1, unique=True, editable=False)
    step_title = models.CharField(max_length=100, null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)
    testimonial_heading = models.CharField(max_length=100, null=False, blank=False)
    testimonial = models.TextField(null=False, blank=False)

    REQUIRED_FIELDS = ['step_title', 'page_content', 'testimonial_heading', 'testimonial']

    def __str__(self):
        return f"Step {self.step_number}"


class CSR(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    sub_heading = models.CharField(max_length=300, null=False, blank=False)
    short_description = models.TextField(null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)

    REQUIRED_FIELDS = ['title', 'sub_heading', 'short_description', 'page_content']

    def __str__(self):
        return self.title


class ServicePageHeader(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)

    def __str__(self):
        return self.title


class StakeholderPageHeader(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)

    def __str__(self):
        return self.title


class Service(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    service_content = models.TextField(null=False, blank=False)
    image = models.ImageField(upload_to=upload_service_image, null=False, blank=False,
                              validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])])
    author = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True)
    REQUIRED_FIELDS = ['title', 'service_content', 'image', 'author']

    def __str__(self):
        return self.title


class Stakeholder(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    stakeholder_content = models.TextField(null=False, blank=False)
    image = models.ImageField(upload_to=upload_service_image, null=False, blank=False,
                              validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])])
    author = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)
    updated_at = models.DateTimeField(auto_now=True)
    REQUIRED_FIELDS = ['title', 'service_content', 'image', 'author']

    def __str__(self):
        return self.title


class TermsAndConditions(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    short_description = models.CharField(null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)
    REQUIRED_FIELDS = ['title', 'short_description', 'page_content']


class PrivacyPolicy(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    short_description = models.CharField(null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)
    REQUIRED_FIELDS = ['title', 'short_description', 'page_content']


class StrategicRandD(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    short_description = models.CharField(null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)
    REQUIRED_FIELDS = ['title', 'short_description', 'page_content']


class ProductPageHeader(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)

    def __str__(self):
        return self.title


class Product(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    category_name = models.CharField(max_length=100, null=False, blank=False)
    content = models.TextField(null=False, blank=False)
    added_on = models.DateTimeField(auto_now=True)
    added_by = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return f'/product/{self.title}/'


class AboutUsPageHeader(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    page_content = models.TextField(null=False, blank=False)

    def __str__(self):
        return self.title


class Team(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    name = models.CharField(max_length=100, null=False, blank=False)
    image = models.ImageField(null=False, blank=False,
                              validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])])
    description = models.TextField(null=False, blank=False)
    added_on = models.DateTimeField(auto_now=True)
    order = models.IntegerField(null=True, blank=False)
    def __str__(self):
        return self.name


class Blog(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=300, null=False, blank=False, unique=True)
    writer = models.CharField(null=False, blank=False)
    content = models.TextField(null=False, blank=False)
    subtitle = models.CharField(null=False, blank=False)
    image = models.ImageField(null=True, blank=False,
                              validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])],
                              upload_to=upload_blog_image)
    added_on = models.DateTimeField(auto_now=True)
    added_by = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)
    slug = models.SlugField(null=False, blank=False, unique=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        return super().save(*args, **kwargs)

    def get_absolute_url(self):
        return f'/blog/{self.slug}'


class SocialMedia(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    linkedin_url = models.URLField(null=True, blank=True)
    linkedin = models.CharField(null=True, blank=True)
    hide_linkedin = models.BooleanField(default=False)
    twitter_url = models.URLField(null=True, blank=True)
    twitter = models.CharField(null=True, blank=True)
    hide_twitter = models.BooleanField(default=False)
    facebook_url = models.URLField(null=True, blank=True)
    facebook = models.CharField(null=True, blank=True)
    hide_facebook = models.BooleanField(default=False)
    instagram_url = models.URLField(null=True, blank=True)
    instagram = models.CharField(null=True, blank=True)
    hide_instagram = models.BooleanField(default=False)
    email = models.EmailField(null=True, blank=True)
    hide_email = models.BooleanField(default=False)
    contact_number = models.CharField(null=True, blank=True)
    hide_contact_number = models.BooleanField(default=False)
    address = models.CharField(null=True, blank=True)
    hide_address = models.BooleanField(default=False)
    google_maps_url = models.URLField(null=True, blank=True)
    pincode = models.CharField(null=True, blank=True)
    country = models.ForeignKey('cities_light.Country', on_delete=models.PROTECT, null=True, blank=True)
    state = models.ForeignKey('cities_light.Region', on_delete=models.PROTECT, null=True, blank=True)

    def __str__(self):
        return self.id


class Message(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    name = models.CharField(max_length=100, null=False, blank=False)
    email = models.EmailField(null=False, blank=False)
    contact_number = models.CharField(null=False, blank=False)
    message = models.TextField(null=False, blank=False)
    added_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class EventImages(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    image = models.ImageField(null=False, blank=False,
                              validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])],
                              upload_to=upload_blog_image)
    event = models.ForeignKey('administration.Event', on_delete=models.CASCADE, null=True, blank=True)


class Event(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=100, null=False, blank=False)
    location = models.CharField(max_length=400, null=False, blank=False)
    event_date = models.DateField(null=False, blank=False)
    banner_image = models.ImageField(null=True, blank=True,
                                     validators=[FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp'])],
                                     upload_to=upload_blog_image)
    added_on = models.DateTimeField(auto_now=True)
    added_by = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)

    def __str__(self):
        return self.title


class Notification(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    type = models.CharField(max_length=100, null=False, blank=False,
                            choices=(('message', 'message'), ('job_application', 'job_application')))
    message = models.ForeignKey(Message, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.type


class CurrentOpening(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    title = models.CharField(max_length=200, null=False, blank=False)
    job_description = models.TextField(null=False, blank=False)
    hide = models.BooleanField(default=False)
    added_by = models.ForeignKey(User, on_delete=models.PROTECT, null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class JobApplication(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, null=False, editable=False, default=uuid.uuid4, max_length=100)
    opening = models.ForeignKey(CurrentOpening, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200, null=False, blank=False)
    email = models.EmailField(null=False, blank=False)
    contact_number = models.CharField(null=False, blank=False)
    linkedin_url = models.URLField(null=True, blank=True)
    other_social_media = models.URLField(null=True, blank=True)
    website = models.URLField(null=True, blank=True)
    resume = models.FileField(null=False, blank=False, validators=[
        FileExtensionValidator(['jpg', 'png', 'jpeg', 'webp', 'pdf', 'docx', 'txt'])], )
    added_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
