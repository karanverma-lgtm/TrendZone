import os

from django.conf import settings
from django.core.paginator import Paginator
from django.utils.crypto import get_random_string


def upload_testimonial_image(instance, filename):
    return os.path.join('testimonial', str(instance.id) + "." + filename.split(".")[-1])


def upload_service_image(instance, filename):
    return os.path.join('services', str(instance.id) + "." + filename.split(".")[-1])


def upload_team_image(instance, filename):
    return os.path.join('public', str(instance.id) + "." + filename.split(".")[-1])


def upload_blog_image(instance, filename):
    return os.path.join('public', str(instance.id) + "." + filename.split(".")[-1])


def get_pages(object_list, total_pages, page_number):
    pages = []
    if not object_list.has_previous():
        for i, number in enumerate(range(total_pages)):
            if i == 3:
                break
            pages.append(number + 1)

    elif not object_list.has_next():
        for i, number in enumerate(list(reversed(range(total_pages)))):
            if i == 3:
                break
            pages.insert(0, number + 1)

    else:
        number = int(page_number)
        pages.append(number - 1)
        pages.append(number)
        pages.append(number + 1)

    return pages


def get_paginator(queryset, page):
    per_page = settings.PER_PAGE_BLOG
    pagination = Paginator(queryset, per_page)
    current_page = pagination.get_page(page)
    empty_page_count = 0
    if len(current_page.object_list) < per_page:
        empty_page_count = per_page - len(current_page.object_list)
    empty_list = list(range(empty_page_count))
    empty_list = [len(current_page.object_list) + x + 1 for x in empty_list]
    total_pages = pagination.num_pages
    pages = get_pages(current_page, total_pages, page)
    page_number = int(page)
    s_no_base_value = int(pagination.per_page) * (int(page_number) - 1)

    return {'s_no_base_value': s_no_base_value, 'empty_list': empty_list, 'pages': pages, 'current_page': current_page,
            'page_number': page_number}


def get_blog_filters(queryset, get_request):
    start_date = get_request.get('start_date', None)
    end_date = get_request.get('end_date', None)
    search = get_request.get('search', None)
    if start_date:
        queryset = queryset.filter(added_on__gte=start_date)
    if end_date:
        queryset = queryset.filter(added_on__lte=end_date)
    if not search is None:
        queryset = queryset.filter(title__icontains=search) | queryset.filter(
            writer__icontains=search)

    return queryset

def get_event_filters(queryset, get_request):
    start_date = get_request.get('start_date', None)
    end_date = get_request.get('end_date', None)
    search = get_request.get('search', None)
    if start_date:
        queryset = queryset.filter(event_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(event_date__lte=end_date)
    if not search is None:
        queryset = queryset.filter(title__icontains=search) | queryset.filter(
            location__icontains=search)

    return queryset


def get_message_filters(queryset, get_request):
    start_date = get_request.get('start_date', None)
    end_date = get_request.get('end_date', None)
    search = get_request.get('search', None)
    if start_date:
        queryset = queryset.filter(added_on__gte=start_date)
    if end_date:
        queryset = queryset.filter(added_on__lte=end_date)
    if not search is None:
        queryset = queryset.filter(name__icontains=search) | queryset.filter(
            email__icontains=search) | queryset.filter(
            contact_number__icontains=search) | queryset.filter(
            message__icontains=search)

    return queryset


def get_application_filters(queryset, get_request):
    start_date = get_request.get('start_date', None)
    end_date = get_request.get('end_date', None)
    search = get_request.get('search', None)
    if start_date:
        queryset = queryset.filter(added_on__gte=start_date)
    if end_date:
        queryset = queryset.filter(added_on__lte=end_date)
    if not search is None:
        queryset = queryset.filter(name__icontains=search) | queryset.filter(email__icontains=search) | queryset.filter(
            contact_number__icontains=search) | queryset.filter(opening__title__icontains=search)
    return queryset


def get_random_secret_key():
    """
    Return a 50 character random string usable as a SECRET_KEY setting value.
    """
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*(-_=+)'
    return get_random_string(50, chars)
