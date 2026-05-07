from django import forms

from newapp.models import Student, Collage


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ('name', "phone", 'email')

class Collageform(forms.ModelForm):
    class Meta:
        model = Collage
        fields = ('name','place','gender')