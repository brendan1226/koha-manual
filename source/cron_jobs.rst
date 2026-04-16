.. include:: images.rst

.. _cron-jobs-label:

Cron jobs and daemons
=====================

Koha is supported by a number of background tasks. These tasks can either
be periodically executed tasks (cron jobs) or continuously running tasks called
daemons.

A cron job is a Linux command for scheduling a command or script on your
server to complete repetitive tasks automatically. Scripts executed as a
cron job are typically used to modify files or databases; however, they
can perform other tasks that do not modify data on the server, like
sending out email notifications.

A daemon is a Linux command that is typically started when the system is
booted and runs in the background doing some function. The database used
by Koha (either MySQL or MariaDB) is a daemon as is the web server (typically
Apache).

Koha has many cron jobs in place that you can enable
(search engine indexing, overdue notice generation, data
cleanup and more), and a few daemons. This chapter will explain those for you.

Crontab example
-------------------------

An example of a Koha crontab can be found in misc/cronjobs/crontab.example

The example includes sample boilerplate cron job entries for the most
commonly-used cron jobs.

.. _cron-jobs-subchapter-label:

Cron jobs
-------------------------

The locations in the documentation assume a development install where files are
found in misc/ relative to the git root checkout. If you have installed using
Debian packages or the standard install from source, you will want to look for
files in /usr/share/koha/bin/.

Other locations are possible with other installation methods. You can perform a
simple find search if they are not located in these directories.

.. Note::

   For anyone with shell access using Debian packages, the following command is
   an easy way to find files installed by a Debian package:

   ``dpkg -L koha-common``

   This provides a comprehensive listing of the files installed by the
   koha-common package. You can then easily find the file from there.

.. _cron-daily-backup-label:

Backup
~~~~~~~~~~~~~~~~~~~~~~~~

Daily backup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/backup.sh

Does: creates a daily backup of the Koha database.

Frequency suggestion: daily

.. _cron-search-label:

Search
~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-sitemap-label:

Sitemap
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/sitemap.pl

Does: processes all biblio records from a Koha instance and generates sitemap files
complying with the protocol as described on https://sitemaps.org. The goal of this
script is to be able to provide to search engines direct access to biblio records.
It avoids leaving search engines browsing Koha's OPAC which would generate a lot
of site traffic and server workload.

    **Note**
    A file named sitemapindex.xml is generated. It contains references to multiple
    sitemap files. Each file contains at most 50,000 URLs and is named
    sitemapXXXX.xml.

    The files must be stored on the Koha OPAC's root directory. In the same directory
    a robots.txt file with the following contents is required:

    ``Sitemap: sitemapindex.xml
    User-agent: *
    Disallow: /cgi-bin/``

.. _cron-rebuild-index-label:

Rebuild index
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/migration\_tools/rebuild\_zebra.pl

Does: updates Zebra indexes with recently changed data.

Required by: Zebra

Frequency suggestion: every x minutes, (between 5-15 minutes) depending
on performance needs

    **Note**
    On newer Koha installations, this cron job has been replaced by the
    :ref:`koha-indexer daemon <cron-koha-indexer-label>` which indexes new
    and modified Koha data every 30 seconds.

.. _cron-circulation-label:

Circulation
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-holds-queue-report-label:

Holds queue
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/holds/build\_holds\_queue.pl

Does: updates holds queue report

Required by: :ref:`Holds queue report <holds-queue-label>`

Frequency suggestion: every 1-4 hours

Description:

-  A script that should be run periodically if your library system
   allows borrowers to place on-shelf holds. This script decides which
   library should be responsible for fulfilling a given hold request.

   Its behavior is controlled by the system preferences
   :ref:`StaticHoldsQueueWeight <holds-queue-system-preferences-label>` and
   :ref:`RandomizeHoldsQueueWeight <holds-queue-system-preferences-label>`.

   If you do not want all of your libraries to participate in the
   on-shelf holds fulfillment process, you should list the the libraries
   that \*do\* participate in the process here by inputting all the
   participating library's branchcodes, separated by commas ( e.g.
   "MPL,CPL,SPL,BML" etc. ).

   By default, the holds queue will be generated such that the system
   will first attempt to hold fulfillment using items already at the
   pickup library if possible. If there are no items available at the
   pickup library to fill a hold, build\_holds\_queue.pl will then use
   the list of libraries defined in StaticHoldsQueueWeight. If
   RandomizeHoldsQueueWeight is disabled ( which it is by default ), the
   script will assign fulfillment requests in the order the branches are
   placed in the StaticHoldsQueueWeight system preference.

   For example, if your system has three libraries, of varying sizes (
   small, medium and large ) and you want the burden of holds
   fulfillment to be on larger libraries before smaller libraries, you
   would want StaticHoldsQueueWeight to look something like
   "LRG,MED,SML".

   If you want the burden of holds fulfillment to be spread out equally
   throughout your library system, simply enable
   RandomizeHoldsQueueWeight. When this system preference is enabled,
   the order in which libraries will be requested to fulfill an on-shelf
   hold will be randomized each time the list is regenerated.

.. _cron-expired-holds-label:

Expired holds
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/holds/cancel\_expired\_holds.pl

Does: cancels holds
where the user has set an expiration date. If the library is using the
:ref:`ExpireReservesMaxPickUpDelay <ExpireReservesMaxPickUpDelay-label>` and
:ref:`ExpireReservesMaxPickUpDelayCharge <ExpireReservesMaxPickUpDelayCharge-label>`
preferences then this script will also cancel holds that have been
sitting on the hold shelf for too long and will (if the library does)
charge the patron for not picking up the hold.

It is possible to add a cancellation reason with the --reason parameter.
Use the cancellation code from the
:ref:`HOLD\_CANCELLATION authorized value category <holdcancellation-av-category-label>`

Frequency suggestion: daily

.. _cron-unsuspend-holds-label:

Unsuspend holds
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/holds/auto\_unsuspend\_holds.pl

Does: checks to find holds that should no longer be
suspended and removes the suspension if the
:ref:`AutoResumeSuspendedHolds <AutoResumeSuspendedHolds-label>` preference is
set to 'allow'. This puts the patron back in to the queue where they
were when the hold was suspended.

Frequency suggestion: daily

.. _cron-fines-label:

Fines
^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/fines.pl

Does: calculates and charges (or increments) overdue fines per item to patron
accounts. The fine calculation is done using the grace period, fine interval,
fine amount and other parameters from the :ref:`circulation and fines rules <circulation-and-fines-rules-label>`.

Required by: :ref:`finesMode <finesMode-label>` system preference

Frequency suggestion: nightly

    **Note**
    If the Koha system preference 'finesMode' is set to 'production', the fines
    are charged to the patron accounts. If set to 'test', the fines are calculated
    but not applied.

    **Note**
    Fines will not be applied on a holiday.

    **PARAMETERS**
    -  -h|--help

       -  get help message

    -  -l|--log

       -  log the output to a file (optional if the -o parameter is given)

    -  -o|--out

       -  output directory for logs (defaults to env or /tmp if the directory does not exist)

    -  -v|--verbose

       -  verbose mode

    -  -m|--maxdays

       -  how many days back of overdues to process

       -  this can improve performance by simply the number of records that need
          to be processed. It can be safe to limit the overdues processed to those
          under X days overdues given that circulation policy often caps fines at
          a maximum after a number of days.

.. _cron-staticfines-label:

Static fines
^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/staticfines.pl

Does: charges a single static fine for any/all overdues a patron currently has
outstanding. The charge amount is either defined on the command line per
borrower category or will use the circulation rules associated with the oldest
overdue item the patron has currently checked out (for the first fine period only)
Once charged, the fine is static: No new fines will be added until the existing
fine is paid off in full.

Frequency suggestion: nightly

    **Note**
    If the Koha system preference 'finesMode' is set to 'production', the fines
    are charged to the patron accounts. If set to 'test', the fines are calculated
    but not applied.

    **Note**
    Fines won't be applied on a holiday.

.. _cron-writeoff-debt-label:

Batch writeoff charges
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: :code:`misc/cronjobs/writeoff_debts.pl`

Does: writes off outstanding charges in patron accounts.

    **PARAMETERS**

    .. Note::

       The options to select the debt records to writeoff are cumulative. For
       example, supplying both :code:`--added_before` and :code:`--type`
       specifies that the accountline must meet *both* conditions to be selected
       for writeoff.

    .. Note::

       You must use at least one of the filtering options for the script to run.
       This is to prevent an accidental 'writeoff all' operation.

    -  :code:`-h | --help`

       -  Displays help message.

    -  :code:`-v | --verbose`

       -  Verbose output.

    -  :code:`--added-before`

       -  Write off charges added before the specified date.

       -  Dates should be in ISO format, e.g., 2013-07-19, and can be generated
          with :code:`date -d '-3 month' --iso-8601`.

    -  :code:`--added-after`

       -  Write off charges added after the specified date.

       -  Dates should be in ISO format, e.g., 2013-07-19, and can be generated
          with :code:`date -d '-3 month' --iso-8601`.

       .. Admonition:: Version

          The :code:`--added-after` parameter was added in Koha version 23.11.

    -  :code:`--category-code`

       -  Write off charges of patrons belonging to the specified
          :ref:`categories <patron-categories-label>`.

       -  Repeatable.

       .. Admonition:: Version

          The :code:`--category-code` parameter was added in Koha version 23.11.

    -  :code:`--type`

       -  Write off charges of the specified type.

       -  Accepts a list of :ref:`debit type codes <debit-types-label>`.

    -  :code:`--file`

       -  Write off charges passed as one accountlines_id per line in this file.

       -  If other criteria are defined it will only writeoff those in the file
          that match those criteria.

    -  :code:`--confirm`

       -  This parameter is needed to actually writeoff the charges.

       -  Running the script without this parameter will only output which
          charges would have been written off.

     **USAGE EXAMPLES**

     ::

      writeoff_debts.pl --added_after 2023-06-20 --confirm

     Will write off charges added after 2023-06-20.

     ::

      writeoff_debts.pl --added_before `date -d '-3 month' --iso-8601` --category-code K --confirm

     Will write off charges older than 3 months for patrons in the 'K' category.

.. _cron-debar-patrons-with-fines-label:

Restrict patrons with fines
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. Admonition:: Version

   This script was added to Koha in version 23.11.

Script path: misc/cronjobs/debar_patrons_with_fines.pl

Does: Adds a manual restriction to patrons with more than X amount in unpaid
charges.

Frequency suggestion: nightly or depending on needs

**PARAMETERS**

-  :code:`-h | --help`

   -  Displays the help message.

-  :code:`-a | --amount`

   - Minimum amount the patron owes in order to be restricted.

   -  Defaults to 0, meaning anyone who owes anything will be restricted.

