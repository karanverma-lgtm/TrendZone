from cities_light.models import Country, Region
from django import forms

from administration.models import Testimonial, Faq, ProcessPageHeaders, Process, CSR, ServicePageHeader, Service, \
    TermsAndConditions, PrivacyPolicy, StrategicRandD, Product, ProductPageHeader, AboutUsPageHeader, Team, Blog, \
    SocialMedia, User, CurrentOpening, Event, StakeholderPageHeader, Stakeholder


class LoginForm(forms.Form):
    email = forms.EmailField(required=True, label="Email",
                             widget=forms.EmailInput(attrs={'placeholder': 'Enter Email address', 'id': 'loginEmail'}))
    password = forms.CharField(required=True, label="Password",
                               widget=forms.PasswordInput(attrs={'placeholder': 'Enter Password', 'id': 'loginPasswd'}))


class EditTestimonialForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Testimonial
        fields = ['hide', 'title', 'description', 'image', 'id_for_ref']

        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'reviewName'}),
            'description': forms.Textarea(attrs={'placeholder': 'Enter Description', 'id': 'reviewDesc'}),
            'image': forms.FileInput(attrs={'id': 'editProductImgs', 'onChange': 'editNameDom()',
                                            'accept': 'image/png, image/jpeg image/jpg, image/webp'}),
            'hide': forms.CheckboxInput(attrs={'id': 'reviewDisable'})
        }

    def __init__(self, *args, **kwargs):
        super(EditTestimonialForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class FaqForm(forms.ModelForm):
    class Meta:
        model = Faq
        fields = [
            'title', 'short_description', 'page_content'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'faqPageTitle'}),
            'short_description': forms.TextInput(
                attrs={'placeholder': 'Enter Short Description', 'id': 'faqShortDesc'}),
            'page_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'faqContent', 'class': 'summernoteInit'})
        }


class ProcessPageHeadersForm(forms.ModelForm):
    class Meta:
        model = ProcessPageHeaders
        fields = ['title', 'short_description', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'processTitle'}),
            'short_description': forms.TextInput(
                attrs={'placeholder': 'Enter Short Description', 'id': 'processShortDesc'}),
            'page_content': forms.Textarea(attrs={'placeholder': 'Enter Page Content', 'id': 'processContent'})
        }


class EditProcessForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Process
        fields = ['step_title', 'page_content', 'testimonial_heading', 'testimonial', 'id_for_ref']
        widgets = {
            'step_title': forms.TextInput(attrs={'placeholder': 'Enter Step Title', 'id': 'processPageTitle'}),
            'page_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'processPageContent', 'class': 'summernoteInit'}),
            'testimonial_heading': forms.TextInput(
                attrs={'placeholder': 'Enter Testimonial Heading', 'id': 'processReviewHead'}),
            'testimonial': forms.Textarea(attrs={'placeholder': 'Enter Testimonial', 'id': 'processReview'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditProcessForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class CSRForm(forms.ModelForm):
    class Meta:
        model = CSR
        fields = ['title', 'sub_heading', 'short_description', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'csrPageTitle'}),
            'sub_heading': forms.TextInput(attrs={'placeholder': 'Enter Sub-heading', 'id': 'csrSubhead'}),
            'short_description': forms.TextInput(
                attrs={'placeholder': 'Enter Short Description', 'id': 'csrShortDesc'}),
            'page_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'csrContent', 'class': 'summernoteInit'})
        }


class ServicePageHeaderForm(forms.ModelForm):
    class Meta:
        model = ServicePageHeader
        fields = ['title', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'serviceTitle'}),
            'page_content': forms.Textarea(attrs={'placeholder': 'Enter Page Content', 'id': 'serviceContent'})
        }


class EditServiceForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Service
        fields = ['title', 'service_content', 'image', 'id_for_ref']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'servicePageTitle'}),
            'service_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'servicePageContent', 'class': 'summernoteInit'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditServiceForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class AddServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'service_content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'servicePageTitle'}),
            'service_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'servicePageContent', 'class': 'summernoteInit'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }


