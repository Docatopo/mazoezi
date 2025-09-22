from django.shortcuts import render
from django.views.generic import TemplateView


class IndexPageView(TemplateView):
    template_name = 'Home/index.html'


class AboutView(TemplateView):
    template_name = 'Home/about.html'


class ContactView(TemplateView):
    template_name = 'Home/contacts.html'


class ServicesView(TemplateView):
    template_name = 'Home/services.html'


class GallaryView(TemplateView):
    template_name = 'Home/gallary.html'


class SouthbView(TemplateView):
    template_name = 'Home/southb.html'


class SouthcView(TemplateView):
    template_name = 'Home/southc.html'


class LangataView(TemplateView):
    template_name = 'Home/langata.html'


class ScheduleView(TemplateView):
    template_name = 'Home/schedule.html'
