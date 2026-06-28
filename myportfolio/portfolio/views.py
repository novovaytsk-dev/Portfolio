from django.views.generic import ListView, DetailView
from .models import Project, Category


class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/list.html'
    context_object_name = 'projects'
    paginate_by = 9

    def get_queryset(self):
        qs = Project.objects.filter(is_published=True).order_by('position', '-completion_date')
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            qs = qs.filter(category__slug=category_slug)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            context['current_category'] = Category.objects.filter(slug=category_slug).first()
        return context


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/detail.html'
    context_object_name = 'project'