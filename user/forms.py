from django import forms

from administration.models import Message, JobApplication, CurrentOpening


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter Name here'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter Email here'}),
            'contact_number': forms.TextInput(
                attrs={'placeholder': 'Enter Contact Number here', 'oninput': 'numberCheck(this)'}),
            'message': forms.Textarea(attrs={'placeholder': 'Enter Message here'}),
        }


class ApplicationForm(forms.ModelForm):
    opening = forms.ModelChoiceField(queryset=CurrentOpening.objects.filter(hide=False), initial="",
                                     widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = JobApplication
        fields = ['name', 'email', 'contact_number', 'linkedin_url', 'website', 'opening', 'other_social_media',
                  'resume']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter Name here'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter email address here'}),
            'contact_number': forms.TextInput(
                attrs={'placeholder': 'Enter Contact Number here', 'oninput': 'numberCheck(this)'}),
            'linkedin_url': forms.URLInput(attrs={'placeholder': 'Enter link here'}),
            'website': forms.URLInput(attrs={'placeholder': 'Enter link here'}),
            'other_social_media': forms.URLInput(attrs={'placeholder': 'Enter link here'}),
            'resume': forms.FileInput(attrs={'accept': '.pdf, .doc, .docx', 'style': 'display:none;', 'id':'careersResume'}),
        }
