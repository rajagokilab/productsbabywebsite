from django import forms

class ContactForm(forms.Form):
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "w-full border-b-2 border-customBlue focus:outline-none focus:border-deepBlue bg-transparent py-2 text-sm"
        })
    )
    last_name = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "w-full border-b-2 border-customBlue focus:outline-none focus:border-deepBlue bg-transparent py-2 text-sm"
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "w-full border-b-2 border-customBlue focus:outline-none focus:border-deepBlue bg-transparent py-2 text-sm"
        })
    )
    phone_number = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "w-full border-b-2 border-customBlue focus:outline-none focus:border-deepBlue bg-transparent py-2 text-sm"
        })
    )
    subject = forms.ChoiceField(
        choices=[
            ("General Inquiry", "General Inquiry"),
            ("Call Request", "Call Request"),
            ("Complaint", "Complaint"),
            ("Information", "Information")
        ],
        widget=forms.RadioSelect(attrs={
            "class": "mr-2 accent-customBlue"
        })
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            "placeholder": "Write your message..",
            "class": "w-full border-b-2 border-customBlue focus:outline-none focus:border-deepBlue bg-transparent py-2 text-sm resize-none"
        })
    )
