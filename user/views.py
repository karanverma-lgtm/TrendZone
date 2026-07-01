import sweetify
from django.shortcuts import render, get_object_or_404, redirect
from django.template.context_processors import request
from django_browser_reload.views import message

from administration.models import Testimonial, Faq, Process, ProcessPageHeaders, CSR, ServicePageHeader, Service, \
    TermsAndConditions, PrivacyPolicy, StrategicRandD, Product, AboutUsPageHeader, Team, Blog, SocialMedia, \
    Notification, CurrentOpening, Event, StakeholderPageHeader, Stakeholder, ProductPageHeader
from administration.utils import get_paginator
from user.forms import MessageForm, ApplicationForm


def index(request):
    testimonials = Testimonial.objects.all()
    blogs = Blog.objects.all().order_by('-added_on')[:6]
    return render(request, 'user/index.html',
                  context={'show_light_nav_button': True, 'testimonials': testimonials, 'blogs': blogs})


def about(request):
    page_heager = AboutUsPageHeader.objects.all().first()
    teams = Team.objects.all().order_by('order')
    return render(request, 'user/about.html', context={'page_header': page_heager, 'teams': teams})


def faq(request):
    faq = Faq.objects.all().first()
    return render(request, 'user/faq.html', context={'faq': faq})


def process(request):
    processes = Process.objects.all().order_by('step_number')
    process_page_header = ProcessPageHeaders.objects.all().first()
    return render(request, 'user/process_page.html',
                  context={'processes': processes, 'process_page_header': process_page_header})


def csr(request):
    csr = CSR.objects.all().first()
    return render(request, 'user/csr.html', {'csr': csr})


def our_services(request):
    page_header = ServicePageHeader.objects.all().first()
    services = Service.objects.all().order_by('updated_at')
    return render(request, 'user/services.html', context={'page_header': page_header, 'services': services})


def stakeholders_page(request):
    page_header = StakeholderPageHeader.objects.all().first()
    stakeholders = Stakeholder.objects.all().order_by('title')
    return render(request, 'user/stakeholders.html', context={'page_header': page_header, 'stakeholders': stakeholders})


def terms_view(request):
    terms = TermsAndConditions.objects.all().first()
    return render(request, 'user/terms.html', {'terms': terms})


def privacy_view(request):
    privacy = PrivacyPolicy.objects.all().first()
    return render(request, 'user/privacy.html', {'privacy': privacy})


def strategic_randd(request):
    randd = StrategicRandD.objects.all().first()
    return render(request, 'user/randd.html', {'randd': randd})


def product_page(request, title):
    product = get_object_or_404(Product, title=title)
    product_page_header = ProductPageHeader.objects.all().first()
    towels = Product.objects.get(title="Towels")
    floor_coverings = Product.objects.get(title="Floor Coverings")
    hard_goods = Product.objects.get(title="Hard Goods")
    beddings = Product.objects.get(title="Beddings")
    made_ups = Product.objects.get(title="Made Ups")
    return render(request, 'user/products.html',
                  {'product': product, 'product_page_header': product_page_header, 'towels': towels,
                   'floor_coverings': floor_coverings, 'beddings': beddings, 'made_ups': made_ups,
                   'hard_goods': hard_goods})


def blogs_page(request):
    page = request.GET.get('page', 1)
    blogs = Blog.objects.all().order_by('-added_on')
    pagination_dict = get_paginator(blogs, page)
    context = {}
    context.update(pagination_dict)
    return render(request, 'user/blogs.html', context)


def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    return render(request, 'user/blog_details.html', context={'blog': blog})


def contact_us(request):
    social_media = SocialMedia.objects.all().first()
    form = MessageForm()
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            instane = form.save()
            Notification.objects.create(type='message', message=instane)
            return redirect('contact')
    return render(request, 'user/contact.html', {'form': form, 'social_media': social_media, 'hide_footer': True})


def careers_view(request):
    current_openings = CurrentOpening.objects.all().order_by('-created_at')
    form = ApplicationForm()
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save()
            Notification.objects.create(type='job_application', name=instance.name, )
            sweetify.toast(request, title='Application Submitted Successfully', timer=5000, type='success')
            return redirect('careers')
    return render(request, 'user/careers.html', {'current_openings': current_openings, 'form': form})


def events_page(request):
    page = request.GET.get('page', 1)
    events = Event.objects.all().order_by('-added_on')
    pagination_dict = get_paginator(events, page)
    context = {}
    context.update(pagination_dict)
    return render(request, 'user/events.html', context)
