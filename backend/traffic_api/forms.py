# backend/traffic_api/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
# Change this line:
# from .models import UserProfile 
# To this:
from .models import UserProfile, USER_ROLES # <--- IMPORT THE CONSTANT

class CustomUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(
        # Change this line to use the imported constant directly:
        choices=USER_ROLES, 
        label='Select Your Role',
        widget=forms.Select(attrs={'class': 'w-full p-2 border rounded'})
    )

    class Meta(UserCreationForm.Meta):
        # We are just inheriting the fields from the default User model
        fields = UserCreationForm.Meta.fields 

    def save(self, commit=True):
        # 1. Save the basic Django User
        user = super().save(commit=False)
        if commit:
            user.save()
        
        # 2. Create the corresponding UserProfile and link it
        role = self.cleaned_data.get('role')
        UserProfile.objects.create(user=user, role=role)
        
        return user