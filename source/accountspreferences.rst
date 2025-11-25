.. include:: images.rst

.. _accounting-system-preferences-label:

Accounting
-------------------------------------------------------------------------------

*Get there:* More > Administration > System preferences >
Acquisitions

.. _accounting-features-prefs-label:

Features
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _autocreditnumber-label:

AutoCreditNumber
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_

Default: Do not automatically generate credit numbers

Values:

-  Do not automatically generate credit numbers

-  Automatically generate credit numbers in the form <year>-0001

-  Automatically generate credit numbers in the form <branchcode>yyyymm0001

-  Automatically generate credit numbers in the form 1, 2, 3

Description:

-  For auditing purposes, it might be necessary to attach a unique number to each
   credit (payments, writeoffs, refunds, etc.). This system preference allows you 
   to choose the format of this unique number.

   **Important**

   Automatic generation also has to be enabled for each 
   :ref:`credit type <credit-types-label>`.

.. _enablepointofsale-label:

EnablePointOfSale
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ the point of sale feature to allow anonymous transactions with the 
accounting system.

Default: Disable

Values:

-  Disable

-  Enable

Description:

-  This system preference controls the :ref:`point of sale module <point-of-sale-label>`.

  **Important**

  If you enable this system preference, make sure to enable :ref:`UseCashRegisters <UseCashRegisters-label>` 
  as well.

.. _requirecashregister-label:

RequireCashRegister
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: When collecting payment, \_\_\_.

Default: require a cash register only when the CASH payment type is selected

Values:

-  require a cash register only when the CASH payment type is selected

-  always require a cash register

Description:

-  This system preference is only used if the
   :ref:`UseCashRegisters <usecashregisters-label>` system preference is
   enabled.

-  This system preference is used to determine if selecting a cash register is
   required when :ref:`paying charges <pay-and-writeoff-fines-label>` in a
   patron's account.

-  When using :ref:`UseCashRegisters <usecashregisters-label>`, selecting a cash
   register will always be required when the CASH payment type is chosen. This
   system preference determines if selecting a cash register is required when
   choosing another payment type.

.. _usecashregisters-label:

UseCashRegisters
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ cash registers with the accounting system to track payments.

Default: Don't use

Values:

-  Don't use

-  Use

Description:

-  This preference enables the :ref:`cash registers <cashregisters-label>`
   feature in the administration module.

.. _cashupreconciliationnoteauthorisedvalue-label:

CashupReconciliationNoteAuthorisedValue
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: Use authorized value category \_\_\_ for reconciliation notes during
cashup.

Default: (empty - allow free text entry)

Description:

-  This system preference allows you to restrict cashup reconciliation notes to
   a predefined list of authorized values for standardization and consistency.

-  When configured with an authorized value category (e.g. CASHUP_NOTE), staff
   performing a :ref:`cashup <cash-management-register-cashup-label>` will see
   a dropdown menu with predefined note options instead of a free text field.

-  If left empty, staff can enter free text notes during cashup reconciliation.

-  Example authorized values for CASHUP_NOTE category might include:

   -  Till count error
   -  Cash removed during shift
   -  Foreign currency accepted
   -  Petty cash withdrawal
   -  Training/practice transaction

.. Note::

   This preference only affects the input method. Both dropdown selections and
   free text entries are stored identically in the database.

.. _cashupreconciliationnoterequired-label:

CashupReconciliationNoteRequired
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ a reconciliation note when completing cashup with discrepancies
between expected and actual amounts.

Default: Don't require

Values:

-  Don't require

-  Require

Description:

-  This system preference controls whether staff must provide an explanation
   when completing a :ref:`cashup <cash-management-register-cashup-label>` where
   the actual cash counted differs from the expected amount.

-  When set to 'Require', staff will not be able to complete a cashup with a
   discrepancy unless they provide a reconciliation note explaining the
   difference.

-  When set to 'Don't require', providing a note is optional even when there is
   a surplus or deficit.

-  The reconciliation note will be stored with the cashup record and displayed
   in the cashup summary, regardless of this setting.

.. Note::

   This requirement only applies when there is a discrepancy between expected
   and actual amounts. Notes are always optional when the amounts match exactly.

.. _accounting-policy-label:

Policy
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _accountautoreconcile-label:

AccountAutoReconcile
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ reconcile patron balances automatically on each transaction adding debits or credits.

Default: Do not

Values:

-  Do

-  Do not

Description:

-  This preference controls whether or not credits are automatically used to
   reduce the owed amounts in a patron's account.

.. _finepaymentautopopup-label:

FinePaymentAutoPopup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ automatically display a print dialog for a payment receipt when
making a payment.

Default: Don't

Values:

-  Do

-  Don't

Description:

-  If activated, when :ref:`making a payment <pay-and-writeoff-fines-label>` in
   a patron's account, a printing popup will be displayed automatically instead
   of having to click on the 'print' button.

.. _requirepaymenttype-label:

RequirePaymentType
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ staff to select a payment type when a payment is made.

Default: Do not require

Values:

-  Do not require

-  Require

Description:

-  This system preference is only used if the
   :ref:`UseCashRegisters <usecashregisters-label>` system preference
   disabled.

-  This system preference is used to make the 'Payment type' field mandatory
   when :ref:`paying charges <pay-and-writeoff-fines-label>` in a
   patron's account.

.. _roundfinesatpayment-label:

RoundFinesAtPayment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Asks: \_\_\_ round fines to the nearest cent when collecting payments.

Default: Don't

Values:

-  Don't

-  Do

Description:

-  Enabling this preference allows paying fines of partial cents which may not 
   be visible in the interface.

