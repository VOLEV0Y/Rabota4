from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import ListView, CreateView
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Request, Review, Transport
from .forms import RegisterForm, RequestForm


class HomeView(ListView):
    model = Transport
    template_name = 'home.html'
    context_object_name = 'courses'


class MyLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        if self.get_redirect_url():
            return self.get_redirect_url()
        if self.request.user.is_staff:
            return reverse('admin:index')
        return reverse('profile')


class RegisterView(SuccessMessageMixin, CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')
    success_message = 'Регистрация прошла успешно, теперь войдите'


class ProfileView(LoginRequiredMixin, ListView):
    template_name = 'profile.html'
    context_object_name = 'requests'
    paginate_by = 5

    def get_queryset(self):
        return Request.objects.filter(user=self.request.user)


class RequestCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    form_class = RequestForm
    template_name = 'request_form.html'
    success_url = reverse_lazy('profile')
    success_message = 'Заявка отправлена администратору'

    def get_initial(self):
        return {'transport': self.request.GET.get('transport')}

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


def add_review(request, pk):
    req = get_object_or_404(Request, pk=pk, user=request.user)
    if request.method == 'POST' and req.status != 0:
        Review.objects.get_or_create(request=req, defaults={'text': request.POST['text']})
        messages.success(request, 'Спасибо за отзыв!')
    return redirect('profile')
