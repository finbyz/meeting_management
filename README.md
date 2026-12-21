# Meeting Management for ERPNext

Schedule customer meetings, email the invitation, and keep the minutes, action items and meeting expenses on the
Lead, Customer or Opportunity they belong to.

Built and maintained by [FinByz Tech](https://finbyz.tech/erpnext). Full guide with screenshots:
[Meeting Management for ERPNext](https://finbyz.tech/erpnext/apps/meeting-management-erpnext).
Also listed on [Frappe Cloud Marketplace](https://cloud.frappe.io/marketplace/apps/meeting_management).

## Who it is for

Sales and account teams on ERPNext who want the invitation, the minutes and the follow-up on the same record,
not in a separate calendar, a Word file or an Excel sheet of minutes.

## What the app adds

### Meeting Schedule

- A document for planned meetings: party type (Lead, Customer, Supplier or Sales Partner), party, scheduled from
  and to, company, contact, mobile, email, agenda, CC list and an "Is Online" tick.
- Contact, address and organisation details are filled from the party. The end time defaults to one hour after
  the start.
- An invitation message is drafted from the contact name, company and time, and can be edited.
- **Send Invitation** emails the contact and the CC list with a calendar file (`invite.ics`) attached, and records
  the email as a Communication on the schedule.
- A calendar view of all schedules.
- **Create Meeting** turns a schedule into the minutes document.

![Creating a Meeting Schedule from a Lead and sending the invitation](https://user-images.githubusercontent.com/18363620/228183395-bf6f95c5-499f-4a32-9012-70b1d2e3a05f.gif)

### Meeting (the minutes)

- A submittable document with party, meeting from and to, the person who arranged it, contact and address, and
  organisation facts (turnover, employees, industry, business specifics).
- Tables for company representatives (employees) and party representatives (contacts with designation, mobile
  and email).
- A discussion field and an Actionables table: the action, the responsible employee and the expected completion
  date.
- Next contact by and next contact date.
- Meeting expenses: local travel, train, flight, food and lodging, with the total worked out on the form.
- **Send Mail** emails the minutes and actionables to the party representatives and CC list with a calendar file,
  and logs a Communication.
- On submit, a comment with the meeting link and discussion is added to the Lead or Customer timeline. For a
  Lead, the industry is copied to the Lead and a blank email, name or mobile is filled in. Next contact,
  turnover and business specifics are copied too if your Lead has fields with those names.

![Creating a Meeting with minutes and actionables](https://user-images.githubusercontent.com/18363620/228183700-000193bd-68f3-4ce2-927f-f4c57fda4613.gif)

### On Lead, Customer and Opportunity

- The Create menu gets **Meeting Schedule** and **Meeting**, which open a new document with the party and
  contact details already filled.
- The Lead and Customer connections panels show the linked Meeting Schedules and Meetings, added to the
  standard ERPNext groups.
- On version 16 the app has its own tile on the apps screen, which opens Meeting Schedule.

### Doctypes

| Doctype | Type |
| --- | --- |
| Meeting Schedule | Document, calendar view |
| Meeting | Submittable document |
| Meeting Actionable | Child table |
| Meeting Company Representative | Child table |
| Meeting Party Representative | Child table |

## Supported versions

| ERPNext / Frappe | Branch |
| --- | --- |
| Version 16 | `version-16` |
| Version 15 | `version-15` |
| Version 14 | `version-14` |

Install from the branch that matches your ERPNext version. Version 16 needs Python 3.14. The `main` branch is not
kept current.

## Installation

From Frappe Cloud, add the app to your bench from the
[Marketplace](https://cloud.frappe.io/marketplace/apps/meeting_management).

On a self-hosted bench:

```bash
cd ~/frappe-bench
bench get-app https://github.com/finbyz/meeting_management --branch version-15
bench --site your-site install-app meeting_management
```

Change `version-15` to the branch for your version.

## First use

1. Set up a default outgoing Email Account with a password login. Invitations and minutes are sent through it,
   and the app shows a message if there is none.
2. Open a Lead, Customer or Opportunity and choose **Create > Meeting Schedule**. Check the time, agenda and
   message, then press **Send Invitation**.
3. After the meeting, press **Create Meeting** on the schedule (or **Create > Meeting** on the record). Add who
   attended, the discussion and the actionables.
4. Press **Send Mail** if you want to share the minutes, then submit the Meeting. The note appears on the Lead or
   Customer timeline.

Supplier is a party type on both documents, but it has no buttons, so create those from the list. The invitation
is an email with a calendar file. It does not sync with Google Calendar or Outlook.

Video walk-through: [How to use the Meeting Management app in ERPNext](https://www.youtube.com/watch?v=u3WYIUx5TD0).

## Licence

GNU General Public License v3. See [license.txt](license.txt).

## Documentation and support

- Guide: [Meeting Management for ERPNext](https://finbyz.tech/erpnext/apps/meeting-management-erpnext)
- More open-source apps: [ERPNext apps by FinByz](https://finbyz.tech/erpnext/apps)
- Help with set-up or changes: [contact FinByz Tech](https://finbyz.tech/contact)

FinByz Tech is an ERPNext partner founded in 2016, with 200+ projects in 15+ countries.
