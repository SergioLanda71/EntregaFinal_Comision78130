from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import render

from .models import Post
from .forms import PostForm
from .mixins import OwnerRequiredMixin

class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 10
    def get_queryset(self):
        return Post.objects.all().select_related("user")

class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"
    success_url = reverse_lazy("blog:list")
    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "Publicación creada.")
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, OwnerRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"
    def get_success_url(self):
        messages.success(self.request, "Publicación actualizada.")
        return reverse_lazy("blog:detail", kwargs={"slug": self.object.slug})

class PostDeleteView(LoginRequiredMixin, OwnerRequiredMixin, DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy("blog:list")
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Publicación eliminada.")
        return super().delete(request, *args, **kwargs)

@login_required
def search(request):
    q = request.GET.get("q","").strip()
    results = []
    if q:
        results = Post.objects.filter(title__icontains=q) | Post.objects.filter(summary__icontains=q)
    if not results:
        messages.info(request, "No se encontraron resultados para tu búsqueda.")
    return render(request, "blog/post_search.html", {"q": q, "results": results})
