from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, UserProfile, Property, PropertyInquiry

class CustomUserCreationForm(UserCreationForm):
    """Custom user registration form"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    user_type = forms.ChoiceField(choices=UserProfile.USER_TYPES, required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                user_type=self.cleaned_data['user_type']
            )
        return user

class PropertySearchForm(forms.Form):
    """Property search form"""
    SORT_CHOICES = (
        ('-created_at', 'Newest First'),
        ('created_at', 'Oldest First'),
        ('price', 'Price: Low to High'),
        ('-price', 'Price: High to Low'),
        ('square_feet', 'Size: Small to Large'),
        ('-square_feet', 'Size: Large to Small'),
    )
    
    query = forms.CharField(
        max_length=200, 
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Search by city, address, or keywords...',
            'class': 'form-control'
        })
    )
    
    property_type = forms.ChoiceField(
        choices=[('', 'Any Type')] + Property.PROPERTY_TYPES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    listing_type = forms.ChoiceField(
        choices=[('', 'Any')] + Property.LISTING_TYPES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    min_price = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Min Price',
            'class': 'form-control'
        })
    )
    
    max_price = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Max Price',
            'class': 'form-control'
        })
    )
    
    bedrooms = forms.IntegerField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Min Bedrooms',
            'class': 'form-control'
        })
    )
    
    bathrooms = forms.DecimalField(
        max_digits=3,
        decimal_places=1,
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Min Bathrooms',
            'class': 'form-control',
            'step': '0.5'
        })
    )
    
    min_sqft = forms.IntegerField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Min Sq Ft',
            'class': 'form-control'
        })
    )
    
    sort_by = forms.ChoiceField(
        choices=SORT_CHOICES,
        required=False,
        initial='-created_at',
        widget=forms.Select(attrs={'class': 'form-control'})
    )

class PropertyForm(forms.ModelForm):
    """Property creation/editing form"""
    features = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'Enter features separated by commas (e.g., Pool, Garage, Fireplace)',
            'class': 'form-control'
        }),
        required=False,
        help_text='Separate features with commas'
    )
    
    class Meta:
        model = Property
        fields = [
            'title', 'description', 'property_type', 'listing_type',
            'price', 'address', 'city', 'state', 'zip_code',
            'bedrooms', 'bathrooms', 'square_feet', 'lot_size',
            'year_built', 'garage_spaces', 'features'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'property_type': forms.Select(attrs={'class': 'form-control'}),
            'listing_type': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'zip_code': forms.TextInput(attrs={'class': 'form-control'}),
            'bedrooms': forms.NumberInput(attrs={'class': 'form-control'}),
            'bathrooms': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'square_feet': forms.NumberInput(attrs={'class': 'form-control'}),
            'lot_size': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'year_built': forms.NumberInput(attrs={'class': 'form-control'}),
            'garage_spaces': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class PropertyInquiryForm(forms.ModelForm):
    """Property inquiry contact form"""
    class Meta:
        model = PropertyInquiry
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-control',
                'placeholder': 'I am interested in this property. Please contact me with more information.'
            }),
        }
