# core/management/commands/daily_quote.py
from django.core.management.base import BaseCommand
from core.models import MotivationalQuote
from django.contrib.auth.models import User
import random

class Command(BaseCommand):
    help = "Rotate or ensure there are motivational quotes"

    def handle(self, *args, **options):
        # keep it simple: if there are no quotes, add some defaults
        if MotivationalQuote.objects.count() == 0:
            defaults = [
                ("Small steps every day add up to big results.", "Unknown"),
                ("Stay focused — the future you will thank you.", ""),
                ("One study session at a time.", "FocusTube"),
            ]
            for t,a in defaults:
                MotivationalQuote.objects.create(text=t, author=a)
            self.stdout.write(self.style.SUCCESS("Added default quotes."))
        else:
            # optionally rotate quotes or perform scheduled tasks, like emailing users
            self.stdout.write("Quotes exist. Cron ran.")
