from django.contrib import admin
from .models import Dog

# Register your models here.
class DogAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'breed', 'owner')
    search_fields = ('name', 'breed')
    list_filter = ('age', 'breed', 'owner')
    list_display_links = ('name', )
    fields = ('owner', 'name', 'age', 'breed')

admin.site.register(Dog, DogAdmin)