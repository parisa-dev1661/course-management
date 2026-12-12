
from django import forms
from .models import Course, CourseSession


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'title',
            'description',
            'instructor',
            'capacity',
            'fee',
            'schedule',
        ]

        labels = {
            'title': 'عنوان دوره',
            'description': 'توضیحات دوره',
            'instructor': 'نام مدرس',
            'capacity': 'ظرفیت دوره',
            'fee': 'هزینه دوره',
            'schedule': 'زمان برگزاری',
        }

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'مثلاً آموزش پیشرفته Django'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'توضیحات دوره را وارد کنید'
            }),
            'instructor': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام مدرس'
            }),
            'capacity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': 'ظرفیت دانشجویان'
            }),
            'fee': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'placeholder': 'هزینه به تومان'
            }),
            'schedule': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'مثلاً شنبه و دوشنبه ساعت ۱۰'
            }),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()

        if len(title) < 3:
            raise forms.ValidationError(
                'عنوان دوره باید حداقل ۳ کاراکتر باشد.'
            )

        return title

    def clean_instructor(self):
        instructor = self.cleaned_data['instructor'].strip()

        if len(instructor) < 3:
            raise forms.ValidationError(
                'نام مدرس باید حداقل ۳ کاراکتر باشد.'
            )

        return instructor

    def clean_capacity(self):
        capacity = self.cleaned_data['capacity']

        if capacity < 1:
            raise forms.ValidationError(
                'ظرفیت دوره باید حداقل یک نفر باشد.'
            )

        return capacity

    def clean_fee(self):
        fee = self.cleaned_data['fee']

        if fee < 0:
            raise forms.ValidationError(
                'هزینه دوره نمی‌تواند منفی باشد.'
            )

        return fee


class CourseSessionForm(forms.ModelForm):

    class Meta:
        model = CourseSession

        fields = [
            'title',
            'description',
            'date',
            'duration',
        ]

        labels = {
            'title': 'عنوان جلسه',
            'description': 'توضیحات جلسه',
            'date': 'تاریخ و ساعت برگزاری',
            'duration': 'مدت جلسه (دقیقه)',
        }

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'مثلاً جلسه اول: آشنایی با Django'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'توضیحات جلسه'
            }),
            'date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }, format='%Y-%m-%dT%H:%M'),
            'duration': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': 'مدت جلسه به دقیقه'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['date'].input_formats = [
            '%Y-%m-%dT%H:%M'
        ]