class StakeHolderPageHeaderForm(forms.ModelForm):
    class Meta:
        model = StakeholderPageHeader
        fields = ['title', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'stakeholderTitle'}),
            'page_content': forms.Textarea(attrs={'placeholder': 'Enter Page Content', 'id': 'stakeholderContent'})
        }


class EditStakeHolderForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Stakeholder
        fields = ['title', 'stakeholder_content', 'image', 'id_for_ref']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'stakeholderPageTitle'}),
            'stakeholder_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'stakeholderPageContent', 'class': 'summernoteInit'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs', 'type': 'file',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditStakeHolderForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class AddStakeHolderForm(forms.ModelForm):
    class Meta:
        model = Stakeholder
        fields = ['title', 'stakeholder_content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'stakeholderPageTitle'}),
            'stakeholder_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'stakeholderPageContent', 'class': 'summernoteInit'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }


class TermsAndConditionsForm(forms.ModelForm):
    class Meta:
        model = TermsAndConditions
        fields = ['title', 'short_description', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'tncPageTitle'}),
            'short_description': forms.TextInput(
                attrs={'placeholder': 'Enter Short Description', 'id': 'tncShortDesc'}),
            'page_content': forms.Textarea(attrs={'class': 'summernoteInit', 'id': 'tncContent'})
        }


class PrivacyPolicyForm(forms.ModelForm):
    class Meta:
        model = PrivacyPolicy
        fields = ['title', 'short_description', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'privacyPageTitle'}),
            'short_description': forms.TextInput(
                attrs={'placeholder': 'Enter Short Description', 'id': 'privacyShortDesc'}),
            'page_content': forms.Textarea(attrs={'class': 'summernoteInit', 'id': 'privacyContent'})
        }


class StrategicRandDForm(forms.ModelForm):
    class Meta:
        model = StrategicRandD
        fields = ['title', 'short_description', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'rndPageTitle'}),
            'short_description': forms.TextInput(
                attrs={'placeholder': 'Enter Short Description', 'id': 'rndShortDesc'}),
            'page_content': forms.Textarea(attrs={'class': 'summernoteInit', 'id': 'rndContent'})
        }


class ProductPageHeaderForm(forms.ModelForm):
    class Meta:
        model = ProductPageHeader
        fields = ['title', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'productTitle'}),
            'page_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'productContent', 'class': 'summernoteInit'}),
        }


class EditProductForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Product
        fields = ['category_name', 'content', 'id_for_ref']
        widgets = {
            'category_name': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'servicePageTitle'}),
            'content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'servicePageContent', 'class': 'summernoteInit'}),
            'image': forms.FileInput(
                attrs={'style': 'display: none;', 'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditProductForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class AboutUsPageHeaderForm(forms.ModelForm):
    class Meta:
        model = AboutUsPageHeader
        fields = ['title', 'page_content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Title', 'id': 'aboutTitle'}),
            'page_content': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'aboutContent', 'class': 'summernoteInit'}),
        }


class EditTeamForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Team
        fields = ['name', 'image', 'description', 'id_for_ref']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter Name', 'id': 'teamTitle'}),
            'description': forms.Textarea(
                attrs={'placeholder': 'Enter Page Content', 'id': 'teamContent', 'class': 'summernoteInit'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditTeamForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class AddBlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'writer', 'content', 'image', 'subtitle']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Blog Title', 'id': 'blogTitle'}),
            'subtitle': forms.TextInput(attrs={'placeholder': 'Enter Blog SubTitle', 'id': 'blogSubtitle'}),
            'writer': forms.TextInput(attrs={'placeholder': "Enter Writer's Name", 'id': 'blogWriterName'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
            'content': forms.Textarea(attrs={'id': 'detailedDesc', 'class': 'summernoteInit'}),
        }


class EditBlogForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Blog
        fields = ['title', 'subtitle', 'writer', 'content', 'image', 'id_for_ref']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Blog Title', 'id': 'blogTitle'}),
            'subtitle': forms.TextInput(attrs={'placeholder': 'Enter Blog SubTitle', 'id': 'blogSubtitle'}),
            'writer': forms.TextInput(attrs={'placeholder': "Enter Writer's Name", 'id': 'blogWriterName'}),
            'image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
            'content': forms.Textarea(attrs={'id': 'detailedDesc', 'class': 'summernoteInit'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditBlogForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class SocialMediaForm(forms.ModelForm):
    country = forms.ModelChoiceField(queryset=Country.objects.all(), initial="Select Country",
                                     widget=forms.Select(attrs={'class': 'form-select', 'id': 'selectCountry'}))
    state = forms.ModelChoiceField(queryset=Region.objects.all(), initial="Select State",
                                   widget=forms.Select(attrs={'class': 'form-select', 'id': 'selectState'}))

    class Meta:
        model = SocialMedia
        fields = ['linkedin_url', 'facebook_url', 'twitter_url', 'instagram_url', 'linkedin', 'facebook', 'twitter',
                  'instagram', 'hide_linkedin', 'hide_facebook', 'hide_twitter', 'hide_instagram', 'email',
                  'hide_email', 'contact_number', 'hide_contact_number', 'address', 'hide_address', 'pincode',
                  'country', 'state', 'google_maps_url']
        widgets = {
            'linkedin_url': forms.URLInput(attrs={'placeholder': 'Add URL'}),
            'linkedin': forms.TextInput(attrs={'placeholder': 'Add handle here'}),
            'facebook': forms.TextInput(attrs={'placeholder': 'Add handle here'}),
            'facebook_url': forms.URLInput(attrs={'placeholder': 'Add URL'}),
            'twitter': forms.TextInput(attrs={'placeholder': 'Add handle here'}),
            'twitter_url': forms.URLInput(attrs={'placeholder': 'Add URL'}),
            'instagram': forms.TextInput(attrs={'placeholder': 'Add handle here'}),
            'instagram_url': forms.URLInput(attrs={'placeholder': 'Add URL'}),
            'hide_linkedin': forms.CheckboxInput(),
            'hide_facebook': forms.CheckboxInput(),
            'hide_twitter': forms.CheckboxInput(),
            'hide_instagram': forms.CheckboxInput(),
            'hide_email': forms.CheckboxInput(),
            'hide_contact_number': forms.CheckboxInput(),
            'hide_address': forms.CheckboxInput(),
            'email': forms.EmailInput(attrs={'placeholder': 'Add mail ID here', 'id': 'email'}),
            'contact_number': forms.TextInput(
                attrs={'placeholder': 'Add contact number here', 'oninput': 'numberCheck(this)'}),
            'address': forms.TextInput(attrs={'placeholder': 'Add address here'}),
            'google_maps_url': forms.URLInput(attrs={'placeholder': 'Google Map Link'}),
            'pincode': forms.TextInput(attrs={'placeholder': 'Pincode'}),
        }


class EditUserForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = User
        fields = ['full_name', 'email', 'is_active', 'phone', 'id_for_ref']
        widgets = {
            'phone': forms.TextInput(attrs={'placeholder': 'Enter Contact Number', 'oninput': 'numberCheck(this)'}),
        }

    def __init__(self, *args, **kwargs):
        super(EditUserForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class AddUserForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput(), required=True)

    class Meta:
        model = User
        fields = ['full_name', 'email', 'is_active', 'phone', 'password', 'confirm_password']
        widgets = {
            'phone': forms.TextInput(attrs={'placeholder': 'Enter Contact Number', 'oninput': 'numberCheck(this)'}),
        }

    def clean(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        if not password and not confirm_password:
            raise forms.ValidationError('Please enter both password and confirmation password')
        if password != confirm_password:
            raise forms.ValidationError('Passwords do not match')
        return self.cleaned_data


class EditUserPasswordForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput(), required=True)
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = User
        fields = ['password', 'confirm_password', 'id_for_ref']

    def clean(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        if not password and not confirm_password:
            raise forms.ValidationError('Please enter both password and confirmation password')
        if password != confirm_password:
            raise forms.ValidationError('Passwords do not match')
        return self.cleaned_data

    def __init__(self, *args, **kwargs):
        super(EditUserPasswordForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class EditCurrentOpeningForm(forms.ModelForm):
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = CurrentOpening
        fields = ['title', 'job_description', 'hide', 'id_for_ref']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter title'}),
            'job_description': forms.Textarea(
                attrs={'class': 'summernoteInit', 'id': 'openingDesc'}),
            'hide': forms.CheckboxInput(),
        }

    def __init__(self, *args, **kwargs):
        super(EditCurrentOpeningForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = [single_file_clean(data, initial)]
        return result


class AddEventForm(forms.ModelForm):
    other_images = MultipleFileField()

    class Meta:
        model = Event
        fields = ['title', 'location', 'event_date', 'banner_image', 'other_images']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Event Title'}),
            'location': forms.TextInput(attrs={'placeholder': 'Enter Event Location', }),
            'event_date': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date', 'placeholder': 'Enter Event Date'}),
            'banner_image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        other_images = cleaned_data.get('other_images')
        if not len(other_images) == 4:
            raise forms.ValidationError('Too many images')
        return cleaned_data


class EditEventForm(forms.ModelForm):
    other_images = MultipleFileField(required=False)
    id_for_ref = forms.CharField(widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Event
        fields = ['title', 'location', 'event_date', 'banner_image', 'other_images', 'id_for_ref']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter Event Title'}),
            'location': forms.TextInput(attrs={'placeholder': 'Enter Event Location', }),
            'event_date': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date', 'placeholder': 'Enter Event Date'}),
            'banner_image': forms.FileInput(
                attrs={'id': 'productImgs',
                       'accept': 'image/png, image/jpeg image/jpg, image/webp', 'onchange': 'nameDom()'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        other_images = cleaned_data.get('other_images')
        if not len(other_images) == 4:
            raise forms.ValidationError('Too many images')
        return cleaned_data

    def __init__(self, *args, **kwargs):
        super(EditEventForm, self).__init__(*args, **kwargs)
        self.fields['id_for_ref'].initial = self.instance.id


class ForgetPasswordForm(forms.Form):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Enter Email address'}))

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        qs = User.objects.filter(email=email)
        if not qs.exists():
            raise forms.ValidationError('Email address not found')
        user = qs.first()
        if not user:
            raise forms.ValidationError('No such user')
        if not user.is_superuser:
            raise forms.ValidationError('You are authorized to perform this action')
        return cleaned_data


class OTPForm(forms.Form):
    otp1 = forms.IntegerField(required=True, max_value=9, widget=forms.NumberInput(
        attrs={'class': 'ap-otp-input', 'maxlength': 1, 'data-index': 0}))
    otp2 = forms.IntegerField(required=True, max_value=9, widget=forms.NumberInput(
        attrs={'class': 'ap-otp-input', 'maxlength': 1, 'data-index': 1}))
    otp3 = forms.IntegerField(required=True, max_value=9, widget=forms.NumberInput(
        attrs={'class': 'ap-otp-input', 'maxlength': 1, 'data-index': 2}))
    otp4 = forms.IntegerField(required=True, max_value=9, widget=forms.NumberInput(
        attrs={'class': 'ap-otp-input', 'maxlength': 1, 'data-index': 3}))
    secret_key = forms.CharField(required=True, widget=forms.HiddenInput())

    def __init__(self, *args, **kwargs):
        key = kwargs.pop('key')
        super(OTPForm, self).__init__(*args, **kwargs)
        self.fields['secret_key'].initial = key