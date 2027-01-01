"""Portfolio smoke tests using Django's temporary test database."""
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import Profile
from .models import Ticket


class HelpdeskWorkflowTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.employee = User.objects.create_user('demo_employee')
        cls.agent = User.objects.create_user('demo_support')
        Profile.objects.create(user=cls.employee, role='employee')
        Profile.objects.create(user=cls.agent, role='support_staff')

    def test_login_required(self):
        self.assertRedirects(self.client.get('/dashboard/'), '/login/?next=/dashboard/')

    def test_employee_to_support_workflow(self):
        self.client.force_login(self.employee)
        self.client.post(reverse('create_ticket'), {
            'title': 'Projector offline', 'description': 'No signal in meeting room',
            'category': 'hardware', 'priority': 'medium',
        })
        ticket = Ticket.objects.get(created_by=self.employee)
        self.assertEqual(ticket.status, 'open')
        self.assertContains(self.client.get(reverse('dashboard')), ticket.title)
        self.client.force_login(self.agent)
        self.assertContains(self.client.get(reverse('dashboard')), ticket.title)
        self.client.post(reverse('assign_ticket', args=[ticket.pk]))
        ticket.refresh_from_db()
        self.assertEqual(ticket.assigned_to, self.agent)
        self.assertEqual(ticket.status, 'in_progress')
        self.client.post(reverse('resolve_ticket', args=[ticket.pk]))
        ticket.refresh_from_db()
        self.assertEqual(ticket.status, 'resolved')
        self.assertIsNotNone(ticket.resolved_at)
        self.client.force_login(self.employee)
        self.assertEqual(self.client.get(reverse('dashboard')).context['resolved_count'], 1)
