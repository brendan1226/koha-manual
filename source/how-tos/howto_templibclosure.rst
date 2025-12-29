.. include:: ../images.rst

.. _howto_templibclosure-label:

Last updated: November 2025, Koha version 24.11.

Temporarily close a library
===============================================================================

As your organisation evolves, you may need to temporarily close a library. Here 
is a non-exhaustive list of suggestions for managing the closure in Koha.

Follow the links to more detailed explanations in other sections of the Koha 
documentation.

.. contents:: :local:

.. Tip::

   -  Make a note of the settings changed, what they were set to before, 
      and when you made the change.
   
   -  When the library reopens, revert all the changed settings.

.. _templibclosure-informcitizens:

Inform staff and patrons
-------------------------------------------------------------------------------

Add messages in the staff interface and the OPAC to share information about the 
temporary closure. You can also mention it in the notices sent to library 
patrons.

.. _templibclosure-news:

Add news items
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To inform library staff:

#. Go to Tools > :ref:`News <news-label>`.

#. Add a new entry with the display location set to 'Staff interface'.

#. If you know when the library will reopen, add an expiration date so the 
   message automatically disappears when it is no longer needed.

#. Add information relevant for library staff.

#. Result: The news item is displayed on the left of the staff interface home 
   page.

.. Tip::

   If you are sharing the same information with staff and patrons, create only
   one news entry with the display location set to 'Staff interface and 
   OPAC'.

To inform patrons:

#. Go to Tools > :ref:`News <news-label>`.

#. Add a new entry with the display location set to 'OPAC'.

#. If you know when the library will reopen, add an expiration date so the 
   message automatically disappears when it is no longer needed.

#. Add information relevant for patrons.

#. Result: The news item is displayed in the main body of the OPAC home page.

   |opacnews_tempclosuremessage|

.. Note::

   For the OPAC, you could use an :ref:`HTML customization <html-customizations-label>`
   with the display location set to 'OpacMainUserBlock', instead of a news 
   entry. The advantage of using news is that the publication date of the 
   entry is displayed – giving readers additional information in case you need
   to make an update.

.. _templibclosure-librarysettings:

Update the library details
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you are using the OPAC :ref:`library pages <opaclibrariespage-label>`, you
can add information to the library page:

#. Go to Tools > :ref:`HTML customizations <html-customizations-label>`.

#. Add a new entry for the closing library with the display location set to
   'OpacLibraryInfo'.

#. Add information relevant for patrons. 
   
#. Result: The information is shown on the library page, under the contact 
   details.

   |librarypage_tempclosuremessage|

.. _templibclosure-updatenotices:

Update notices
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can add information about the closure, and what patrons should do while the
library is closed, to email, print, and SMS notices.

To check for notices that may require amending:

#. Go to Tools > :ref:`Notices and slips <notices-and-slips-label>`.

#. Select the library to show the notices received by patrons of the
   closing library.

   |library-specificnotices|

   .. Note::

      Even if you have some library-specific notices, you may not have a
      library-specific version of every notice sent to patrons of the closing 
      library. It is still worth checking the notices for all libraries.

#. Amend the notices as required:

   #. Use the 'Edit' button in the actions column.

   #. Open the section for each of the methods you use to deliver notices, such 
      as email, print, and SMS. 

   #. Make your changes and save.

#. If you do not have library-specific notices (or if you do, but have
   finished amending them), switch 'Select a library' back to 'All libraries'
   and review those notices

Some common notices you may wish to amend:

-  AUTO_RENEWALS: Notification of automatic renewal

-  AUTO_RENEWALS_DGST: Notification on auto renewals

-  DUE: Item due reminder

-  DUEDGST: Item due reminder (digest)

-  ODUE: Overdue notice

-  PREDUE: Advance notice of item due

-  PREDUEDGST: Advance notice of item due (digest)

-  WELCOME: Welcome notice

.. Tip::

   To check which notices patrons commonly receive, have a look at the 
   :ref:`overdue notice/status triggers <overdue-notice/status-triggers-label>`
   and the messaging preferences in the :ref:`patron categories settings <patron-categories-label>`.
   Be aware that other notices depend on system preferences.

.. _templibclosure-restrictlibactions:

Restrict the use of the library
-------------------------------------------------------------------------------

.. _templibclosure-holdpickuplocation:

Hold pickup location
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Remove the library as a pickup location for holds:

#. Go to Administration > :ref:`Libraries <libraries-label>`.

#. Edit the library.

#. Set the pickup location to 'No'.

.. _templibclosure-hidestockopac:

Hide the items in the OPAC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If the items located in the closing library are not available, consider hiding 
them in the OPAC:

#. Go to Administration > :ref:`System preferences <global-system-preferences-label>`.

#. Edit the :ref:`OpacHiddenItems <opachiddenitems-label>` system preference.

#. Add an entry for the home library that is closing, for example:
   :code:`homebranch: [RPL]`, where RPL is the library code defined in the
   :ref:`library settings <libraries-label>`.