-  :code:`-m | --message`

   -  Message to be added as the restriction comment.

-  :code:`-f | --messagefile`

   -  File that contains the message to be added as the restriction comment.

-  :code:`-e | --expiration`

   -  Expiration date for the restriction.

-  :code:`-c | --confirm`

   -  Use this parameter to confirm the changes.

   -  Without this parameter, no patrons will be restricted.

-  :code:`-v | --verbose`

   - Shows which patrons are affected.

**USAGE EXAMPLES**

::

 debar_patrons_with_fines.pl -a 5 -m "Fines" -v

Will show which patrons have more than 5 in unpaid fees, but will not actually
restrict them (missing :code:`--confirm` parameter).

::

 debar_patrons_with_fines.pl -a 5 -m "Fines" -e '2024-12-31' -v -c

Will restrict patrons who owe more than 5, the restriction will have the
comment "Fines" and will expire on 2024-12-31. The script output will also show
which patrons were restricted.

.. _cron-long-overdues-label:

Long overdues
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/longoverdue.pl

Does: allows one to specify delays for changing items to different lost
statuses, and optionally charge for them using the replacement price
listed on the item record.

Frequency suggestion: nightly

.. Note::

   Staff can control some of the parameters for the longoverdue cron job with the
   :ref:`DefaultLongOverdueLostValue and DefaultLongOverdueDays <defaultlongoverduelostvalue-and-defaultlongoverduedays-label>`,
   :ref:`DefaultLongOverdueSkipLostStatuses <defaultlongoverdueskiploststatuses-label>`,
   :ref:`DefaultLongOverdueChargeValue <DefaultLongOverdueChargeValue-label>`,
   :ref:`DefaultLongOverduePatronCategories <defaultlongoverduepatroncategories-label>`, and
   :ref:`DefaultLongOverdueSkipPatronCategories <defaultlongoverdueskippatroncategories-label>`
   system preferences.

**PARAMETERS**

-  :code:`-l | --lost`

   -  This option takes the form of n=lv, where n is the number of days overdue,
      and lv is the value from the
      :ref:`LOST authorized value category <existing-values-label>` the item
      should be set to after the number of days.

   -  The :ref:`DefaultLongOverdueLostValue and DefaultLongOverdueDays <defaultlongoverduelostvalue-and-defaultlongoverduedays-label>`
      system preferences can be used to set these two values from the staff
      interface instead of from the cron job directly. If the system preferences
      are set, there is no need to use the :code:`--lost` parameter.

-  :code:`-c | --charge`

   -  This specifies which :ref:`lost status <9521-lost-status-label>` triggers
      Koha to charge the item's :ref:`replacement cost <952v-replacement-cost-label>`
      to the patron.

   -  The :ref:`DefaultLongOverdueChargeValue <DefaultLongOverdueChargeValue-label>`
      system preference can be used to set the value from the staff interface
      instead of from the cron job directly.

   -  If neither the :code:`--charge` parameter nor the
      :ref:`DefaultLongOverdueChargeValue <DefaultLongOverdueChargeValue-label>`
      are set, the long overdue process will not charge the patron for the lost
      item.

-  :code:`--confirm`

   -  This parameter is required for the script to change values. Without this
      option, the script will report the number of affected items without
      modifying any records.

-  :code:`-v | --verbose`

   -  This parameter prints out the number of affected items.

-  :code:`--quiet`

   -  This parameter suppresses the regular output.

-  :code:`--maxdays`

   -  This parameter specifies the end of the range of overdue days to deal with.

   -  If this parameter is not specified, it defaults to 366.

-  :code:`--mark-returned`

   -  This parameter removes the long overdue items from the patrons' checkouts.

   -  The :ref:`MarkLostItemsAsReturned <marklostitemsasreturned-label>`
      system preference can be used to set this parameter from the staff interface
      instead of from the cron job directly.

-  :code:`-h | --help`

   -  This parameter displays a short help message and exits.

-  :code:`-man | --manual`

   -  This parameter displays the entire help message and exits.

-  :code:`--category`

   -  This parameter is used to limit the processing to a specific
      :ref:`patron category <patron-categories-label>`. All other categories
      will be excluded.

   -  This parameter is repeatable to include multiple categories.

   -  The :ref:`DefaultLongOverduePatronCategories <defaultlongoverduepatroncategories-label>`
      system preference can be used to set the categories to be included from
      the staff interface instead of from the cron job directly.

   .. Important::

      This parameter cannot be used with :code:`--skip-category`.

      Similarly, the
      :ref:`DefaultLongOverduePatronCategories <defaultlongoverduepatroncategories-label>`
      system preference cannot be used with the
      :ref:`DefaultLongOverdueSkipPatronCategories <defaultlongoverdueskippatroncategories-label>`
      system preference.

-  :code:`--skip-category`

   -  This parameter is used to exclude a specific
      :ref:`patron category <patron-categories-label>` from the process. All
      other categories will be included.

   -  This parameter is repeatable to exclude multiple categories.

   -  The :ref:`DefaultLongOverdueSkipPatronCategories <defaultlongoverdueskippatroncategories-label>`
      system preference can be used to set the categories to be excluded from
      the staff interface instead of from the cron job directly.

   .. Important::

      This parameter cannot be used with :code:`--category`.

      Similarly, the
      :ref:`DefaultLongOverdueSkipPatronCategories <defaultlongoverdueskippatroncategories-label>`
      system preference cannot be used with the
      :ref:`DefaultLongOverduePatronCategories <defaultlongoverduepatroncategories-label>`
      system preference.

-  :code:`--list-categories`

   -  This parameter lists the available :ref:`patron categories <patron-categories-label>`
      which can be used in :code:`--category` or :code:`--skip-category` and
      exits.

-  :code:`--library`

   -  This parameter is used to limit the processing to a specific
      :ref:`library <libraries-label>` code. All other libraries will be
      excluded.

   -  This parameter is repeatable to include multiple libraries.

   -  The selected libraries follow the :ref:`CircControl <circcontrol-label>`
      system preference.

   .. Important::

      This parameter cannot be used with :code:`--skip-library`.

-  :code:`--skip-library`

   -  This parameter is used to exclude a specific
      :ref:`library <libraries-label>` from the process. All other libraries
      will be included.

   -  This parameter is repeatable to exclude multiple libraries.

   -  The selected libraries follow the :ref:`CircControl <circcontrol-label>`
      system preference.

   .. Important::

      This parameter cannot be used with :code:`--library`.

-  :code:`--itemtype`

   -  This parameter is used to limit the processing to a specific
      :ref:`item type <item-types-label>` code. All other item types will be
      excluded.

   -  This parameter is repeatable to include multiple item types.

   .. Important::

      This parameter cannot be used with :code:`--skip-itemtype`.

-  :code:`--skip-itemtype`

   -  This parameter is used to exclude a specific
      :ref:`item type <item-types-label>` from the process. All other item types
      will be included.

   -  This parameter is repeatable to exclude multiple item types.

   .. Important::

      This parameter cannot be used with :code:`--itemtype`.

-  :code:`--list-itemtypes`

   -  This parameter lists the available :ref:`item type <item-types-label>`
      which can be used in :code:`--itemtype` or :code:`--skip-itemtype` and
      exits.

-  :code:`--skip-lost-value`

   -  This parameter is used to exclude a specific
      :ref:`LOST value <existing-values-label>` from the process. All other
      values will be included.

   -  The :ref:`DefaultLongOverdueSkipLostStatuses <defaultlongoverdueskiploststatuses-label>`
      system preference can be used to set the lost values to be excluded from
      the staff interface instead of from the cron job directly.

**USAGE EXAMPLES**

::

  misc/cronjobs/longoverdue.pl --lost 30=1 --confirm

Will set the lost status to 1 for all items overdue for more than 30 days (up
to 366 days).

::

  misc/cronjobs/longoverdue.pl --lost 60=2 --charge 2 --confirm

Will set the lost status to 2 for all items overdue for more than 60 days (up
to 366 days), and charge the patrons the replacement cost.

.. _cron-track-total-checkouts-label:

Track total checkouts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/update\_totalissues.pl

Does: updates the biblioitems.totalissues field in the database with the
latest tally of checkouts based on historical issue statistics.

Frequency suggestion: nightly

    **Warning**

    If the time on your database server does not match the time on your Koha
    server you will need to take that into account, and probably use the
    --since argument instead of the --interval argument for incremental
    updating.

    **Note**

    This cronjob can be used if there is a performance concern. Otherwise,
    use the UpdateTotalIssuesOnCirc System preference.

.. _cron-generate-patron-file-for-offline-circulation-label:

Generate patron file for offline circulation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/create\_koc\_db.pl

Does: generates the borrowers.db file for use with the
:ref:`Koha offline circulation <offline-circ-tool-for-windows-label>` tool

Frequency suggestion: weekly

.. _cron-automatic-renewal-label:

Automatic renewal
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/automatic\_renewals.pl

Does: renews items if you're allowing automatic
renewal with your :ref:`circulation and fines rules <circulation-and-fines-rules-label>`.

Frequency suggestion: nightly

    **Important**

    To run this properly, you must use the --confirm parameter, otherwise it
    will only run in test mode

    **PARAMETERS**
    -  -h|--help

       -  get help message

    -  --send-notices

       -  sends the AUTO_RENEWALS notice to patrons if the automatic renewal has
          been done

    -  -v|--verbose

       -  verbose mode

    -  -c|--confirm

       -  without this parameter no changes will be made, the script will run in
          test mode

       -  without this parameter, the script will default to verbose mode as well

.. _cron-automatic-checkin-label:

Automatic checkin
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/automatic\_checkin.pl

Does: automatically checks in items after the loan period. This is set at the
:ref:`item type level <item-types-label>`.

Frequency suggestion: nightly

.. Note::

   Optionally, holds can be filled automatically when items are checked in with
   this script. This option is enabled with the
   :ref:`AutomaticCheckinAutoFill <automaticcheckinautofill-label>` system
   preference.

.. _cron-recalls-label:

Recalls
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-expire-recalls-label:

Expire recalls
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/recalls/expire\_recalls.pl

Does: automatically marks as expired recalls that

   -  have been requested, but have not been fulfilled and are past their
      expiry date

   -  recalls that have been awaiting pickup longer than the pickup period in
      the :ref:`circulation rules <defining-circulation-rules-label>` or the
      period set in the :ref:`RecallsMaxPickUpDelay <RecallsMaxPickUpDelay-label>` system preference

Frequency suggestion: nightly

.. _cron-overdue-recalls-label:

Overdue recalls
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/recalls/overdue\_recalls.pl

