from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'

    #  Email validation (extra safety)
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if "@gmail.com" not in email:
            raise forms.ValidationError("Sirf Gmail allowed hai!")
        return email

    #  Phone validation
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        if not phone.isdigit():
            raise forms.ValidationError("Phone sirf numbers honi chahiye")

        if len(phone) != 11:
            raise forms.ValidationError("Phone number 11 digits ka hona chahiye")

        return phone