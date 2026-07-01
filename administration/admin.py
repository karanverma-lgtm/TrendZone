from django.contrib import admin

from administration.models import User, Testimonial, Faq, ProcessPageHeaders, Process, ServicePageHeader, \
    TermsAndConditions, PrivacyPolicy, StrategicRandD, ProductPageHeader, Product, Team, AboutUsPageHeader, Blog, \
    CurrentOpening, Event, EventImages


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'is_staff', 'is_active')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    pass


@admin.register(Faq)
class FaqAdmin(admin.ModelAdmin):
    pass


@admin.register(ProcessPageHeaders)
class ProcessPageHeadersAdmin(admin.ModelAdmin):
    pass


@admin.register(Process)
class ProcessAdmin(admin.ModelAdmin):
    pass


@admin.register(ServicePageHeader)
class ServicePageHeaderAdmin(admin.ModelAdmin):
    pass


@admin.register(TermsAndConditions)
class TermsAndConditionsAdmin(admin.ModelAdmin):
    pass


@admin.register(PrivacyPolicy)
class PrivacyPolicyAdmin(admin.ModelAdmin):
    pass


@admin.register(StrategicRandD)
class StrategicRandDAdmin(admin.ModelAdmin):
    pass


@admin.register(ProductPageHeader)
class ProductPageHeaderAdmin(admin.ModelAdmin):
    pass


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    pass


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    pass


@admin.register(AboutUsPageHeader)
class AboutUsPageHeaderAdmin(admin.ModelAdmin):
    pass


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    pass


@admin.register(CurrentOpening)
class CurrentOpeningAdmin(admin.ModelAdmin):
    pass

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    pass

@admin.register(EventImages)
class EventImagesAdmin(admin.ModelAdmin):
    pass