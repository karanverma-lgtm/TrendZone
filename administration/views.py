import random

import sweetify
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail
from django.http import FileResponse
from django.shortcuts import render, redirect, get_object_or_404

from administration.forms import LoginForm, EditTestimonialForm, FaqForm, EditProcessForm, ProcessPageHeadersForm, \
    CSRForm, EditServiceForm, ServicePageHeaderForm, AddServiceForm, TermsAndConditionsForm, PrivacyPolicyForm, \
    StrategicRandDForm, EditProductForm, ProductPageHeaderForm, EditTeamForm, AboutUsPageHeaderForm, AddBlogForm, \
    EditBlogForm, SocialMediaForm, AddUserForm, EditUserForm, EditUserPasswordForm, \
    EditCurrentOpeningForm, AddEventForm, EditEventForm, EditStakeHolderForm, AddStakeHolderForm, \
    StakeHolderPageHeaderForm, ForgetPasswordForm, OTPForm
from administration.models import Testimonial, Faq, Process, ProcessPageHeaders, CSR, Service, ServicePageHeader, \
    TermsAndConditions, PrivacyPolicy, StrategicRandD, Product, ProductPageHeader, Team, AboutUsPageHeader, Blog, \
    SocialMedia, Message, Event, User, Notification, CurrentOpening, JobApplication, EventImages, Stakeholder, \
    StakeholderPageHeader
from administration.permissions import is_admin, is_staff
from administration.utils import get_paginator, get_blog_filters, get_message_filters, get_application_filters, \
    get_event_filters, get_random_secret_key


def admin_login(request):
    if request.user.is_authenticated:
        if is_admin(request.user):
            return redirect('admin-dashboard')
        else:
            return redirect('index')
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = authenticate(email=email, password=password)
            if user is not None:
                if is_admin(user) or is_staff(user):
                    if not user.is_active:
                        return redirect('index')
                    login(request, user)
                    return redirect('admin-dashboard')
                else:
                    return redirect('index')
            else:
                form.add_error(
                    None,
                    'Email or Password is incorrect'
                )
                return render(request, 'administration/login.html', {'form': form})
        else:
            return render(request, 'administration/login.html', {'form': form})
    return render(request, 'administration/login.html', {'form': form})


@login_required
@user_passes_test(is_staff)
def admin_dashboard(request):
    total_messages = Message.objects.all().count()
    total_operators = User.objects.all().count()
    total_blogs = Blog.objects.all().count()
    notifications = Notification.objects.all().order_by('-created_at')
    return render(request, 'administration/vendor_dashboard.html',
                  {'total_messages': total_messages, 'total_operators': total_operators,
                   'notifications': notifications, 'total_blogs': total_blogs})


