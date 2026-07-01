from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse

from administration.models import Product, Blog


class StaticViewSitemap(Sitemap):
    def items(self):
        return ['index', 'about', 'contact', 'careers', 'faq', 'our-process', 'csr', 'services', 'terms', 'blogs',
                'privacy', 'events', 'stakeholders', 'strategic-randd']

    def location(self, item):
        return reverse(item)


class ProductsSitemap(Sitemap):
    def items(self):
        return Product.objects.all()


class BlogsSitemap(Sitemap):
    def items(self):
        return Blog.objects.all()