Does: sets a recalled item as overdue if it hasn't been returned by the
adjusted due date

Frequency suggestion: nightly

.. _cron-patrons-label:

Patrons
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-delete-patrons-label:

Batch delete patrons
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/delete\_patrons.pl

Does: deletes patron records in batch based on specified parameters. This script
will delete patrons even if they have holds, ILL requests, suggestions or
restrictions. It will not delete and instead skip patrons who are guarantors for
other accounts, have loans, have money owing or in credit, are marked as
protected, have staff permissions.

Frequency suggestion: nightly for regular removal of patrons based on date
periods.

.. Tip::

   The options to select the patron records to delete are cumulative. For
   example, supplying both :code:`--expired_before` and :code:`--library`
   specifies that patron records must meet *both* conditions to be selected for
   deletion.

**PARAMETERS**

-  :code:`-h` or :code:`--help`

   -  Display help message.

-  :code:`-v` or :code:`--verbose`

   -  Verbose mode.

-  :code:`-c` or :code:`--confirm`

   -  Add this option after your other parameters to actually delete patrons.

   -  Without it, the script will only report on the patron records it would
      have deleted.

.. Note::

   All dates should be in ISO format, e.g., 2024-07-22. Periods can be generated
   with :code:`date -d '-3 month' --iso-8601`.

-  :code:`--not_borrowed_since`

   -  Delete patrons who have not borrowed since this date.

   .. Warning::

      Patrons who have all their old checkouts anonymized will have an
      empty circulation history; they will be deleted if this option is used.
      Anonymization can happen because the patron has borrowers.privacy = 2,
      through :ref:`cronjobs doing anonymization <cron-anonymize-patron-data-label>`
      or by the :ref:`patron choosing to anonymize their history in the OPAC <your-privacy-label>`.

-  :code:`--expired_before`

   -  Delete patrons whose account expiration date is before this date.

-  :code:`--last_seen`

   -  Delete patrons whose borrowers.lastseen date is before this date.
   
   -  For this parameter to have an effect, the system preference :ref:`TrackLastPatronActivityTriggers <tracklastpatronactivitytriggers-label>`
      must be in use.

-  :code:`--category_code`

   -  Delete patrons who have this category code.

   -  This parameter can be used multiple times for additional category codes,
      e.g. :code:`--category_code AB --category_code CD`

-  :code:`--library`

   -  Delete patrons at this library.

-  :code:`--without_restriction_type`

   .. Admonition:: Version

      This parameter was first introduced in version 25.05 of Koha.

   -  Delete patrons who do not have a restriction of the type specified.
      
      -  In effect, the script will not delete patrons who have restrictions of
         this type. It will delete patrons with any other type of restrictions.
   
   -  This parameter is repeatable, so multiple restriction types can be
      specified.

**USAGE EXAMPLES**

.. code-block::

   delete_patrons.pl --category_code AB --library PVL
   --expired_before 2026-01-01 --confirm

Will delete patrons in category code AB from library PVL whose accounts expired
before 1 January 2026.

.. code-block::

   delete_patrons.pl --last_seen `date -d '-12 month' --iso-8601`
   --without_restriction_type RETAIN --confirm

Will delete patrons whose last seen date is more than 12 months ago and who do
not have a restriction of type RETAIN.

.. _cron-anonymize-patron-data-label:

Anonymize patron data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/batch\_anonymise.pl

Does: removes borrowernumbers
from circulation history so that the stats are kept, but the patron
information is removed for privacy reasons.

.. _cron-pseudonymize-existing-statistics-label:

Pseudonymize existing statistics
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. Admonition:: Version

	This script was first introduced in version 24.05 of Koha.

Script path: misc/maintenance/pseudonymize\_statistics.pl 

Does: backfills the pseudonymized_transactions table with older transactions
from the statistics table.

The pseudonymized_transactions table starts filling when the :ref:`Pseudonymization system preference <pseudonymization-prefs>`
is enabled. If your library wants to use pseudonymized transactions from the
time before the system preference was enabled, you can use this script to
pseudonymize existing (previous) statistics.

Frequency: rather than being run regularly, this script is more useful as a
one-off. Once pseudonymization is enabled and the script has run once, there
should be no need to run it again.

**PARAMETERS**

-  :code:`-h` or :code:`--help`

   -  Display help message.

-  :code:`-v` or :code:`--verbose`

   -  Verbose mode.

-  :code:`-c` or :code:`--confirm`

   -  Confirm flag: add this option after your other parameters. Without it,
      the script will run in test mode and no changes will be made.

-  :code:`-b` or :code:`--before`

   -  Specify a date and time. Any transactions performed at this time or before
      will be pseudonymized.

      -  The date and time should be in the format `"YYYY-MM-DD HH:MM:SS"`.

      -  If using only a date, you can format it as `YYYY-MM-DD`.
   
   -  This is useful if you have had pseudonymization running for a while and
      just need to pseudonymize transactions dating from before you enabled it.
   
   -  If you run the script without this parameter, all statistics dated from
      just before the current time will be pseudonymized.

.. Tip::

   Check how far back entries date to in your statistics table before using this
   script. If necessary, trim statistics with the
   :ref:`cleanup\_database.pl script <cron-clean-up-database-label>`.

**USAGE EXAMPLE**

   .. code-block::

      pseudonymize_statistics.pl --before "2024-12-31 23:59:59" --confirm

   Creates transactions in the pseudonymized_transactions table from
   transactions in the statistics table dated 31 December 2024 at 23:59:59 or
   before.

.. _cron-restrict-patrons-failed-notices-label:

Restrict patrons with failed notices
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. Admonition:: Version

	This script was first introduced in version 24.11 of Koha.

Script path: misc/cronjobs/restrict\_patrons\_with\_failed\_notices.pl

Does: adds restrictions to patrons' accounts when they are intended recipients
of email or SMS notices that failed to send.

Requires: :ref:`RestrictPatronsWithFailedNotices <restrictpatronswithfailednotices-label>`

Frequency: weekly. By default, the script affects notices failed in the last 7
days.

**PARAMETERS**

-  :code:`-h` or :code:`--help`

   -  Display help message.

-  :code:`-v` or :code:`--verbose`

   -  Verbose mode.

-  :code:`-c` or :code:`--confirm`

   -  Confirm flag: the script will alter the database, placing a restriction on
      patrons with failed SMS and email notices.

.. _cron-update-patron-categories-label:

Update patron categories
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/update\_patrons\_category.pl

Does: Updates the patron category of patrons matching the given criteria to
another specified patron category. This can be used to convert child patrons
from a child patron category to an adult patron category when they reach
the upper age limit defined in the :ref:`patron category <patron-categories-label>`.

This script replaces the j2a.pl script.

Frequency suggestion: nightly

    **DESCRIPTION**

    This script is designed to update patrons from one category to another using
    the criteria specified using command line arguments.

    **PARAMETERS**

    -  --too\_old
       Update, if patron is over the upper age limit of their current
       :ref:`patron category <patron-categories-label>`.

    -  --too\_young
       Update, if patron is below the minimum age limit of their
       :ref:`patron category <patron-categories-label>`.

    -  --fo=X|--fineover=X
       Update, if the total fine amount on the patron account is over X.

    -  --fu=X|--fineunder=X
       Update, if the total fine amount on the patron account is below X.

    -  --rb=date|regbefore=date
       Update, if the registration date of the patron is before the given date.

    -  --ra=date|regafter=date
       Update, if the registration date of the patron is after the given date.

    -  -d --field name=value
       Update, if the given condition is met. <name> has to be replaced by a column name
       of the borrowers table. The condition is met, if the the content of the field equals <value>.

    -  --where <conditions>
       Update, if the SQL <where> clause is met.

    - -v|--verbose
      Verbose mode: Without this flag only fatal errors are reported.

    - -c|--confirm
      Commits the changes to the database. No changes will be made unless this argument is added to the
      command.

    - -b|--branch <branchcode>
      Update, if the home branch of the patron matches the <branchcode> given.

    - -f|--form <categorycode>
      Update, if the patron currently has this patron category.

    - -t|--to <categorycode>
      Update the patrons matching the criteria to this patron category.

    **USAGE EXAMPLES**

    "update\_patrons\_category.pl"

    "update\_patrons\_category.pl" -b=<branchcode> -f=<categorycode> -t=<categorycode> -c"
    (Processes a single branch, and updates the patron categories from
    category to category)

    "update\_patrons\_category.pl" -f=<categorycode> -t=<categorycode> -v"
    (Processes all branches, shows all messages, and reports the patrons who would be
    affected. Takes no action on the database)

.. _cron-borrowers-messaging-preferences-label:

Update patrons' messaging preferences
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/maintenance/borrowers-force-messaging-defaults.pl

Does: updates patrons' messaging preferences to the default values set in the
:ref:`patron categories <patron-categories-label>`.

Messaging preferences defaults are automatically set when
:ref:`adding a new patron <add-a-new-patron-label>` or when
:ref:`importing patrons with the patron import tool <patron-import-label>`.
However, if you import patrons directly in the database, these messaging
preferences will not be set.

