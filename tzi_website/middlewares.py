from django.core.cache import cache
from django.http import HttpResponseForbidden

from tzi_website import settings


class BruteForceProtectionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.path == 'otp-verification' and request.method == "POST":
            ip_address = request.META.get("REMOTE_ADDR")
            cache_key = f"login_attempts:{ip_address}"
            login_attempts = cache.get(cache_key, 0)
            if response.status_code != 200:
                cache.set(cache_key, login_attempts + 1, timeout=settings.BRUTE_FORCE_TIMEOUT)
            if login_attempts >= settings.BRUTE_FORCE_THRESHOLD:
                return HttpResponseForbidden(
                    f"Too many attempts. Please try again later after {settings.BRUTE_FORCE_TIMEOUT // 60} minutes."
                )

        return response
