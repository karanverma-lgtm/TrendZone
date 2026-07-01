from administration.models import SocialMedia


def social_media_context(request):
    social_media = SocialMedia.objects.all().first()
    return {'social_media': social_media}