There is no suggested frequency. This is a tool to be used when needed, although
if you regularly import patrons directly in the database (through a third-party,
for example), you can add it to your crontab.

    **DESCRIPTION**

    If the :ref:`EnhancedMessagingPreferences <enhancedmessagingpreferences-label>`
    system preference is enabled after borrowers have been created in the DB,
    those borrowers won't have messaging transport preferences default values as
    defined for their borrower category. So you would have to modify each
    borrower one by one if you would like to send them 'Hold Filled' notice
    for example.

    This script creates/overwrites messaging preferences for all borrowers and sets
    them to default values defined for the category they belong to (unless you
    use the options -not-expired or -no-overwrite to update a subset).

    **PARAMETERS**

    -  :code:`--help`

       -  Display help message.

    -  :code:`--doit`

       -  Update the patrons. The script will not update patrons' messaging
          preferences without this option. It will only list the patrons who
          would have been updated.

    -  :code:`--not-expired`

       -  Only update patrons who are still active (whose files are not yet
          expired).

    -  :code:`--no-overwrite`

       -  Only update patrons without any messaging preferences. This option will
          skip patrons who have already set their preferences.

    -  :code:`--category`

       -  Only update patrons from the specified category.

       .. Warning::

          This option **cannot** be repeated.

          For example:

          ::

            borrowers-force-messaging-defaults.pl --doit --category PT --category B

          will only update patrons from category B (the last category specified).

    -  :code:`--library`

       -  Will only update patrons whose home library matches the given branchcode.

        .. Admonition:: Version

           The :code:`--library` parameter was added in Koha version 23.11.

    -  :code:`--message-name`

       -  Will only update preferences for the specific message.

       -  The list of values can be found in
          installer/data/mysql/mandatory/sample_notices_message_attributes.sql,
          in message_attributes.message_name in the database, or in the
          :ref:`notices and slips tool <existing-notices-and-slips-label>`.

        .. Admonition:: Version

           The :code:`--message-name` parameter was added in Koha version 23.11.

    -  :code:`--since`

       -  Only update patrons enrolled since the specified date.

       .. Note::

          This option can use specific or relative dates.

          For example:

          ::

            borrowers-force-messaging-defaults.pl --doit --since "2022-07-12"

          will only update patrons enrolled since July 12, 2022.

          And::

            borrowers-force-messaging-defaults.pl --doit --since `date -d "1 day ago" '+%Y-%m-%d'

          will only update patrons enrolled since yesterday.

    **USAGE EXAMPLES**

    .. code-block::

      borrowers-force-messaging-defaults.pl --doit

    Updates all patrons to give them the default messaging preferences values
    from their respective category.

    .. code-block::

      borrowers-force-messaging-defaults.pl --doit --not-expired

    Updates all patrons whose memberships are not expired to give them the
    default messaging preferences values from their respective category.

    .. code-block::

      borrowers-force-messaging-defaults.pl --doit --category PT

    Updates all patrons in the PT category to give them the default messaging
    preferences for that category.

    .. code-block::

      borrowers-force-messaging-defaults.pl --doit --no-overwrite --since "2022-03-01"

    Updates patrons who do not have any messaging preferences set and who are
    enrolled since March 1st, 2022.

    .. code-block::

       borrowers-force-messaging-defaults.pl --doit --no-overwrite --since `date -d "1 day ago" '+%Y-%m-%d'

    Updates patrons who do not have any messaging preferences set and who are
    enrolled since yesterday.

    .. code-block::

      borrowers-force-messaging-defaults.pl --doit --library CPL

    Updates patrons whose home library is CPL.

    .. code-block::

      borrowers-force-messaging-defaults.pl --doit --message-name Item_due

    Updates preferences for the "Item due" message only.

.. _cron-notices-label:

Notices
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-message-queue-label:

Message queue
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/process\_message\_queue.pl

Does: processes the message queue to send outgoing emails and SMS messages to
patrons. Messages are queued in the message queue by other scripts, such as
:ref:`advance\_notices.pl <cron-advanced-notice-label>`,
:ref:`overdue\_notices.pl <cron-overdue-notice-label>`, and
:ref:`holds\_reminder.pl <cron-holdsreminder-label>`.

Frequency suggestion: 1-4 hours

    **DESCRIPTION**

    This script processes the message queue in the message_queue database
    table. It sends out the messages in that queue and marks them
    appropriately to indicate success or failure. It is recommended that
    you run this regularly from cron, especially if you are using the
    :ref:`advance_notices.pl <cron-advanced-notice-label>` script.

    **PARAMETERS**

    -  -u | --username

       -  Username of the mail account used to send the notices.

    -  -p | --password

       -  Password of mail account used to send the notices.

    -  -t | --type

       -  If supplied, only processes this type of message. Possible values are

          -  email

          -  sms

       -  Repeatable

    -  -c | --code

       -  If supplied, only processes messages with this
          :ref:`letter code <existing-notices-and-slips-label>`.

       -  Repeatable.

    -  -l | --limit

       -  The maximum number of messages to process for this run.

    -  -m | --method

       -  Authentication method required by SMTP server (see perldoc Sendmail.pm
          for supported authentication types).

    -  -h | --help

       -  Help message.

    -  -v | --verbose

       -  Provides verbose output to STDOUT.

    -  -w | --where

       -  Filter messages to send with additional conditions in a where clause.

.. _cron-advanced-notice-label:

Advance notices
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/advance\_notices.pl

Does: prepares "pre-due" notices and "item due" notices for patrons who
request them, prepares notices for patrons for items just due or coming
due soon, requires setting
:ref:`EnhancedMessagingPreferences <enhancedmessagingpreferences-label>` to
'Allow'

Frequency suggestion: nightly

.. Note::

   This script does not actually send the notices. It queues them in
   the :ref:`message queue <cron-message-queue-label>` for later.

.. _cron-overdue-notice-label:

Overdue notice
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/overdue\_notices.pl

Does: prepares messages to alert patrons of overdue messages (both via
email and print)

Frequency suggestion: nightly

    **DESCRIPTION**

    This script creates and queues the overdue notices according to the
    parameters set in the
    :ref:`overdue notice/status triggers tool <overdue-notice/status-triggers-label>`.

    **PARAMETERS**

    -  -n | --nomail

       -  Do not send any email. Overdue notices that would have been sent to
          the patrons or to the admin are printed to standard out. CSV data (if
          the --csv flag is set) is written to standard out or to any CSV
          filename given.

    -  --max <days>

       -  Maximum days overdue to deal with.

       -  Items overdue since longer than max days are assumed to be handled
          somewhere else, probably the :ref:`longoverdues <cron-long-overdues-label>`
          script. They are therefore ignored by this script. No notices are
          sent for them, and they are not added to any CSV files.

       -  Defaults to 90 days.

    -  --library <branchcode>

       -  Only deal with overdues from this library.

       -  Use the value in the branches.branchcode table.

       -  This parameter is repeatable, to process overdues for a group of
          libraries.

    -  --csv <filename>

       -  Produces a CSV file.

       -  If the -n (no mail) flag is set, this CSV data is sent to standard
          out or to a filename if provided. Otherwise, only overdues that could
          not be emailed are sent in CSV format to the admin.

    -  --html <directory>

       -  Output html to a file in the given directory.

       -  If a patron does not have an email address or if the -n (no mail) flag
          is set, an HTML file is generated in the specified directory. This
          can be downloaded or further processed by library staff.

       -  The file will be called notices-YYYY-MM-DD.html and placed in the
          directory specified.

    -  --text <directory>

       -  Output plain text to a file in the given directory.

       -  If a patron does not have an email address or if the -n (no mail) flag
          is set, a text file is generated in the specified directory. This can
          be downloaded or further processed by library staff.

       -  The file will be called notices-YYYY-MM-DD.txt and placed in the
          directory specified.

    -  --itemscontent <list of fields>

       -  Item information in templates.

       -  Takes a comma separated list of fields that get substituted into
          templates in places of the \<\<items.content\>\> placeholder.

       -  Defaults to due date,title,barcode,author

       -  Other possible values come from fields in the biblio, items and issues
          tables.

    -  --borcat <categorycode>

       -  Prepare only overdue notices for specified patron categories.

       -  This parameter is repeatable, to include several patron categories.

       -  Use the value in categories.categorycode.

    -  --borcatout <categorycode>

       -  Do not prepare overdue notices for specified patron categories.

       -  This parameter is repeatable, to exclude several patron categories.

       -  Use the value in categories.categorycode.

    -  - t | --triggered

       -  This option causes a notice to be generated if and only if an item is
          overdue by the number of days defined in the
          :ref:`overdue notice trigger <overdue-notice/status-triggers-label>`.

       -  By default, a notice is sent each time the script runs, which is
          suitable for less frequent run cron script, but requires syncing
          notice triggers with the cron schedule to ensure proper behavior.

       -  Add the --triggered option for daily cron, at the risk of no notice
          being generated if the cron fails to run on time.

    -  --test

       -  This option makes the script run in test mode.

       -  In test mode, the script won't make any changes on the DB. This is
          useful for debugging configuration.

    -  --list-all

       -  By default, \<\<items.content\>\> lists only those items that fall in
          the range of the currently processing notice.

       -  Choose --list-all to include all overdue items in the list
          (limited by the --max setting).

    -  --date <yyyy-mm-dd>

       -  Emulate overdues run for this date.

    -  --email <email_type>

       -  Specify the type of email that will be used.

       -  Can be 'email', 'emailpro' or 'B_email'.

       -  This parameter is repeatable.

    -  --frombranch

       -  Organize and send overdue notices by home library (item-homebranch) or
          checkout library (item-issuebranch).

       -  Defaults to item-issuebranch.

       .. Note::

          This option is only used if the :ref:`OverdueNoticeFrom <OverdueNoticeFrom-label>` system
          preference is set to 'command-line option'.

    **USAGE EXAMPLES**

    "overdue\_notices.pl"

    (All libraries are processed individually, and notices are
    prepared for all patrons with overdue items for whom we have email
    addresses. Messages for those patrons for whom we have no email
    address are sent in a single attachment to the library administrator's
    email address, or to the address in the :ref:`KohaAdminEmailAddress <KohaAdminEmailAddress-label>` system
    preference.)

    "overdue\_notices.pl -n --csv \/tmp\/overdues.csv"

    (Sends no email and populates \/tmp\/overdues.csv with information about
    all overdue items.)

    "overdue\_notices.pl --library MAIN max 14

    (Prepares notices of overdues in the last 2 weeks for the MAIN library.)

.. Note::

   This script does not actually send the notices. It queues them in
   the :ref:`message queue <cron-message-queue-label>` to be sent later or
   generates the HTML for printing.

.. Note::

   See also:

   The :ref:`misc/cronjobs/advance\_notices.pl <cron-advanced-notice-label>`
   script allows you to send messages to patrons in advance of their items
   becoming due, or to alert them of items that have just become due.

   The :ref:`misc/cronjobs/process\_message\_queue.pl <cron-message-queue-label>`
   script sends the emails.

.. _cron-holdsreminder-label:

Holds reminder
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/holds/holds\_reminder.pl

Does: prepares reminder messages to be sent to patrons with waiting holds.

:ref:`EnhancedMessagingPreferences <enhancedmessagingpreferences-label>` must be
set to 'Allow', and patrons must have requested to have this notice (either
through the :ref:`Messaging tab <your-messaging-label>` in their online account
in the OPAC, if :ref:`EnhancedMessagingPreferencesOPAC <enhancedmessagingpreferencesopac-label>`
is set to 'Show', or in their
:ref:`messaging preferences <advance-notices-and-hold-notices-label>` in the
staff interface).

