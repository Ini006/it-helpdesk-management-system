import django.forms as forms
from .models import Ticket
from .models import TicketUpdate

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['title', 'description', 'category', 'priority', 'attachment']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Wifi not connecting'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe the issue in detail...'}),
        }

class TicketUpdateForm(forms.ModelForm):
    class Meta:
        model = TicketUpdate
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Type an update...', 'rows': 4}),
        }