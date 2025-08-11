from django.utils import timezone
from django.views.generic import ListView, DetailView
from Event.models import Event


# Create your views here.
class HomeView(ListView):
    model = Event
    template_name = "event/index.html"
    ordering = "date"

    def get_context_data(self, **kwargs):
        time = timezone.now()

        context = super().get_context_data(**kwargs)
        context["events"] = Event.objects.filter(date__gte=time).order_by("date").all()
        context["past_events"] = Event.objects.filter(date__lt=time).order_by("date").all()

        return context


class EventView(DetailView):
    model = Event
    template_name = "event/event.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        current_event = self.object  # The event being viewed
        time = timezone.now()

        context["event_list"] = (
            Event.objects.filter(date__gte=time.date())
            .exclude(pk=current_event.pk)  # Exclude the current event
            .order_by("date")[:3]
        )

        return context