Frequency suggestion: nightly

    **PARAMETERS**

    -  -c | --confirm

       -  Confirm flag, no email will be generated if this parameter is not set

    -  -date <YYYY-MM-DD>

       -  Send notices as would have been sent on a specific date

    -  -days <number of days>

       -  Number of days the hold has been waiting

       -  If this parameter is not set, a notice will be sent to all patrons
          with waiting holds

       -  Optional parameter

    -  -holidays

       -  Use the calendar exclude holidays from waiting days

    -  -lettercode <lettercode>

       -  Code of the :ref:`predefined notice <existing-notices-and-slips-label>`
          to use

       -  Optional parameter, the default is HOLD\_REMINDER

    -  -library <branchcode>

       -  Only deal with holds from this library

       -  This flag is repeatable, to select notices for a group of libraries

    -  -mtt <message_transport_type>

       -  Type of messages to send (email, sms, print)

          -  'email' and 'sms' will fall back to 'print' if the patron does not
             have an email address/phone number

       -  The default is to use the patrons'
          :ref:`messaging preferences <advance-notices-and-hold-notices-label>`
          for the 'Hold reminder' notice

       -  Passing this parameter will force send even if the patron has not
          chosen to receive hold reminder notices

       -  This can be repeated to send various notices

    -  -t | --triggered

       -  Include only holds <days> days waiting, and not longer

       -  If this is not set, the script will send messages for all holds
          waiting for equal to or more than <days> days

       -  This option is useful if the cron is being run daily to avoid
          spamming the patrons

       -  Optional parameter

    -  -v

       -  Verbose

       -  Without this flag set, only fatal errors are reported.

       -  If verbose is set but not confirm, a list of notices that would have
          been sent to the patrons are printed to standard out

    -  -help

       -  Brief help message

    -  -man

       -  Full documentation

       **EXAMPLES**

       The following are examples of this script:

       ::

         holds_reminder.pl -library MAIN -days 14

       prepares notices of holds waiting for 2 weeks for the MAIN library

       ::

         holds_reminder.pl -lettercode LATE_HOLDS -library MAIN -days 14

      prepares notices of holds waiting for 2 weeks for the MAIN library, using
      the 'LATE_HOLDS' notice template

.. _cron-printoverdues-label:

Print overdues
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/printoverdues.sh

Does: generates PDF files from HTML files in directories and prints them

.. _cron-print-hold-notices-label:

Print hold notices
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/gather\_print\_notices.pl

Does: looks through the message queue for hold notices that didn't go
through because the patron didn't have an email address and generates a
print notice

Frequency suggestion: nightly

.. _cron-talking-tech-label:

Talking Tech
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To learn more about setting up this third party product view the
:ref:`Talking Tech <talking-tech-label>` chapter.

.. _cron-sending-notices-file-label:

Sending notices file
'''''''''''''''''''''''''''''''''''''''''''''''

Script path: misc/cronjobs/thirdparty/TalkingTech\_itiva\_outbound.pl

Does: generates Spec C outbound notifications file for Talking
Tech i-tiva phone notification system.

Required by:
:ref:`TalkingTechItivaPhoneNotification <TalkingTechItivaPhoneNotification-label>`

Frequency suggestion: nightly

.. _cron-receiving-notices-file-label:

Receiving notices file
''''''''''''''''''''''''''''''''''''''''''''''''''''

Script path: misc/cronjobs/thirdparty/TalkingTech\_itiva\_inbound.pl

Does: processes received results files for Talking Tech i-tiva
phone notification system.

Required by:
:ref:`TalkingTechItivaPhoneNotification <TalkingTechItivaPhoneNotification-label>`

Frequency suggestion: nightly

.. _cron-notify-patrons-of-expiration-label:

Notify patrons of expiration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/membership\_expiry.pl

Does: sends messages to warn patrons of their card expiration to the
:ref:`message queue <cron-message-queue-label>` cron. Can optionally renew
patron accounts as well.