.. _templibclosure-nonholdablestock:

Make items non-holdable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If the items from this library are not available, consider making them 
non-holdable. This will prevent:

-  patrons from placing holds on the closing library's items

-  staff from placing holds on the closing library's items, unless they are
   allowed to override policies

-  the closing library's items being listed as available to fulfill holds
   in the :ref:`holds queue <holds-queue-label>` and :ref:`holds to pull <holds-to-pull-label>` reports

There are two ways to do this:

#. If your :ref:`CircControl system preference <circcontrol-label>` is set
   to 'the library the item is from', you can use the default policies:

   #. Go to Administration > :ref:`Circulation and fine rules <circulation-and-fines-rules-label>` 
      > Select a library > choose the closing library.

   #. Update the :ref:`default holds policy <default-checkouts-and-hold-policy-label>`
      and set the holds policy column to 'No holds allowed'.

      .. Note::

         If your :ref:`CircControl system preference <circcontrol-label>` is set
         to 'the library the patron is from' or 'the library you are logged in 
         at', you can only use the not for loan status option described next.

#. Use a :ref:`not for loan status <9527-notforloan-status-label>`. Any items 
   with the status cannot be checked out, unless staff can override. As long as 
   the chosen status has a positive value, no holds can be placed on the item.

   #. Create a new not for loan status specifically for your closing library's
      items. Go to Administration > Authorized values > :ref:`NOT\_LOAN <notloan-av-category-label>`.

   #. Use the :ref:`item search <item-searching-label>` to find all the items 
      from your closing library.

   #. Select the items from the search results and use the
      :ref:`batch item modification tool <batch-item-modification-label>`
      to assign the relevant not for loan status to all the items.

      |itemsearchbatchactions|

.. _templibclosure-loansoverdues:

Manage loans and overdue charges
-------------------------------------------------------------------------------

.. _templibclosure-closeddates:

Add closed dates for the library
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Prevent new items borrowed, or renewed, from being due back during the period 
the library is closed:

#. Go to Tools > :ref:`Calendar <calendar-label>`.

#. Select the affected library from the dropdown menu.

#. Select the first date the library will be closed.

#. Add a 'To date'.

#. Select 'Holidays on a range'.

#. Click 'Save'.

.. _templibclosure-extendloans:

Extend loan due dates
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To batch extend due dates, so that all existing loans are due back after the 
library reopens:

#. Go to Tools > :ref:`Batch extend due dates <batch-extend-due-dates-label>`.

#. Select the affected library.

#. Enter the date parameters.

To manually set a longer loan period when issuing an item:

#. Go to Circulation > :ref:`Check out <checking-items-out-label>`> enter the
   patron card number > open the checkout settings (the icon in the barcode 
   field).

#. Add a due date to 'Specify due date' and click 'Check out'.

   |checkoutsettings|

To manually set a longer renewal period:

#. Go to a patron's checkouts (Patrons > search for the patron > Checkouts tab).

#. In the renew column, select the individual items or select all.

#. Set a :ref:`renewal due date <renewing-patron-checkout-summary-label>`.

#. Click 'Renew selected items' or 'Renew all'.

   |circsummary|

.. _templibclosure-forgivefines:

Forgive overdue charges
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If patrons have incurred overdue charges because of the temporary library 
closure, you can:

#. Forgive overdue charges when a late item is returned by going to Circulation 
   > :ref:`Check in <checking-items-in-label>` > Checkin settings > select 
   'Forgive overdue charges'.

   |checkinsettings|

#. Manually waive overdue charges after the item is returned by going to 
   Patrons > [select an account] > :ref:`Accounting <fines-label>` 
   > Make a payment. Select the charges and then select the 'Write off all' 
   or 'Write off selected' buttons to waive overdue charges.

   |makepayment|

#. Waive charges in a batch using the :ref:`batch writeoff charges cronjob <cron-writeoff-debt-label>`
   (:code:`misc/cronjobs/writeoff_debts.pl`). Beware: the script has date 
   parameters but does not have a library parameter; it will therefore waive 
   fines for patrons from all libraries.

.. _templibclosure-loanrules:

Update loan rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Depending on the length and circumstances of the closure, consider updating 
or creating :ref:`circulation rules <circulation-and-fines-rules-label>`
specific to the library.

.. Warning::

   New or updated circulation rules only apply to new loans. Existing loans 
   continue to use the circulation rules in place when the item was issued.

To update the circulation rules:

#. Go to Administration > Circulation and fine rules > Select a library. 

#. Select the closing library from the dropdown menu.

#. Check the :ref:`CircControl <circcontrol-label>` and :ref:`HomeOrHoldingBranch <HomeOrHoldingBranch-label>`
   system preferences. These will help you understand how the circulation rules
   apply and decide if it is worth having different rules for the library
   closure.

#. Create or update any rule as required.

.. Tip::

   Remember to make a note of the settings before making any changes, so you
   can easily revert them when the library reopens!
