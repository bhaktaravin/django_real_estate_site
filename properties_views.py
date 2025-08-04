from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Property, PropertyImage, Favorite, PropertyInquiry
from .forms import PropertySearchForm, PropertyForm, PropertyInquiryForm

def property_list(request):
    """List all properties with search and filtering"""
    properties = Property.objects.filter(status='available').select_related('agent')
    form = PropertySearchForm(request.GET)
    
    if form.is_valid():
        # Search query
        query = form.cleaned_data.get('query')
        if query:
            properties = properties.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(city__icontains=query) |
                Q(address__icontains=query) |
                Q(features__icontains=query)
            )
        
        # Filters
        property_type = form.cleaned_data.get('property_type')
        if property_type:
            properties = properties.filter(property_type=property_type)
        
        listing_type = form.cleaned_data.get('listing_type')
        if listing_type:
            properties = properties.filter(listing_type=listing_type)
        
        min_price = form.cleaned_data.get('min_price')
        if min_price:
            properties = properties.filter(price__gte=min_price)
        
        max_price = form.cleaned_data.get('max_price')
        if max_price:
            properties = properties.filter(price__lte=max_price)
        
        bedrooms = form.cleaned_data.get('bedrooms')
        if bedrooms:
            properties = properties.filter(bedrooms__gte=bedrooms)
        
        bathrooms = form.cleaned_data.get('bathrooms')
        if bathrooms:
            properties = properties.filter(bathrooms__gte=bathrooms)
        
        min_sqft = form.cleaned_data.get('min_sqft')
        if min_sqft:
            properties = properties.filter(square_feet__gte=min_sqft)
        
        # Sorting
        sort_by = form.cleaned_data.get('sort_by')
        if sort_by:
            properties = properties.order_by(sort_by)
    
    # Pagination
    paginator = Paginator(properties, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form': form,
        'total_count': properties.count(),
        'is_search': bool(request.GET)
    }
    return render(request, 'properties/list.html', context)

def property_detail(request, slug):
    """Property detail view"""
    property = get_object_or_404(
        Property.objects.select_related('agent').prefetch_related('images'),
        slug=slug
    )
    
    # Increment views count
    Property.objects.filter(pk=property.pk).update(views_count=property.views_count + 1)
    
    # Check if user has favorited this property
    is_favorited = False
    if request.user.is_authenticated:
        is_favorited = Favorite.objects.filter(
            user=request.user, 
            property=property
        ).exists()
    
    # Contact form
    inquiry_form = PropertyInquiryForm()
    
    # Similar properties
    similar_properties = Property.objects.filter(
        city=property.city,
        property_type=property.property_type,
        status='available'
    ).exclude(pk=property.pk)[:4]
    
    context = {
        'property': property,
        'is_favorited': is_favorited,
        'inquiry_form': inquiry_form,
        'similar_properties': similar_properties,
    }
    return render(request, 'properties/detail.html', context)

@login_required
@require_POST
def toggle_favorite(request, property_id):
    """Toggle property favorite status"""
    property = get_object_or_404(Property, id=property_id)
    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        property=property
    )
    
    if not created:
        favorite.delete()
        is_favorited = False
        message = "Property removed from favorites"
    else:
        is_favorited = True
        message = "Property added to favorites"
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'is_favorited': is_favorited,
            'message': message
        })
    
    messages.success(request, message)
    return redirect('properties:detail', slug=property.slug)

@login_required
def favorites_list(request):
    """User's favorite properties"""
    favorites = Favorite.objects.filter(user=request.user).select_related('property')
    
    # Pagination
    paginator = Paginator(favorites, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {'page_obj': page_obj}
    return render(request, 'properties/favorites.html', context)

@require_POST
def submit_inquiry(request, property_id):
    """Submit property inquiry"""
    property = get_object_or_404(Property, id=property_id)
    form = PropertyInquiryForm(request.POST)
    
    if form.is_valid():
        inquiry = form.save(commit=False)
        inquiry.property = property
        inquiry.save()
        
        # Send email notification to agent (implement as needed)
        # send_inquiry_notification(inquiry)
        
        messages.success(request, "Your inquiry has been sent successfully!")
        return redirect('properties:detail', slug=property.slug)
    
    # If form is invalid, return to property detail with errors
    return property_detail(request, property.slug)

@login_required
def create_property(request):
    """Create new property listing (for agents)"""
    if request.user.profile.user_type not in ['agent', 'seller']:
        messages.error(request, "You don't have permission to create listings.")
        return redirect('properties:list')
    
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        if form.is_valid():
            property = form.save(commit=False)
            property.agent = request.user
            property.save()
            
            messages.success(request, "Property listing created successfully!")
            return redirect('properties:detail', slug=property.slug)
    else:
        form = PropertyForm()
    
    context = {'form': form, 'title': 'Create Property Listing'}
    return render(request, 'properties/create.html', context)

@login_required
def edit_property(request, slug):
    """Edit property listing"""
    property = get_object_or_404(Property, slug=slug, agent=request.user)
    
    if request.method == 'POST':
        form = PropertyForm(request.POST, instance=property)
        if form.is_valid():
            form.save()
            messages.success(request, "Property updated successfully!")
            return redirect('properties:detail', slug=property.slug)
    else:
        form = PropertyForm(instance=property)
    
    context = {
        'form': form, 
        'property': property,
        'title': 'Edit Property Listing'
    }
    return render(request, 'properties/edit.html', context)