Requires: :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`

Frequency: nightly


    **PARAMETERS**

       -  :code:`--man`

          -  Prints the manual page and exits.

       -  :code:`--help`

          -  Prints a brief help message and exits.

       -  :code:`-v`

          -  Verbose.

          -  Without this flag set, only fatal errors are reported.

       -  :code:`-n`

          -  Do not send any email. Membership expiry notices that would have
             been sent to the patrons are printed to standard out.

       -  :code:`-c`

          -  Confirm flag: Add this option. The script will only print a
             usage statement otherwise.

       -  :code:`-branch`

          -  Optional branchcode to restrict the cronjob to that branch.

       -  :code:`-before`

          -  Optional parameter to extend the selection with a number of days
             BEFORE the date set by the
             :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`
             system preference.

       -  :code:`-after`

          -  Optional parameter to extend the selection with a number of days
             AFTER the date set by the
             :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`
             system preference.

          -  For example, :code:`--before 100 --after 100` will notify patrons
             who have accounts expiring within a date range of 100 days before
             and 100 days after the
             :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`
             system preference.

       -  :code:`-where`

          -  Use this option to specify a condition. Add "me" (alias) followed
             by the column name from the borrowers table.

          .. Is the "me."" really necessary? In the script, the example is
             --where 'lastseen IS NOT NULL' CCLR 2023-12-20

          -  Spaces, if necessary, must be escaped by a backslash.

          -  Quotes or double quotes must be escaped by a backslash.

          -  For example:

             -  :code:`--where="me.categorycode!=\'YA\'"` will notify patrons
                from categories other than 'YA'

             -  :code:`--where="me.categorycode=\'S\'"` will notify patrons from
                the category 'S' only

             -  :code:`--where 'me.lastseen\ IS\ NOT\ NULL'` will only notify
                patrons who have been seen.

       -  :code:`-letter`

          -  Optional parameter to use another notice than the default:
             MEMBERSHIP\_EXPIRY

       -  :code:`-letter_renew`

           -  Optional parameter to use another renewal notice than the default:
              MEMBERSHIP\_RENEWED

           .. Admonition:: Version

              The :code:`-letter_renew` parameter was added in Koha version 23.11.

       -  :code:`-active`

          -  Followed by a number of months.

          -  Optional parameter to include active patrons only (active within
             passed number of months).

          -  This parameter needs the
             :ref:`TrackLastPatronActivityTriggers <tracklastpatronactivitytriggers-label>`
             system preference.

          -  Cannot be used with :code:`-inactive` below, the two parameters
             are mutually exclusive

           .. Admonition:: Version

              The :code:`-active` parameter was added in Koha version 23.11.

       -  :code:`-inactive`

          -  Followed by a number of months.

          -  Optional parameter to include inactive patrons only (inactive since
             passed number of months).

          -  This parameter needs the
             :ref:`TrackLastPatronActivityTriggers <tracklastpatronactivitytriggers-label>`
             system preference.

          -  Cannot be used with :code:`-active` above, the two parameters are
             mutually exclusive

           .. Admonition:: Version

              The :code:`-inactive` parameter was added in Koha version 23.11.

       -  :code:`-renew`

          -  Optional parameter to automatically renew patrons instead of
             sending them an expiry notice.

          -  They will be informed by a membership renewal notice (the default
             MEMBERSHIP\_RENEWED or a custom one specified by
             :code:`-letter_renew`)

           .. Admonition:: Version

              The :code:`-renew` parameter was added in Koha version 23.11.

    **USAGE EXAMPLES**

   ::

    membership_expiry.pl -c

   Will generate MEMBERSHIP\_EXPIRY notices for patrons whose membership expires
   in the number of days set in
   :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`.

   ::

    membership_expiry.pl -c -renew

   Will renew patrons whose membership expires in the number of days set in
   :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`, and
   generate MEMBERSHIP\_RENEWED notices for them.

   ::

    membership_expiry.pl -c -renew -letter_renew PATRON_RENEWAL

   Will renew patrons whose membership expires in the number of days set in
   :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`, and
   generate the custom "PATRON\_RENEWAL" notices for them. A "PATRON\_RENEWAL"
   notice would have to have been created in the
   :ref:`notices and slips tool <adding-notices-and-slips-label>` beforehand.

   ::

    membership\_expiry.pl -c -before 30

   Will generate MEMBERSHIP\_EXPIRY notices for patrons whose membership expires
   30 days before the number of days set in
   :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`.

   ::

    membership_expiry.pl -c -renew -active 3

   Will renew patrons whose membership expires in the number of days set in
   :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`, and
   who have been active in the last three months ("activity" is determined by
   the :ref:`TrackLastPatronActivityTriggers <tracklastpatronactivitytriggers-label>`
   system preference), and generate MEMBERSHIP\_RENEWED notices for them.

   ::

    membership_expiry.pl -c -inactive 6 -letter INACTIVE_PATRON

   Will generate the custom "INACTIVE\_PATRON" notices for patrons whose
   membership expires in the number of days set in
   :ref:`MembershipExpiryDaysNotice <MembershipExpiryDaysNotice-label>`, and
   who have been inactive for the last six months ("activity" is determined by
   the :ref:`TrackLastPatronActivityTriggers <tracklastpatronactivitytriggers-label>`
   system preference). An "INACTIVE\_PATRON" notice would have to have been
   created in the :ref:`notices and slips tool <adding-notices-and-slips-label>`
   beforehand.


.. _cron-in-processing/book-cart-label:

In processing/book cart
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Script path: misc/cronjobs/cart\_to\_shelf.pl

Does: updates all items with a location of CART to the item's permanent
location.

Required by: :ref:`NewItemsDefaultLocation <NewItemsDefaultLocation-label>`,
:ref:`UpdateItemLocationOnCheckin <UpdateItemLocationOnCheckin-label>`, and
:ref:`UpdateItemLocationOnCheckout <updateitemlocationoncheckout-label>` system
preferences.

Frequency suggestion: hourly

.. _cron-catalog-label:

Catalog
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-import-webservice-batch-label:

Import webservice batch
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/import\_webservice\_batch.pl

Does: processes import batch queues of type 'webservice'.
Batches can also be processed through the UI.

    **Note**

    This script is used for OCLC Connexion

.. cron-oai-pmh-harvesting-label:

OAI-PMH harvesting batch
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. Admonition:: Version

   This script was first introduced in version 24.11 of Koha.

Script path: misc/cronjobs/harvest\_oai.pl

Does: processes the harvesting of records for the :ref:`OAI repositories <oai-repositories-label>`
described in Administration.

Frequency suggestion: weekly; though this will depend on how often records
are created or updated in the repositories you are harvesting.

**PARAMETERS**

-  :code:`-h` or :code:`--help`

   -  Prints a brief help message.

-  :code:`-l` or :code:`--list`

   -  Lists the repositories.

-  :code:`-r` or :code:`--repository`

   -  ID of the repository you want to harvest. You will find this
      information in Koha administration > :ref:`OAI repositories <oai-repositories-label>`.
       
-  :code:`-d` or :code:`-–days`
    
   -  Number of days from which to harvest. For example: harvest records 
      updated or created on the remote repository in the last 10 days).

-  :code:`-v` or :code:`-–verbose`

   -  Verbose mode.

-  :code:`-f` or :code:`-–force`

   -  Forces the harvesting without taking into account the datestamp of the records
      (the date the records were created or last updated).
   
.. Tip::
   
   When harvesting records from a repository for the very first time, run the script
   once with the :code:`-–force` parameter to harvest all existing records.

.. _cron-delete-items-label:

Batch item deletion
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/delete\_items.pl

Does: generates a query against the items database and deletes the items
matching the criteria specified in the command line arguments. A lightweight
batch deletion tool for items, suitable for running in a cron job.

    **PARAMETERS**

    -  :code:`--help`

       -  Prints a brief help message.

    -  :code:`--man`

       -  Prints the manual, with examples.

    -  :code:`--verbose`

       -  Prints the "WHERE" clause generated by the collected :code:`--where`
          arguments, as well as items affected to Standard Out.

       -  The item information printed is

          -  itemnumber

          -  barcode

          -  title

    -  :code:`--where`

       -  The following argument must be a syntactically valid SQL statement
          which is part of the WHERE clause querying the items table.

       -  Repeatable. If there are multiple :code:`--where` parameters, they
          will be joined by AND.

    -  :code:`--del_bibs`

       -  When this parameter is set, if the script deletes the last item attached
          to a bibliographic record, the empty bibliographic record will also be deleted.

       .. Admonition:: Version

          The :code:`--del_bibs` parameter was added in Koha version 25.11.

    -  :code:`--commit`

       -  No items will be deleted unless this parameter is present.

    **USAGE EXAMPLES**

    ::

     delete_items.pl --where "items.withdrawn != 0" --where "items.withdrawn_on < $(date --date="13 month ago" --rfc-3339=date)" --commit

    This will delete items where the withdrawn status is not zero AND where the
    withdrawn date is older than 13 months ago.

    ::

     delete_items.pl --where "itemlost >= '1'" --where "itemlost <='4'" --where "itemlost_on < '2014-04-28'" --commit

   This will delete items where the lost status is between 1 and 4 (inclusively)
   AND that were lost before 2014-04-28.

.. _cron-check-url-quick-label:

Check URL quick
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/check-url-quick.pl

.. Note ::

    This script replaces the deprecated check-url.pl script

Does: checks URLs from biblio records; scans all URLs found by default in
856$u of bibliographic records and displays if resources are available or
not.

    **PARAMETERS**

    -  --host=http://default.tld
       Server host used when URL doesn't have one, i.e. doesn't begin with
       'http:'. For example, if --host=mylib.com, then when 856$u contains
       'img/image.jpg', the url checked is: http://www.mylib.com/image.jpg.

    -  --tags
       Tags containing URLs in $u subfields. If not provided, 856 tag is
       checked. Multiple tags can be specified, for example:

       check-url-quick.pl --tags 310 410 856

    -  --verbose|v
       Outputs both successful and failed URLs.

    -  --html
       Formats output in HTML. The result can be redirected to a file
       accessible by http. This way, it's possible to link directly to the
       bibliographic record in edit mode. With this parameter --host-intranet
       is required.

    -  --host-intranet=http://koha-pro.tld
       Server host used to link to bibliographic record editing page in
       Koha intranet interface.

    -  --timeout=10
       Timeout for fetching URLs. By default 10 seconds.

    -  --maxconn=1000
       Number of simultaneous HTTP requests. By default 200 connections.

.. _cron-delete-records-via-leader-label:

Delete records via leader
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/delete\_records\_via\_leader.pl

Does: attempts to delete any MARC records where the leader character 5 equals 'd'.

     **PARAMETERS**

     -  -c|--confirm
        Script will do nothing without this parameter

     -  -v|--verbose
        Verbose mode

     -  -t|--test
        Test mode, does not delete records. Test mode cannot determine
        if a record/item will be deleted successfully, it will only tell
        you what records and items the script will attempt to delete.

     -  -i|--delete-items
        Try deleting items before deleting record.
        Records with items cannot be deleted.

.. _cron-update-authorities-label:

Update authorities
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/merge\_authorities.pl

Does: updates biblio data with changes to authorities records

    **Note**

    The name of this script is misleading. This script does not merge
    authorities together it instead merges authority data with linked
    bib records. Edits to authority records will be applied to
    bibliographic records that use that authority when this script is
    run.

Required by: :ref:`AuthorityMergeLimit <AuthorityMergeLimit-label>`
system preference

Frequency suggestion: nightly

.. _cron-serials-update-label:

Serials update
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/serialsUpdate.pl

Does: checks if there is a "late" issue on active subscriptions, and if
there is, the script will set it as late, and add the next one as
expected.

Frequency suggestion: nightly

.. _cron-automatic-item-update-label:

Automatic item update
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/automatic\_item\_modification\_by\_age.pl

Does: updates items based on the list of rules set forth in the
:ref:`Automatic item modifications by age <automatic-item-modifications-by-age-label>` tool

Required by: :ref:`Automatic item modifications by age <automatic-item-modifications-by-age-label>`

Frequency suggestions: nightly

.. _cron-stockrotation-label:

Stock rotation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/stockrotation.pl

Does: moves items from one :ref:`stock rotation <stock-rotation-label>` stage to
the next, if they are available for processing.

Each library will receive a report with "items of interest" for them for
today's rota checks. Each item there will be an item that should, according
to Koha, be located on the shelves of that branch, and which should be picked
up and checked in.

.. Note::

   The email sent is based on the SR\_SLIP template. It can be customized in the
   :ref:`Notices and slips tool <notices-and-slips-label>`.

The item will either:

-  have been placed in transit to their new stage library;

-  have been placed in transit to be returned to their current stage library;

-  have just been added to a rota and will already be at the correct library;

Upon check-in,

-  items that need to be transferred elsewhere will be put in transit and a
   message will pop up requesting the item be sent to their new branch.

-  items that are already at the correct library will be checked in and no
   message will pop up.

Required by: :ref:`Stock rotation <stock-rotation-label>` tool

Frequency suggestion: nightly

    **PARAMETERS**

    -  -a|--admin-email

       -  An address to which email reports should also be sent

       -  This is an additional email address to which all email reports will be
          sent, in addition to sending them to branch email addresses.

    -  -b|--branchcode

       -  Select branch to report on for 'email' reports (default: all)

       -  If the 'email' report is selected, you can use the 'branchcode'
          parameter to specify which branch's report you would like to see.

       -  The default is 'all'.

    -  -x|--execute

       -  Actually perform stockrotation housekeeping

       -  By default, this script merely reports on the current status of the
          stock rotation subsystem. In order to actually place items in transit,
          the script must be run with the 'execute' argument.

    -  -r|--report

       -  Select either 'full' or 'email'

       -  The 'report' argument allows you to select the type of report that
          will be emitted.

       -  The default is 'full'.

       -  If the 'email' report is selected, you can use the 'branchcode'
          parameter to specify which branch's report you would like to see.

    -  -S|--Send-all

       -  Send email reports even if the report body is empty

       -  This argument causes even reports with an empty body to be sent.

    -  -s|--send-email

       -  Send reports by email

       -  This argument causes the script to send reports by email.

    -  -h|--help

       -  Display the help message

.. _cron-opac-label:

OPAC
~~~~~~~~~~~~~~~~~~~~~

.. _cron-rss-feeds-label:

RSS feeds
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/rss/rss.pl

Does: produces an RSS XML document for any SQL query (not used for
search results RSS feed). :ref:`Learn more <custom-rss-feeds-label>`.

Frequency suggestion: hourly

.. _cron-authorities-browser-label:

Authorities browser
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/build\_browser\_and\_cloud.pl

Does: generates content for authorities browse in OPAC

Required by: :ref:`OpacBrowser <OpacBrowser-label>` system preference

    **Important**

    This preference and cron job should only be used on French systems.

.. _cron-subject/author-clouds-label:

Subject/author clouds
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/cloud-kw.pl

Does: generates HTML keywords clouds from Koha Zebra indexes.
misc/cronjobs/cloud-sample.conf has a sample of how this script
operates.

Frequency: This is the type of script you can run once a month or so,
the content generated isn't going to change very much over time.

.. _cron-system-administration-label:

System administration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-services-throttle-label:

Services throttle
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/services\_throttle.pl

Does: resets the xISBN services throttle

Frequency suggestion: nightly

.. _cron-clean-up-database-label:

Clean up database
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/cleanup\_database.pl

Does: truncates Koha database tables, cleaning out old entries and files. See the
`Koha database structure <https://schema.koha-community.org/>`_ for details of each
of the tables mentioned in the script parameters.

