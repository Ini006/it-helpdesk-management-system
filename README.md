# IT Helpdesk Ticket Management System

**Python/Django Development Internship · Xenovex Technologies · 10–21 August 2026**

I built a web application that lets employees report IT issues and follow their progress while support staff pick up, update and resolve tickets.

Over two weeks, I learned Django and independently designed, built and tested the prototype. I discussed design decisions with a Principal Solution Architect and demonstrated the complete ticket workflow at the end of the internship.

**Tech stack** · Python, Django, SQLite, HTML, CSS and Bootstrap

## The design problem

An employee wants to know, “Has anyone picked up my request?” A technician wants to know, “Which requests still need an owner?” I built two dashboards around the same ticket record so each person could see what mattered to them.

| Employee dashboard | Support dashboard |
| --- | --- |
| Report an issue, set its priority and attach a file | Review unassigned tickets and take ownership |
| Follow progress and add updates | Track active work and post updates |
| Review resolved or cancelled requests | Resolve tickets and review completed work |

## How a ticket moves through the system

The local demo starts with a fictional request called **Meeting room projector offline**.

1. **Open** — The employee reports that a laptop connected to the projector shows no signal. The request appears in the unassigned queue.
2. **In progress** — A technician takes the ticket. It moves into their active queue, and both users can follow the conversation.
3. **Resolved** — The technician records the fix in an update and resolves the ticket. The application saves the resolution time and updates the counts on both dashboards.

## Engineering decisions

- **Allow a ticket to start without an owner.** The [ticket model](tickets/models.py) requires a creator but makes the assigned technician optional. Employees can report a problem before a technician is available.
- **Preserve the original report.** Each message has its own author and timestamp in a separate `TicketUpdate` record. A follow-up can add context without replacing the employee’s description.
- **Calculate counts from ticket records.** The [dashboard queries](tickets/views.py) filter by user, assignment and status. This keeps the counts tied to the same records that appear in the queues.

## Next improvement

The support dashboard currently checks whether a ticket has an owner. If an employee cancels a ticket before anyone takes it, the ticket can still appear in the unassigned queue. I would filter that queue by both assignment and open status, then add a regression test for this case.

## Run the demo

The portfolio version adds fictional demo accounts, local configuration and two automated smoke tests to the internship prototype. Use fictional data only.

### First run

Tested with Python 3.14 and Django 6.1. From the folder containing `manage.py`, run the following in a macOS or Linux terminal with a fresh database.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
export DJANGO_DEBUG=1
python manage.py migrate
python manage.py demo
python manage.py runserver 127.0.0.1:8000
```

The [demo command](tickets/management/commands/demo.py) prints randomly generated passwords for two fictional users. Keep them local. The command runs only when there are no existing users or tickets.

1. Open the [login page](http://127.0.0.1:8000/login/) as `demo_employee`.
2. Open the same page in a private window as `demo_support` so both sessions stay active.
3. Take the projector ticket, post an update and resolve it. Refresh the employee dashboard to see the change.

Bootstrap styles and interactive controls load from a CDN. For later sessions, reactivate the environment, repeat the two export commands and start the server. Generating a new secret key signs out existing sessions.

### Tests

Stop the server with Ctrl+C and run the test suite.

```sh
python manage.py test
```

The [smoke tests](tickets/tests.py) check that anonymous visitors are redirected to sign in and that an employee can submit a ticket, a technician can take and resolve it, and the employee’s resolved count updates.

## Before deployment

This is a local prototype. Further work includes enforcing permissions on individual tickets and attachments, requiring POST requests for status changes, and validating uploaded files.
