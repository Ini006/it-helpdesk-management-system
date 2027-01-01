"""Create fictional accounts and one ticket for a local walkthrough."""
import secrets

from django.conf import settings
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import Profile
from tickets.models import Ticket


class Command(BaseCommand):
    help = 'Create two local demo users and a fictional ticket in a fresh database.'

    @transaction.atomic
    def handle(self, *args, **options):
        if not settings.DEBUG or User.objects.exists() or Ticket.objects.exists():
            raise CommandError('Use a fresh, empty local database with DJANGO_DEBUG=1.')
        for username, role in [('demo_employee', 'employee'), ('demo_support', 'support_staff')]:
            password = secrets.token_urlsafe(16)
            user = User.objects.create_user(username, password=password)
            Profile.objects.create(user=user, role=role)
            if role == 'employee':
                Ticket.objects.create(created_by=user, title='Meeting room projector offline',
                                      description='No signal when connecting a laptop.',
                                      category='hardware', priority='medium')
            self.stdout.write(f'{username}  {password}')
