from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, FormView

from Project.forms import CommentForm
from Project.models import *


# Create your views here.
class HomeView(ListView):
    model = Post
    template_name = "project/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["complete_projects"] = Post.objects.filter(complete=True)
        context["wip_projects"] = Post.objects.filter(complete=False)
        context["category_list"] = PostCategory.objects.all()
        return context


class CategoryView(ListView):
    model = Post
    template_name = "project/index.html"

    def get_queryset(self):
        return Post.objects.filter(category__slug=self.kwargs["slug"])


class PostView(DetailView):
    model = Post
    template_name = "project/post.html"

    # add form to context
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CommentForm()
        return context

    # handle post from form
    def post(self, request, *args, **kwargs):
        post = self.get_object()
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
        return redirect(reverse_lazy("project_post", kwargs={"slug": kwargs["slug"]}))
