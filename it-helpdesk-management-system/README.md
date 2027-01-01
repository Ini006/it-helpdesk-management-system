# IT Helpdesk Management System

A Django prototype for routing IT requests from employees to support staff. I built the original application independently during a two-week software development internship at Xenovex Technologies.

**Python · Django · SQLite · Bootstrap**

## The problem

An employee wants to know whether someone is handling their request. A support technician wants to see what still needs an owner. The same ticket should answer both questions.

- **Employee dashboard** — Raise a request with a category and priority, attach a file, and track active requests and ticket history.
- **Support dashboard** — See unassigned tickets, take ownership, and review active and resolved work.
- **Ticket history** — Add updates with an author and timestamp so each request has a record of the conversation.

## Try it locally

Use Python 3.14 and a fresh database. Run these commands from the directory containing `manage.py` in a macOS or Linux terminal.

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

The demo command runs once on an empty database and prints two randomly generated passwords. Keep them local. Save the credentials for your session and repeat both export commands if you open a new terminal. Regenerating the key signs out existing sessions.

1. Open [the login page](http://127.0.0.1:8000/login/) as `demo_employee`. Look for the projector issue or create another fictional request.
2. In a private window, sign in as `demo_support`. Take the ticket, add an update, then resolve it.
3. Refresh the employee dashboard to see the updated counts and ticket history.

Bootstrap styles and interactive controls load from a CDN.

## How the data fits together

A profile gives each user a role. A ticket links its creator to an optional technician, so a request can exist before anyone takes it. A separate update table stores multiple messages per ticket. Dashboard queries group tickets by owner and status.

## Tests

```sh
python manage.py test
```

Two smoke tests cover the sign-in redirect and the employee-to-technician workflow, including assignment, resolution and the employee's updated count.

## Scope

This is a local portfolio demo with fictional data. It includes setup changes, demo accounts and smoke tests added after the internship. No original database, uploaded files or logs are included.

Use fictional data only. Before deployment, enforce ticket-level permissions across all views and attachments, restrict changes to POST requests and review file uploads. This prototype is intended for local evaluation only.
