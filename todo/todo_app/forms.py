from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['task', 'deadline', 'priority']
        widgets = {
            'task': forms.TextInput(attrs={'placeholder': 'Enter task...'}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'priority': forms.Select(),
        }
