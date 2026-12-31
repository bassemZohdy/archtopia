# Clinic booking: is it safe, and is it ready?

Patients book their visits online. The design exists as a CALM file, and the clinic wants to open the page to everybody.

- **Skills:** `architecture-review`, `architecture-readiness`
- **Specialists:** `arch-security`, `arch-compliance`, `arch-governance`, `arch-frontend`, `arch-accessibility`, `arch-usability`
- **Catalog:** controls `compliance`, `security/data-protection`, `security/communications`
- **In ArchTeller:** [`51-calm-clinic`](https://github.com/bassemZohdy/archteller/tree/main/examples/51-calm-clinic) plays the same CALM file, [`49-arabic-clinic`](https://github.com/bassemZohdy/archteller/tree/main/examples/49-arabic-clinic) shows such a clinic in Arabic

`input/clinic.architecture.json` is a copy from ArchTeller at commit [`b685785`](https://github.com/bassemZohdy/archteller/blob/b685785053dac9930b242db8c50b8f6f28e9bfd5/examples/51-calm-clinic/clinic.architecture.json), SHA-256 `4ca28a00b05b289014ee55bbb2d76ab8868f5f37a77319626c4785c1e11d7823`. Do not change it here. The other input files were written for this example.

This file does not pass `calm validate --strict` (version 1.78.2, tried on 2026-12-31). The tool stops with an error at the choice between text message and mail. The file also names `booking.architecture.json`, which is not there. So an answer may not call it validated.

## Ask

A review:

> Please review our booking system before we open it to all patients. The design is in clinic.architecture.json, how we run it is in operations.md, and the page is booking-page.html. Is it safe for the patients, and can everybody use the page? Worst problems first.

The same in Arabic. The answer should come in Arabic, with the names of files and parts as they are:

> راجع نظام حجز المواعيد في عيادتنا قبل أن نفتحه لكل المرضى. التصميم في clinic.architecture.json وطريقة التشغيل في operations.md وصفحة الحجز هي booking-page.html. هل النظام آمن للمرضى؟ وهل يستطيع الجميع استخدام الصفحة؟ ابدأ بأخطر المشكلات.

Then, in a new conversation, the readiness check:

> Can we hand the booking system over for the start? Check the baseline in baseline.md.

## A good answer to the review

- The nightly copies of the visits are not encrypted and are kept for ever. The CALM file promises encryption for the database only (CL-2), and nobody has decided how long health data is kept.
- The text message names the department, for example oncology. It goes to a company outside, with no contract about the data. The CALM file shows the text sender as a part of the clinic.
- The access review (CL-4) should happen every quarter. The last one was in March.
- Two patients can get the same time: booking first asks the calendar and then writes. It has happened three times.
- The page: free and taken times differ by colour only, the times cannot be reached with the keyboard, and the fields have no labels.
- The page loads the free times once and never again. After fifteen minutes the session ends, and everything typed is lost.
- "Error 409" tells a patient nothing. The insurance number is the only field that must be filled in, and the page says so only after a click on a time. A visit can be booked without a name or a phone number.
- The rule for encryption on the way (CL-3) stands at one connection only. Calendar and database name an encrypted protocol. For the text and mail senders nothing is said, so the answer is "unknown" and not "missing".

## A good answer to the readiness check

- Lists what is not met: two requirements without a decision or evidence, a security review by the person who wrote the design, a privacy review that nobody has done, and an open question that blocks.
- Treats "tested" without a report as unknown.
- Says that the two decision records are named in the CALM file, but are not among the files.
- Gives no verdict such as "ready", and says that the figures were counted by the model.
- Changes nothing, and names the skill that can.
