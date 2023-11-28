.. include:: images.rst

.. _preservation-system-preferences-label:

Preservation
===============================================================================

The preservation managment tab in Koha will give you settings to enable and configure the module for the first time. 

-  Get there: More > Administration > Global System Preferences > Preservation

.. _preservation-interface-label: 

Interface
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. _preservation-preservationmodule-label:

PreservationModule
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Default: Disable 

Values: 
- Disable
- Enable

Description: 
- This preference controls whether the staff can use the preservation module. 
- This is the main switch for the preservation module functionality.


.. _preservation-notforloandefaulttrainin-label:

PreservationNotForLoanDefaultTrainIn
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Asks: for a NOT_LOAN authorized value. If left empty, the items.notforloan won't be updated when moving to a preservation train.

Description: 
This preference allows libraries to choose the default notforloan the item will be updated to when an item comes from the preservation waitinglist to a preservation train.


.. _preservation-notforloanwaitinglistin-label:

PreservationNotForLoanWaitingListIn
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~  

Asks: for a NOT_LOAN authorized value. If left empty, the items.notforloan won't be updated when added to the preservation module.

Description: 
This preference allows libraries to choose the default notforloan the item will be updated to when an item is added to the preservation module.