@login_required
@user_passes_test(is_staff)
def manage_testimonials(request):
    testimonials = Testimonial.objects.all()
    forms = [EditTestimonialForm(instance=testimonial) for testimonial in testimonials]
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        testimonial_obj = get_object_or_404(Testimonial, id=id)
        if testimonial_obj:
            form = EditTestimonialForm(request.POST, request.FILES, instance=testimonial_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.author = request.user
                # sweetify.toast(request, title='Testimonial updated successfully', timer=5000, icon='success')
                instance.save()
                return redirect('manage-testimonials')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-testimonials')
    return render(request, 'administration/manage_testimonials.html',
                  {'testimonials': testimonials, 'allow_testimonial': True, 'forms': forms})


@login_required
@user_passes_test(is_staff)
def manage_faqs(request):
    faq = Faq.objects.all().first()
    form = FaqForm(instance=faq)
    if request.method == 'POST':
        form = FaqForm(request.POST, instance=faq)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Faq updated successfully', timer=5000, icon='success')
            return redirect('manage-faqs')
        else:
            return render(request, 'administration/manage_faqs.html', {'form': form})
    return render(request, 'administration/manage_faqs.html', {'form': form})


@login_required
@user_passes_test(is_staff)
def manage_process(request):
    processes = Process.objects.all().order_by('step_number')
    process_page_header = ProcessPageHeaders.objects.all().first()
    forms = [EditProcessForm(instance=process) for process in processes]
    header_form = ProcessPageHeadersForm(instance=process_page_header)
    if request.method == 'POST':
        form = ProcessPageHeadersForm(request.POST, instance=process_page_header)
        if form.is_valid():
            instance = form.save(commit=False)
            step_number = Process.objects.all().order_by('step_number')[-1].step_number
            instance.step_number = step_number + 1
            instance.save()
            # sweetify.toast(request, title='Process page header updated successfully', timer=5000, icon='success')
            return redirect('manage-processes')
        else:
            return render(request, 'administration/manage_process_page.html',
                          {'forms': forms, 'header_form': header_form})
    return render(request, 'administration/manage_process_page.html',
                  {'processes': processes, 'forms': forms, 'header_form': header_form})


@login_required
@user_passes_test(is_staff)
def update_process(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        process_obj = get_object_or_404(Process, id=id)
        if process_obj:
            form = EditProcessForm(request.POST, instance=process_obj)
            if form.is_valid():
                instance = form.save()
                # sweetify.toast(request, title='Process updated successfully', timer=5000, icon='success')
                return redirect('manage-processes')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-processes')
    return redirect('manage-process')


@login_required
@user_passes_test(is_staff)
def manage_csr(request):
    csr = CSR.objects.all().first()
    form = CSRForm(instance=csr)
    if request.method == 'POST':
        form = CSRForm(request.POST, instance=csr)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='CSR updated successfully', timer=5000, icon='success')
            return redirect('manage-csrs')
        else:
            return render(request, 'administration/manage_csr.html', {'form': form})
    return render(request, 'administration/manage_csr.html', {'form': form})


@login_required
@user_passes_test(is_staff)
def manage_services(request):
    services = Service.objects.all().order_by('title')
    service_page_header = ServicePageHeader.objects.all().first()
    forms = [EditServiceForm(instance=service) for service in services]
    header_form = ServicePageHeaderForm(instance=service_page_header)
    add_service_form = AddServiceForm()
    if request.method == 'POST':
        form = ServicePageHeaderForm(request.POST, instance=service_page_header)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Service page header updated successfully', timer=5000, icon='success')
            return redirect('manage-services')
        else:
            return render(request, 'administration/manage_services.html',
                          {'forms': forms, 'header_form': header_form, 'add_service_form': add_service_form, })
    return render(request, 'administration/manage_services.html',
                  {'services': services, 'forms': forms, 'header_form': header_form,
                   'add_service_form': add_service_form, })


@login_required
@user_passes_test(is_staff)
def update_service(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        service_obj = get_object_or_404(Service, id=id)
        if service_obj:
            form = EditServiceForm(request.POST, request.FILES, instance=service_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.author = request.user
                instance.save()
                # sweetify.toast(request, title='Service updated successfully', timer=5000, icon='success')
                return redirect('manage-services')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-services')
    return redirect('manage-services')


@login_required
@user_passes_test(is_staff)
def add_service(request):
    if request.method == 'POST':
        form = AddServiceForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.author = request.user
            instance.save()
            # sweetify.toast(request, title='Service added successfully', timer=5000, icon='success')
            return redirect('manage-services')
        else:
            for error in form.errors:
                # sweetify.toast(request, title=error, timer=5000, icon='error')
                return redirect('manage-services')
    return redirect('manage-services')


@login_required()
@user_passes_test(is_staff)
def delete_service(request, id):
    if request.method == 'POST':
        service = get_object_or_404(Service, id=id)
        service.delete()
        # sweetify.toast(request, title='Service deleted successfully', timer=5000, icon='success')
    return redirect('manage-services')


@login_required
@user_passes_test(is_staff)
def manage_terms(request):
    terms = TermsAndConditions.objects.all().first()
    form = TermsAndConditionsForm(instance=terms)
    if request.method == 'POST':
        form = TermsAndConditionsForm(request.POST, instance=terms)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Terms and Conditions updated successfully', timer=5000, icon='success')
            return redirect('manage-terms')
        else:
            return render(request, 'administration/manage_terms.html', {'form': form})
    return render(request, 'administration/manage_terms.html', {'form': form})


@login_required
@user_passes_test(is_staff)
def manage_privacy(request):
    privacy = PrivacyPolicy.objects.all().last()
    form = PrivacyPolicyForm(instance=privacy)
    if request.method == 'POST':
        form = PrivacyPolicyForm(request.POST, instance=privacy)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Privacy Policy updated successfully', timer=5000, icon='success')
            return redirect('manage-privacy')
        else:
            return render(request, 'administration/manage_privacy.html', {'form': form})
    return render(request, 'administration/manage_privacy.html', {'form': form})


@login_required()
@user_passes_test(is_staff)
def manage_randd(request):
    randd = StrategicRandD.objects.all().first()
    form = StrategicRandDForm(instance=randd)
    if request.method == 'POST':
        form = StrategicRandDForm(request.POST, instance=randd)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Strategic R&D updated successfully', timer=5000, icon='success')
            return redirect('manage-randd')
        else:
            return render(request, 'administration/manage_randd.html', {'form': form})
    return render(request, 'administration/manage_randd.html', {'form': form})


@login_required
@user_passes_test(is_staff)
def manage_products(request):
    products = Product.objects.all().order_by('title')
    product_page_header = ProductPageHeader.objects.all().first()
    forms = [EditProductForm(instance=product) for product in products]
    header_form = ProductPageHeaderForm(instance=product_page_header)
    if request.method == 'POST':
        form = ProductPageHeaderForm(request.POST, instance=product_page_header)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Product page header updated successfully', timer=5000, icon='success')
            return redirect('manage-products')
        else:
            return render(request, 'administration/manage_products.html',
                          {'forms': forms, 'header_form': header_form})
    return render(request, 'administration/manage_products.html',
                  {'products': products, 'forms': forms, 'header_form': header_form})


@login_required
@user_passes_test(is_staff)
def update_product(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        product_obj = get_object_or_404(Product, id=id)
        if product_obj:
            form = EditProductForm(request.POST, request.FILES, instance=product_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.added_by = request.user
                instance.save()
                # sweetify.toast(request, title='Product updated successfully', timer=5000, icon='success')
                return redirect('manage-products')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-products')
    return redirect('manage-products')


@login_required()
@user_passes_test(is_staff)
def manage_about(request):
    teams = Team.objects.all().order_by('name')
    team_page_header = AboutUsPageHeader.objects.all().first()
    forms = [EditTeamForm(instance=team) for team in teams]
    header_form = AboutUsPageHeaderForm(instance=team_page_header)
    if request.method == 'POST':
        form = AboutUsPageHeaderForm(request.POST, instance=team_page_header)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='About page header updated successfully', timer=5000, icon='success')
            return redirect('manage-about')
        else:
            return render(request, 'administration/manage_about_us.html',
                          {'forms': forms, 'header_form': header_form})
    return render(request, 'administration/manage_about_us.html',
                  {'teams': teams, 'forms': forms, 'header_form': header_form})


@login_required
@user_passes_test(is_staff)
def update_team(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        team_obj = get_object_or_404(Team, id=id)
        if team_obj:
            form = EditTeamForm(request.POST, request.FILES, instance=team_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.added_by = request.user
                instance.save()
                # sweetify.toast(request, title='Team updated successfully', timer=5000, icon='success')
                return redirect('manage-about')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-about')
    return redirect('manage-about')


@login_required
@user_passes_test(is_staff)
def manage_blogs(request):
    blogs = Blog.objects.all().order_by('-added_on')
    page = request.GET.get('page', 1)
    blogs = get_blog_filters(blogs, request.GET)
    pagination_dict = get_paginator(blogs, page)
    forms = [EditBlogForm(instance=blog) for blog in pagination_dict['current_page'].object_list]
    context = {'blogs': blogs, 'forms': forms}
    context.update(pagination_dict)
    return render(request, 'administration/manage_blog.html', context=context)


@login_required
@user_passes_test(is_staff)
def add_blog(request):
    if request.method == 'POST':
        form = AddBlogForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.added_by = request.user
            instance.save()
            return redirect('manage-blogs')
        else:
            return render(request, 'administration/manage_blog.html', {'form': form})
    form = AddBlogForm()
    return render(request, 'administration/add_blog.html', {'form': form})


@login_required
@user_passes_test(is_staff)
def update_blog(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        blog_obj = get_object_or_404(Blog, id=id)
        if blog_obj:
            form = EditBlogForm(request.POST, request.FILES, instance=blog_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.added_by = request.user
                instance.save()
                # sweetify.toast(request, title='Blog updated successfully', timer=5000, icon='success')
                return redirect('manage-blogs')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-blogs')
    return redirect('manage-blogs')


@login_required()
@user_passes_test(is_admin)
def delete_blog(request, id):
    blog = get_object_or_404(Blog, id=id)
    blog.delete()
    # sweetify.toast(request, title='Blog deleted successfully', timer=5000, icon='success')
    return redirect('manage-blogs')


@login_required
@user_passes_test(is_staff)
def manage_social_media(request):
    social_media = SocialMedia.objects.all().first()
    if request.method == 'POST':
        form = SocialMediaForm(request.POST, instance=social_media)
        if form.is_valid():
            instance = form.save()
            return redirect('manage-socials')
        else:
            return render(request, 'administration/manage_social_media.html', {'form': form})
    form = SocialMediaForm(instance=social_media)
    return render(request, 'administration/manage_social_media.html', {'form': form})


@login_required()
@user_passes_test(is_staff)
def manage_messages(request):
    messages = Message.objects.all().order_by('-added_on')
    page = request.GET.get('page', 1)
    messages = get_message_filters(messages, request.GET)
    pagination_dict = get_paginator(messages, page)
    context = {'messages': messages}
    context.update(pagination_dict)
    return render(request, 'administration/manage_messages.html', context=context)


@login_required()
@user_passes_test(is_admin)
def delete_message(request, id):
    blog = get_object_or_404(Message, id=id)
    blog.delete()
    # sweetify.toast(request, title='Message deleted successfully', timer=5000, icon='success')
    return redirect('manage-messages')


@login_required
@user_passes_test(is_staff)
def manage_events(request):
    events = Event.objects.all().order_by('-added_on')
    page = request.GET.get('page', 1)
    events = get_event_filters(events, request.GET)
    pagination_dict = get_paginator(events, page)
    forms = [EditEventForm(instance=event) for event in pagination_dict['current_page'].object_list]
    context = {'events': events, 'forms': forms}
    context.update(pagination_dict)
    return render(request, 'administration/manage_events.html', context=context)


@login_required
@user_passes_test(is_staff)
def update_event(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        event_obj = get_object_or_404(Event, id=id)
        if event_obj:
            form = EditEventForm(request.POST, request.FILES, instance=event_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.added_by = request.user
                instance.save()
                other_images = form.cleaned_data.get('other_images')
                if other_images:
                    EventImages.objects.filter(event=event_obj).delete()
                    for image in other_images:
                        EventImages.objects.create(image=image, event=event_obj)
                # sweetify.toast(request, title='Event updated successfully', timer=5000, icon='success')
                return redirect('manage-events')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-events')
    return redirect('manage-events')


@login_required
@user_passes_test(is_staff)
def add_events(request):
    if request.method == 'POST':
        form = AddEventForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.added_by = request.user
            instance.save()
            other_images = form.cleaned_data.get('other_images')
            if other_images:
                i = 1
                for image in other_images:
                    if i > 4:
                        break
                    EventImages.objects.create(image=image, event=instance)
                    i = i + 1
            return redirect('manage-events')
        else:
            return render(request, 'administration/add_event.html', {'form': form})
    form = AddEventForm()
    return render(request, 'administration/add_event.html', {'form': form})


@login_required()
@user_passes_test(is_staff)
def delete_event(request, id):
    event = get_object_or_404(Event, id=id)
    event.delete()
    # sweetify.toast(request, title='Event deleted successfully', timer=5000, icon='success')
    return redirect('manage-events')


@login_required()
@user_passes_test(is_admin)
def manage_operators(request):
    if request.method == 'POST':
        form = AddUserForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.is_active = True
            user.is_staff = True
            user.save()
            return redirect('manage-operators')
    users = User.objects.all().order_by('-created_at')
    page = request.GET.get('page', 1)
    pagination_dict = get_paginator(users, page)
    form = AddUserForm()
    forms = [EditUserForm(instance=user) for user in pagination_dict['current_page'].object_list]
    password_forms = [EditUserPasswordForm(instance=user) for user in pagination_dict['current_page'].object_list]
    context = {'users': users, 'forms': forms, 'password_forms': password_forms, 'form': form}
    context.update(pagination_dict)
    return render(request, 'administration/manage_operators.html', context=context)


@login_required()
@user_passes_test(is_admin)
def update_operator(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        user_obj = get_object_or_404(User, id=id)
        if user_obj:
            form = EditUserForm(request.POST, request.FILES, instance=user_obj)
            if form.is_valid():
                instance = form.save()
                # sweetify.toast(request, title='Operator updated successfully', timer=5000, icon='success')
                return redirect('manage-operators')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-operators')
    return redirect('manage-operators')


@login_required()
@user_passes_test(is_admin)
def update_operator_password(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        user_obj = get_object_or_404(User, id=id)
        if user_obj:
            form = EditUserPasswordForm(request.POST, request.FILES, instance=user_obj)
            if form.is_valid():
                password = form.cleaned_data['password']
                user_obj.set_password(password)
                user_obj.save()
                return redirect('manage-operators')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-operators')
        return redirect('manage-operators')


@login_required()
@user_passes_test(is_staff)
def logout_admin(request):
    logout(request)
    return redirect('admin_login')


@login_required()
@user_passes_test(is_staff)
def manage_careers(request):
    page = request.GET.get('page', 1)
    current_openings = CurrentOpening.objects.all().order_by('-created_at')
    job_applications = JobApplication.objects.all().order_by('-added_on')
    job_applications = get_application_filters(job_applications, request.GET)
    pagination_dict = get_paginator(job_applications, page)
    forms = [EditCurrentOpeningForm(instance=co) for co in current_openings]
    context = {'current_openings': current_openings, 'forms': forms}
    context.update(pagination_dict)
    return render(request, 'administration/manage_carrers.html', context=context)


@login_required
@user_passes_test(is_staff)
def update_co(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        co_obj = get_object_or_404(CurrentOpening, id=id)
        if co_obj:
            form = EditCurrentOpeningForm(request.POST, request.FILES, instance=co_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.added_by = request.user
                instance.save()
                # sweetify.toast(request, title='Current Opening updated successfully', timer=5000, icon='success')
                return redirect('manage-careers')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-careers')
    return redirect('manage-careers')


@login_required()
@user_passes_test(is_staff)
def resume(request, id):
    application = get_object_or_404(JobApplication, id=id)
    return FileResponse(application.resume)


@login_required()
@user_passes_test(is_staff)
def delete_application(request, id):
    application = get_object_or_404(JobApplication, id=id)
    application.delete()
    return redirect('manage-careers')


@login_required
@user_passes_test(is_staff)
def manage_stakeholders(request):
    stakeholders = Stakeholder.objects.all().order_by('title')
    stakeholder_page_header = StakeholderPageHeader.objects.all().first()
    forms = [EditStakeHolderForm(instance=stakeholder) for stakeholder in stakeholders]
    header_form = StakeHolderPageHeaderForm(instance=stakeholder_page_header)
    add_stakeholder_form = AddStakeHolderForm()
    if request.method == 'POST':
        form = StakeHolderPageHeaderForm(request.POST, instance=stakeholder_page_header)
        if form.is_valid():
            form.save()
            # sweetify.toast(request, title='Stake holder page header updated successfully', timer=5000, icon='success')
            return redirect('manage-stakeholders')
        else:
            return render(request, 'administration/manage_stakeholders.html',
                          {'forms': forms, 'header_form': header_form, 'add_stakeholder_form': add_stakeholder_form, })
    return render(request, 'administration/manage_stakeholders.html',
                  {'stakeholders': stakeholders, 'forms': forms, 'header_form': header_form,
                   'add_stakeholder_form': add_stakeholder_form, })


@login_required
@user_passes_test(is_staff)
def update_stakeholder(request):
    if request.method == 'POST':
        id = request.POST.get('id_for_ref')
        service_obj = get_object_or_404(Stakeholder, id=id)
        if service_obj:
            form = EditStakeHolderForm(request.POST, request.FILES, instance=service_obj)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.author = request.user
                instance.save()
                # sweetify.toast(request, title='Stakeholder updated successfully', timer=5000, icon='success')
                return redirect('manage-stakeholders')
            else:
                for error in form.errors:
                    # sweetify.toast(request, title=error, timer=5000, icon='error')
                    return redirect('manage-stakeholders')
    return redirect('manage-stakeholders')


@login_required
@user_passes_test(is_staff)
def add_stakeholder(request):
    if request.method == 'POST':
        form = AddStakeHolderForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.author = request.user
            instance.save()
            # sweetify.toast(request, title='Stakeholder added successfully', timer=5000, icon='success')
            return redirect('manage-stakeholders')
        else:
            for error in form.errors:
                # sweetify.toast(request, title=error, timer=5000, icon='error')
                return redirect('manage-stakeholders')
    return redirect('manage-stakeholders')


@login_required()
@user_passes_test(is_staff)
def delete_stakeholders(request, id):
    if request.method == 'POST':
        service = get_object_or_404(Stakeholder, id=id)
        service.delete()
        # sweetify.toast(request, title='Stakeholder deleted successfully', timer=5000, icon='success')
    return redirect('manage-stakeholders')


@login_required()
@user_passes_test(is_staff)
def notifications(request):
    return render(request, 'administration/notifications.html',
                  {'notifications': Notification.objects.all().order_by('-created_at')})


@login_required()
@user_passes_test(is_staff)
def clear_notifications(request):
    Notification.objects.all().delete()
    return redirect('notifications')


def forget_password(request):
    form = ForgetPasswordForm()
    if request.method == 'POST':
        form = ForgetPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            otp = random.randint(1000, 9999)
            print('Your OTP is: ', otp)
            request.session.update({'otp': otp, 'email': email})
            return redirect('otp-verification')
            # send_mail('Forget password', f'Your otp to reset password is {otp}', recipient_list=[user.email])
        else:
            return render(request, 'administration/forget_password.html', {'form': form})
    return render(request, 'administration/forget_password.html', context={'form': form})


def otp_verification(request):
    otp = request.session.pop('otp', None)
    email = request.session.pop('email', None)
    if not otp or not email:
        return redirect('forget-password')
    key = get_random_secret_key()
    request.session.update({'key': key})
    form = OTPForm(key=key)
    if request.method == 'POST':
        form = OTPForm(request.POST)
        if form.is_valid():
            otp1 = form.cleaned_data.get('otp1')
            otp2 = form.cleaned_data.get('otp2')
            otp3 = form.cleaned_data.get('otp3')
            otp4 = form.cleaned_data.get('otp4')
            key = form.cleaned_data.get('secret_key')
            if not key or not request.session.get('key'):
                return redirect('forget-password')
            if not key == request.session.get('key'):
                return redirect('forget-password')
            _otp = f"{otp1}{otp2}{otp3}{otp4}"
            if not _otp == str(otp):
                form.add_error(None, "Invalid OTP")
                request.session.update({'otp': otp, 'email': email})
                return render(request, 'administration/otp_verification.html', {'form': form})
            request.session.update({'otp_verification': True, 'email': email})
            return redirect('reset-password')
        else:
            request.session.update({'otp': otp, 'email': email})
            return render(request, 'administration/otp_verification.html', {'form': form})
    return render(request, 'administration/otp_verification.html', {'form': form})


def reset_password(request):
    pass
