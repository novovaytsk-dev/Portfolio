from django.contrib import admin
from django.utils.html import format_html
from .models import Project, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'title', 'category', 'is_published', 'status', 'position', 'completion_date']
    list_editable = ['is_published', 'position', 'status']
    list_filter = ['category', 'status', 'is_published', 'completion_date']
    search_fields = ['title', 'technologies', 'category__name']
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Основное', {
            'fields': ('title', 'slug', 'category', 'image', 'description', 'status', 'is_published', 'position')
        }),
        ('Детали', {
            'fields': ('technologies', 'completion_date', 'project_url', 'github_url')
        }),
        ('SEO', {
            'fields': ('meta_description',),
            'classes': ('collapse',)
        }),
    )

    @admin.display(description="Превью")
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" style="border-radius:5px;" />', obj.image.url)
        return "—"