Frequency suggestion: nightly

   **PARAMETERS**

      -  :code:`-h` or :code:`--help`

         -  Prints a brief help message and exits, ignoring all other options.

      -  :code:`-v` or :code:`--verbose`

         -  Verbose mode.

      -  :code:`--confirm`

         -  Confirm flag: add this option after your other parameters. The script will only
            print a usage statement otherwise.

      -  :code:`--cards`

         -  Followed by a number of days.

         -  To purge from the creator_batches table any patron card creator batches added before
            the number of days specified.

      -  :code:`--del-exp-selfreg`

         -  To delete expired self-registration accounts (accounts that haven't been
            upgraded from the 'temporary' category) from the borrowers table.

         -  The number of days for expiry is set in the
            :ref:`PatronSelfRegistrationExpireTemporaryAccountsDelay <PatronSelfRegistrationExpireTemporaryAccountsDelay-label>` system
            preference.

         -  The temporary patron category is set in the
            :ref:`PatronSelfRegistrationDefaultCategory <PatronSelfRegistrationDefaultCategory-label>` system preference.

      -  :code:`--del-unv-selfreg`

         -  Followed by a number of days.

         -  To delete all unverified self-registrations in borrower_modifications
            older than the number of days specified.

      -  :code:`--deleted-catalog`

         -  Followed by a number of days.

         -  To purge from tables deletedbiblio, deletedbiblio_metadata, deletedbiblioitems and
            deleteditems any bibliographic records deleted before the number of days specified.

      -  :code:`--deleted-patrons`

         -  Followed by a number of days.

         -  To purge from the deletedborrowers table any patrons deleted before the number of
            days specified.

      -  :code:`--edifact-messages`

         -  Followed by a number of days.

         -  To purge from the edifact_messages table any EDIFACT messages older than the number of
            days specified. Messages with the status 'new' are exempt and will not be deleted.

         -  Defaults to 365 days if no number specified.

      -  :code:`--fees`

         -  Followed by a number of days.

         -  To purge entries in the accountlines table older than the number of days specified,
            where the amountoutstanding is 0 or NULL.

         -  For this parameter, the number of days specified must be greater than or equal to 1.

      -  :code:`import`

         -  Followed by a number of days.

         -  To purge from the import_batches, import_biblios, import_items, import_record_matches
            and import_records tables any entries older than the number of days specified.

         -  In import_batches, the batches that are the result of Z39.50 searches
            are removed with the :code:`--z3950` parameter (see further down).

         -  Defaults to 60 days if no number specified.

      -  :code:`--jobs-days`

         -  Followed by a number of days.

         -  To purge all completed background jobs older than the number of days specified.

         -  Defaults to 1 day if no number specified.

      -  :code:`--jobs-type`

         -  Followed by a job type.

         -  To specify what type(s) of background jobs will be purged according to
            :code:`--jobs-days`.

         -  Using :code:`--jobs-type all` will purge all types.

         -  This parameter is repeatable.

         -  Defaults to the update_elastic_index type if omitted.

      -  :code:`--labels`

         -  Followed by a number of days.

         -  To purge from the creator_batches table any item label batches added before
            the number of days specified.

      -  :code:`--list-invites`

         -  Followed by a number of days.

         -  To purge (unaccepted) list share invites from the virtualshelfshares table
            older than the number of days specified.

         -  Defaults to 14 days if no number specified.

      -  :code:`--logs`

         -  Followed by a number of days.

         -  To purge entries from the action\_logs table older than the number
            of days specified.

         -  Defaults to 180 days if no number specified.

      -  :code:`--log-module`

         -  To specify which action\_log modules to purge.

         -  This option is repeatable.

         -  See :ref:`action logs modules and actions <faq-action-logs-modules>`
            for the module names.
      
      -  :code:`--log-action`

         -  To specify which actions to purge from the logs.

         -  This option is repeatable.

         -  See :ref:`action logs modules and actions <faq-action-logs-modules>`
            for the action names.
         
         -  This parameter can be used in conjunction with :code:`--log-module`.
            E.g. :code:`--logs 30 --log-module=MEMBERS --log-action=CREATE` will
            remove from the action\_logs table the CREATE action entries related
            to the MEMBERS module and older than 30 days.

      -  :code:`--preserve-log`

         -  To specify which action\_log modules to exclude.

         -  This option is repeatable.

         -  See :ref:`action logs modules and actions <faq-action-logs-modules>`
            for the module names.

      -  :code:`-m` or :code:`--mail`

         -  Followed by a number of days.

         -  To purge entries from the message_queue table that are older than the number of days
            specified.

         -  Defaults to 30 days if no number specified.

      -  :code:`--merged`

         -  To purge completed entries from the need_merge_authorities table.

      -  :code:`--messages`

         -  Followed by a number of days.

         -  To purge from the messages table any entries older than the number of days
            specified.

         -  Defaults to 365 days if no number specified.

      -  :code:`--oauth-tokens`

         -  To delete expired OAuth2 tokens.

      -  :code:`--old-issues`

         -  Followed by a number of days.

         -  To purge from the old_issues table any checkouts of items returned before the number
            of days specified.

      -  :code:`--old-reserves`

         -  Followed by a number of days.

         -  To purge from the old_reserves table any holds older than the specified number of days.

      -  :code:`--pseudo-transactions`

         -  To purge entries from the pseudonymized_transactions and pseudonymized_borrower_attributes
            tables.

         - This parameter can be used in several ways:

            -  with a number of days. E.g., using :code:`--pseudo-transactions 750` will remove
               entries older than 750 days.

            - with the :code:`--pseudo-transactions-from` and / or the :code:`--pseudo-transactions-to`
               parameter followed by a date in the YYYY-MM-DD format. E.g. using
               :code:`--pseudo-transactions-from 2023-01-01 --pseudo-transactions-to 2023-12-31`
               will remove entries dated from 1 January 2023 to 31 December 2023.

      -  :code:`--reports`

         -  Followed by a number of days.

         -  To purge from the saved_reports table any data saved before the number of days specified.
            It concerns the data created by running :ref:`runreport.pl <cron-runreport-label>` with the
            :code:`--store-results` option.

      -  :code:`--restrictions`

         -  Followed by a number of days.

         -  To purge from the borrower_debarments table any
            :ref:`patrons restrictions <patron-restrictions-label>` expired for longer than the
            specified number of days.

         -  Defaults to 30 days if no days specified.

      -  :code:`--all-restrictions`

         -  To purge all expired patrons restrictions from the borrower_debarments table.

      -  :code:`--return-claims`

         -  To purge all :ref:`resolved return claims <resolve-return-claim-label>`
            older than the number of days specified in the system preference
            :ref:`CleanUpDatabaseReturnClaims <cleanupdatabasereturnclaims-label>`.

      -  :code:`--searchhistory`

         -  Followed by a number of days.

         -  To purge entries from the search_history table older than the number of days specified.

         -  Defaults to 30 days if no number specified.

      -  :code:`--sessions`

         -  To purge the sessions table.

         -  If you use this while users are logged into Koha, they will have to
            login again.

      -  :code:`--sessdays`

         -  Followed by a number of days.

         -  To purge only sessions older than the specified number of days.

      -  :code:`--statistics`

         -  Followed by a number of days.

         -  To purge entries from the statistics tables that are older than the
            specified number of days.

         .. Note::

            The statistics table is often used in reports. Make sure you are
            aware of the consequences before using this parameter.
      
      -  :code:`--statistics-type`

         -  To specify which types of statistics to purge, e.g. localuse, issue,
            return, renew, writeoff, payment. This corresponds to values stored
            in the statistics.type column of the `Koha database <https://schema.koha-community.org/>` .

         -  This option is repeatable.

         -  This parameter should be used in conjunction with :code:`--statistics`.
            E.g. :code:`--statistics 365 --statistics-type writeoff --statistics-type payment`
            will remove from the statistics table any entries with type
            writeoff or payment older than a year.
         
         -  If :code:`--statistics` is used without :code:`--statistics-type`,
            all statistics types will be purged.
         
         .. Admonition:: Version

            The :code:`--statistics-type` parameter was first introduced in
            version 25.05 of Koha.

      -  :code:`--statistics-type-pseudo`

         -  To purge from the statistics table all entries with statistics types
            that are being stored as pseudonymized transactions.

         -  When :ref:`pseudonymization <pseudonymization-prefs>` is in use,
            transactions are stored in both the statistics table and the
            pseudonymized_transactions table. This parameter allows you to purge
            the statistics table of entries that you can query using the
            pseudonymized_transactions table instead.

         -  This parameter should be used in conjunction with :code:`--statistics`.
            E.g. :code:`--statistics 365 --statistics-type-pseudo`
            will remove from the statistics tables any entries older than a year
            with a type that is being stored in pseudonymized_transactions.
         
         -  This parameter can be used alongside :code:`--statistics-type`. E.g.
            :code:`--statistics 365 --statistics-type-pseudo --statistics-type payment`
            will remove from the statistics tables any entries older than a year
            that either have a type being stored in pseudonymized_transactions
            or the type payment.

         -  See also the :code:`--pseudo-transactions` parameter.

         .. Admonition:: Version

            The :code:`--statistics-type-pseudo` parameter was first introduced
            in version 25.05 of Koha.
            
            At this time, the pseudonymized_transactions table only stores
            statistics of types issue, localuse, return and renew so only
            those would be purged from the statistics table.

      -  :code:`--temp-uploads`

         -  To delete temporary uploads from the uploaded_files table older than the
            number of days specified in the :ref:`UploadPurgeTemporaryFilesDays <UploadPurgeTemporaryFilesDays-label>`
            system preference.

      -  :code:`--temp-uploads-days`

         -  Followed by a number of days.

         -  To override the :ref:`UploadPurgeTemporaryFilesDays <UploadPurgeTemporaryFilesDays-label>`
            system preference value.

      -  :code:`--transfers`

         -  Followed by a number of days.

         -  To purge from the branchtransfers table any transfers completed before the number
            of days specified .

      -  :code:`--unique-holidays`

         -  Followed by a number of days.

         -  To delete from the special_holidays table any unique holidays older than the number of
            days specified.

      -  :code:`--uploads-missing`

         -  Followed by a flag.

         -  To delete upload records for missing files when the specified flag is true;
            and count them otherwise.

      -  :code:`--zebraqueue`

         -  Followed by a number of days.

         -  To purge completed zebraqueue entries older than the number of days specified.

         -  Defaults to 30 days if no number specified.

      -  :code:`--z3950`

         -  To purge records from import tables that are the result of Z39.50 searches.

         -  If you are looking to purge all other import information, see the :code:`--import`
            parameter above.

   **USAGE EXAMPLE**

   .. code-block::

      cleanup_database.pl --sessdays 7 --zebraqueue --list-invites --temp-uploads --mail 375
      --import 375 --logs 200 --searchhistory 60 --del-exp-selfreg --statistics 731
      --pseudo-transactions 1827 --deleted-patrons 1 --restrictions 90 --unique-holidays 180 --confirm

   This script will:

      -  delete OPAC sessions for users who last accessed the site over 7 days ago;

      -  keep the record of zebra reindexes to 30 days;

      -  expire invitations to view a list shared over 14 days ago;

      -  clear the temporary uploads according to the :ref:`UploadPurgeTemporaryFilesDays <UploadPurgeTemporaryFilesDays-label>`
         system preference;

      -  remove the record of notices sent to patrons when those notices were sent over 375 days ago;

      -  delete files uploaded for batch import after 375 days (though the bibliographic and item records
         imported as part of the process will remain);

      -  clear the logs from any actions performed over 200 days ago;

      -  remove both patron and staff search history older than 60 days;

      -  delete patron self-registration requests according to the :ref:`PatronSelfRegistrationExpireTemporaryAccountsDelay <PatronSelfRegistrationExpireTemporaryAccountsDelay-label>`
         system preference.

      -  delete transactions stored in the statistics table when they are over 731 days old;

      -  clear the pseudonymized transactions data that's older than 5 years;

      -  fully delete patrons the day following their manual deletion in the Koha staff interface;

      -  clear the record of patrons' expired restrictions when that restriction has been lifted for over 90 days;

      -  remove closed days older than 180 days from the calendar.

.. _cron-share-usage-stats-label:

Share usage stats
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/share\_usage\_with\_koha\_community.pl

Does: sends your info to the `Hea Koha community website <https://hea.koha-community.org/>`__
if you're sharing information via the :ref:`UsageStats <usagestats-label>`
feature

Frequency: monthly

.. _cron-search-data-inconsistencies-label:

Search for data inconsistencies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/maintenance/search\_for\_data\_inconsistencies.pl

Does: reveals problems in data, such as

-  items without home or holding :ref:`library <libraries-label>`

-  items without :ref:`item type <item-types-label>` or with invalid
   :ref:`item type <item-types-label>`

-  bibliographic records without :ref:`item type <item-types-label>` or with
   invalid :ref:`item type <item-types-label>`

-  bibliographic records with invalid MARCXML

-  bibliographic records without biblionumber or biblioitemnumber in MARCXML

