from django.urls import path

from user import views
from django.contrib.sitemaps.views import sitemap
from user.sitemaps import StaticViewSitemap, ProductsSitemap, BlogsSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'products': ProductsSitemap,
    'blogs': BlogsSitemap,
}
urlpatterns = [
    path('', views.index, name='index'),
    path('about-us/', views.about, name='about'),
    path('contact-us/', views.contact_us, name='contact'),
    path('frequently-asked-questions/', views.faq, name='faq'),
    path('our-process/', views.process, name='our-process'),
    path('product/<str:title>/', views.product_page, name='product'),
    path('corporate-social-responsibility/', views.csr, name='csr'),
    path('our-services/', views.our_services, name='services'),
    path('blogs/', views.blogs_page, name='blogs'),
    path('blog/<str:slug>', views.blog_detail, name='blog-detail'),
    path('terms-and-conditions/', views.terms_view, name='terms'),
    path('privacy-policy/', views.privacy_view, name='privacy'),
    path('careers/', views.careers_view, name='careers'),
    path('events/', views.events_page, name='events'),
    path('sitemap.xml/', sitemap, {'sitemaps': sitemaps}),
    path('stakeholders/', views.stakeholders_page, name='stakeholders'),
    path('strategic-research-and-development/', views.strategic_randd, name='strategic-randd'),
]
