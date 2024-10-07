.. include:: images.rst

.. _point-of-sale-label:

Point of sale
=============

Point of sale is a module designed for selling items to people who are not 
registered at the library or to make sales that do not need to be linked to a 
patron account.

For example, you can sell used books or promotional items. These items can be 
sold to anyone and you don't need to link the sale to a particular patron.

For invoices that need to be linked to a patron's account (like a lost item or 
new card fee), use :ref:`manual invoicing <creating-manual-invoices-label>`.

-  *Get there:* More > Point of sale

.. _setup-point-of-sale-label:

Setup
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To enable the point of sale module, you must turn on the :ref:`EnablePointOfSale <EnablePointOfSale-label>` 
system preference. 

If it's not already done, you must also enable the :ref:`UseCashRegisters <UseCashRegisters-label>` 
system preference.

Make sure you :ref:`configure your cash registers <cashregisters-label>` in the 
administration module.

Finally, you must add items that you will be selling in the :ref:`debit types 
<debit-types-label>` section of the administration module.

.. _making-a-sale-label:

Making a sale
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. Note::

   Only staff with the
   :ref:`takepayment permission <permission-takepayment-label>` (or the
   :ref:`superlibrarian permission <permission-superlibrarian-label>`)
   will have access to this module.

When you first go in the point of sale module, the left side will show all the 
items for sale. These are :ref:`debit types <debit-types-label>` that were
marked as 'Can be sold'.

.. Note::

   You can customize the columns of this table in the
   :ref:`'Table settings'<column-settings-label>` section of the
   Administration module (table id: invoices).

On the right side is the current sale.

|pointofsale|

Click on the 'Add' button next to the items to add to the current sale.

If you need to change the cost or the quantity, click on the amount on the 
right side and it will become an input box where you can enter the correct 
amount.

|changeamount|

Once all the items have been added, quantities and prices adjusted if needed,
fill out the 'Collect payment' form.

-  Amount being paid: this is the total, it cannot be edited since it's not
   attached to a patron file, it cannot be partially paid.

-  Amount tendered: enter the actual amount handed to you by the patron. The
   amount tendered must be equal or greater than 'Amount being paid'.

-  Change to give: if the amount tendered is greater than the amount being paid,
   Koha will calculate how much change should be returned to the patron.

-  Payment type: choose the type of payment.

   .. Note::

      The values are managed in the
      :ref:`PAYMENT\_TYPE authorized value <paymenttype-av-category-label>`.

-  Cash register: choose the cash register in which to enter the transaction.

Click 'Confirm' to finalize the sale.

If change was to be given back to the patron, a pop-up window will appear to
remind you, click 'Yes' to confirm that you gave back the correct amount and
confirm the payment.

|changetogive|

You will have the choice to print or email the receipt for the sale.

|paymentreceived|

.. Note::

   The receipts can be customized in the
   :ref:`Notices and slips tool <notices-and-slips-label>`. The letter code is
   RECEIPT.