-  bibliographic records without a title

-  invalid values in fields where the
   :ref:`framework <marc-bibliographic-frameworks-label>` limits to an
   :ref:`authorized value category <authorized-values-label>`

-  authority records without :ref:`authority type <authority-types-label>` or
   with invalid :ref:`authority type <authority-types-label>`

-  patrons who are too old or too young for their
   :ref:`category <patron-categories-label>`

-  loops in guarantor/guarantee relationships (for example, patron A is
   guarantor of patron B who is guarantor of patron A)

   .. Admonition:: Version

      This check was added to Koha in version 24.05.

-  date fields (timestamp, datetime, and date types) that contain the value
   '0000-00-00'

   .. Note::

      The :ref:`misc/maintenance/fix\_invalid\_dates.pl <cron-fix-invalid-dates-label>`
      script can be used to change those invalid dates to 'NULL'.

   .. Admonition:: Version

      This check was added to Koha in version 24.11.

Some of these issues can cause problems in circulation or catalog search, so
it's important that they be corrected.

There is no suggested frequency. This is a tool to be used when needed.

.. _cron-fix-invalid-dates-label:

Fix invalid dates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. Admonition:: Version

   This script was added in version 24.11 of Koha.

Script path: misc/maintenance/fix\_invalid\_dates.pl

Does: changes '0000-00-00' dates to 'NULL'

Problems can arise when date fields contain '0000-00-00'. This script can be
used to change those dates to 'NULL'.

.. Note::

   You can use the :ref:`search\_for\_data\_inconsistencies.pl <cron-search-data-inconsistencies-label>`
   script to find the problematic dates.

**PARAMETERS**

-  :code:`-v | --verbose`

   -  Prints the columns that contain invalid dates

-  :code:`-c | --confirm`

   -  This parameter is necessary for the script to change anything

**USAGE EXAMPLES**

::

   ./misc/maintenance/fix_invalid_dates.pl --verbose

This will show which which columns contain invalid dates and the number of
occurrences.

It will also warn that the :code:`--confirm` flag is required to do anything.

::

   ./misc/maintenance/fix_invalid_dates.pl --confirm

This will replace the '0000-00-00' dates with 'NULL' and will report how many
occurrences in each column it fixed.

.. _cron-acquisitions-label:

Acquisitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-clean-up-old-suggestions-label:

Clean up old suggestions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/purge\_suggestions.pl

Does: removes old suggestions from the suggestion management area.

**PARAMETERS**

-  help|?

   Show help message

-  days

   Define the age of suggestions to be deleted, based on 'managed on' date

   .. Note::

      The system preference :ref:`PurgeSuggestionsOlderThan <PurgeSuggestionsOlderThan-label>` can also be used to
      define the number of days used in the script. If using the system preference,
      don't use the 'days' parameter.

   .. Note::

      The number of days is based on the 'managed on' date of the suggestion.

-  confirm

   This parameter is mandatory for the script to run.

.. _cron-email-suggestions-to-process-label:

Email suggestions to process
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/notice\_unprocessed\_suggestions.pl

Does: generates a notice to the fund owner that there are suggestions in
need of processing

.. _cron-edi-message-processing-label:

EDI message processing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/edi\_cron.pl

Does: sends and received EDI messages

Frequency: Every 15 minutes

.. _cron-remove-temporary-edi-files-label:

Remove temporary EDI files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/remove\_temporary\_edifiles.pl

Does: removes temporary EDI files that are older than 5 days

.. _cron-ermscripts-label:

E-resource management (ERM)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-ermrunharvester-label:

Harvesting cron job
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: /misc/cronjobs/erm\_run\_harvester.pl

Does: this script will run the SUSHI harvesting for any Active usage data providers set up
in the :ref:`E-resource management module <erm-label>`.

Frequency: it is recommended you set it up to run at a regular interval (e.g., every month since providers usually produce statistics data monthly).

   **PARAMETERS**

      -  :code:`--help or -h`

         -  Prints a help message

      -  :code:`--begin-date`

         -  Set the start date for the harvest in yyyy-mm-dd format (e.g.: '2023-08-21')

      -  :code:`--end-date`

         -  Set the end date for the harvest in yyyy-mm-dd format (e.g.: '2023-08-21')

      -  :code:`--dry-run`

         -  Produces a run report, without actually doing anything permanent

      -  :code:`--debug`

         -  Prints additional debugging information during the run

   **USAGE EXAMPLE**

   ::

    erm_run_harvester.pl --begin-date 2023-06-21 --debug

   Will run the SUSHI harvest for Active usage data providers for the period starting 21 June 2023 to the
   present date (or to the date for which data is available). Additional debugging information about the way
   the harvest has run will be displayed.

.. _cron-reports-label:

Reports
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _cron-runreport-label:

Run report
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: :code:`misc/cronjobs/runreport.pl`

Does: runs pre-existing :ref:`saved reports <running-custom-reports-label>`,
optionally sends the results by email.

     **PARAMETERS**

     -  :code:`-h | --help`

        -  Displays help message

     -  :code:`-m | --man`

        -  Displays full documentation

        -  Same as :code:`--help --verbose`

     -  :code:`-v | --verbose`

        -  Verbose output

        -  Without this parameter, only fatal errors are reported

     -  :code:`--format=s`

        -  Selects output format

        -  Possible values:

           -  text

           -  html

           -  csv

           -  tsv

        -  At the moment, 'text' and 'tsv' both produce tab-separated output

        -  Defaults to 'text'

     -  :code:`-e | --email`

        -  Send the output by email (implied by :code:`--to` or :code:`--from`)

     -  :code:`--send_empty`

        -  Send the email even if the report returns no results

        .. Admonition:: Version

           The :code:`--send_empty` parameter was added in Koha version 23.11.

     -  :code:`-a | --attachment`

        -  Attach the report as a file

        -  Cannot be used with html format

     -  :code:`--username`

        -  Username to pass to the SMTP server for authentication

     -  :code:`--password`

        -  Password to pass to the SMTP server for authentication

     -  :code:`--method`

        -  The type of authentication, i.e. LOGIN, DIGEST-MD5, etc.

     -  :code:`--to=s`

        -  E-mail address to which to send report results

        -  If :code:`--email` is specified, but :code:`--to` is not, the address
           in :ref:`KohaAdminEmailAddress <kohaadminemailaddress-label>` is used

     -  :code:`--from=s`

        -  E-mail address from which to send report

        -  If :code:`--email` is specified, but :code:`--from` is not, the address
           in :ref:`KohaAdminEmailAddress <kohaadminemailaddress-label>` is used

     -  :code:`--subject=s`

        -  Subject for the e-mail

     -  :code:`--param=s`

        -  Pass value for the
           :ref:`runtime parameter <report-writing-tips-runtime-parameters-label>`

        -  Repeatable

        -  Provide one :code:`--param` per runtime parameter requested for the
           report. Report parameters are not combined as they are on the staff
           side, so you may need to repeat parameters.

     -  :code:`--separator=s`

        -  Separator character

        -  Only for csv format

        -  Defaults to comma

     -  :code:`--quote=s`

        -  Quote character

        -  Only for csv format

        -  Defaults to double quote

        -  Empty string is allowed

        .. Admonition:: Version

           The :code:`--quote` parameter was added in Koha version 23.11.

     -  :code:`--store-results`

        -  Store the result of the report into the saved\_reports database table.

        -  To access the results, go to
           :ref:`Reports > Guided reports > Saved report <running-custom-reports-label>`.

     -  :code:`--csv-header`

        -  Add column names as first line of csv output

     **ARGUMENTS**

     -  reportID

        -  Report ID Number from saved_sql.id

        -  Multiple ID's may be specified

        -  Mandatory

     **USAGE EXAMPLES**

     ::

      runreport.pl 1

     Will output results from report 1 in the terminal (STDOUT).

     ::

      runreport.pl 1 5

     Will output results from reports 1 and 5 in the terminal (STDOUT).

     ::

      runreport.pl --format html --to admin@myDNSname.org 1

     Will send results from report 1 to admin@myDNSname.org in HTML format.

     ::

      runreport.pl --format html --to admin@myDNSname.org --param CPL --param FICTION 1

     Will send results from report 1 to admin@myDNSname.org in HTML format.
     'CPL' will be passed to the first runtime parameter, and 'FICTION' will be
     passed to the second runtime parameter.

     ::

      runreport.pl --store-results 1

     Will save the report results in the saved\_reports database table, and they
     will be available from the staff interface in
     :ref:`Reports > Guided reports > Saved report <running-custom-reports-label>`.

Social data
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Get report social data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/social_data/get\_report\_social\_data.pl

Does: downloads data from Babelthèque to add to OPAC records

Frequency suggestion: nightly

Update social data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: misc/cronjobs/social_data/update\_social\_data.pl

Does: updates OPAC records with Babelthèque social data

.. _cron-daemons-subchapter-label:

Daemons
-------------------------

Daemons are continuously running tasks that help support Koha
operation.  Your database and web-server are run as daemons.

Automatically started daemons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Newer versions of Koha start two different daemons for most koha instances:

  - zebra - this is the index server

  - koha-indexer - this daemon updates the index server with
    new and modified data (biblios and authorities)

These daemons are started by the script /etc/init.d/koha-common.

.. _cron-koha-indexer-label:

Zebra indexer daemon
^^^^^^^^^^^^^^^^^^^^

Script path: /usr/sbin/koha-indexer (invoked from /etc/init.d/koha-common)

The koha-indexer script invokes rebuild_zebra.pl in daemon mode.
In this mode, the script will run continuously and check the database
for new or modified data every 30 seconds.  New or modified records
are then sent to Zebra for indexing, which only takes a second or so.
The advantage of this approach is a search system which is much more
responsive to changes, compared to the
:ref:`cron job approach <cron-rebuild-index-label>`.

Other daemons
~~~~~~~~~~~~~

These are not started automatically by Koha. You could run them manually, or
create your own systemd unit to keep them running.

.. _cron-connexion-import-daemon-label:

OCLC Connexion import daemon
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Script path: ``misc/bin/connexion_import_daemon.pl``

Does: Listens for requests from OCLC Connexion clients and is compliant with the
OCLC Gateway specification.

See
:ref:`Setting up the OCLC Connexion Daemon <setting-up-oclc-service-on-koha-label>`
for more details.

Deprecated scripts
--------------------

These should not be run without modification:

Script path: misc/cronjobs/update\_items.pl

Script path:misc/cronjobs/smsoverdues.pl

Script path:misc/cronjobs/notifyMailsOp.pl

Script path:misc/cronjobs/reservefix.pl

Script path:misc/cronjobs/zebraqueue\_start.pl
