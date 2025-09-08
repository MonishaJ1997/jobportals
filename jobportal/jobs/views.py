from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Job, Application
from .forms import ApplicationForm

class JobListView(ListView):
    model = Job
    template_name = "jobs/job_list.html"
    paginate_by = 5

    def get_queryset(self):
        qs = super().get_queryset()
        keyword = self.request.GET.get("keyword")
        location = self.request.GET.get("location")
        if keyword:
            qs = qs.filter(title__icontains=keyword)
        if location:
            qs = qs.filter(location__icontains=location)
        return qs


class JobDetailView(DetailView):
    model = Job
    template_name = "jobs/job_detail.html"


class JobCreateView(LoginRequiredMixin, CreateView):
    model = Job
    fields = ["title", "company", "description", "location"]
    template_name = "jobs/job_form.html"
    success_url = reverse_lazy("job-list")

    def form_valid(self, form):
        form.instance.employer = self.request.user.employerprofile
        return super().form_valid(form)


class JobUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Job
    fields = ["title", "company", "description", "location"]
    template_name = "jobs/job_form.html"
    success_url = reverse_lazy("job-list")

    def test_func(self):
        job = self.get_object()
        return job.employer.user == self.request.user


class JobDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Job
    template_name = "jobs/job_confirm_delete.html"
    success_url = reverse_lazy("job-list")

    def test_func(self):
        job = self.get_object()
        return job.employer.user == self.request.user


class ApplyJobView(LoginRequiredMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    template_name = "jobs/apply.html"

    def form_valid(self, form):
        form.instance.applicant = self.request.user
        form.instance.job_id = self.kwargs["pk"]
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("job-detail", kwargs={"pk": self.kwargs["pk"]})
