from django.utils import timezone

from django.shortcuts import render 
from django.contrib.auth.decorators import login_required

from tickets.forms import TicketForm, TicketUpdateForm
from django.shortcuts import redirect

from tickets.models import Ticket

import logging
logger = logging.getLogger(__name__)

@login_required
def dashboard(request):
    if request.user.profile.role == 'support_staff':
        unassigned = Ticket.objects.filter(assigned_to__isnull=True)
        my_tickets = Ticket.objects.filter(assigned_to=request.user, status='in_progress')
        resolved_tickets = Ticket.objects.filter(assigned_to=request.user, status='resolved').order_by('-resolved_at')
        resolved_count = resolved_tickets.count()
        return render(request, 'tickets/supportstaff_dashboard.html', {
            'unassigned': unassigned,
            'my_tickets': my_tickets,
            'resolved_tickets': resolved_tickets,
            'resolved_count': resolved_count,
        })
    else:
     return render(request, 'tickets/employee_dashboard.html', {
            'tickets': Ticket.objects.filter(created_by=request.user),
            'active_tickets': Ticket.objects.filter(created_by=request.user, status__in=['open', 'in_progress']),
            'history_tickets': Ticket.objects.filter(created_by=request.user, status__in=['resolved', 'cancelled']).order_by('-created_at'),
            'resolved_count': Ticket.objects.filter(created_by=request.user, status='resolved').count(),
            'active_count': Ticket.objects.filter(created_by=request.user, status__in=['open', 'in_progress']).count(),
            'cancelled_count': Ticket.objects.filter(created_by=request.user, status='cancelled').count(),
    })
    
@login_required
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST, request.FILES)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            logger.info(f"{request.user} is creating ticket {ticket.id}")
            return redirect('dashboard')
    else:
        form = TicketForm()
    return render(request, 'tickets/create_ticket.html', {'form': form})

@login_required
def cancel_ticket(request, ticket_id):
    ticket = Ticket.objects.get(id=ticket_id)
    if request.user == ticket.created_by or request.user.profile.role == 'support_staff':
        logger.info(f"{request.user} is cancelling ticket {ticket_id}")
        ticket.status = 'cancelled'
        ticket.save()
    return redirect('dashboard')

@login_required
def assign_ticket(request, ticket_id):
    ticket = Ticket.objects.get(id=ticket_id)
    ticket.assigned_to = request.user
    logger.info(f"{request.user} is assigning ticket {ticket_id}")
    ticket.status = 'in_progress'
    ticket.save()
    return redirect('dashboard')

@login_required
def resolve_ticket(request, ticket_id):
    ticket = Ticket.objects.get(id=ticket_id)
    if request.user == ticket.assigned_to:
        logger.info(f"{request.user} is resolving ticket {ticket_id}")
        ticket.status = 'resolved'
        ticket.resolved_at = timezone.now()
        ticket.save()
    return redirect('dashboard')

@login_required
def ticket_detail(request, ticket_id):
    ticket = Ticket.objects.get(id=ticket_id)
    if request.method == 'POST':
        form = TicketUpdateForm(request.POST)
        if form.is_valid():
            update = form.save(commit=False)
            update.ticket = ticket
            update.updated_by = request.user
            update.save()
            return redirect('ticket_detail', ticket_id=ticket.id)

    else:
        form = TicketUpdateForm()
    return render(request, 'tickets/ticket_detail.html', {'ticket': ticket, 'form': form})
   
