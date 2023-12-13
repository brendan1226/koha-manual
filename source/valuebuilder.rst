.. include:: images.rst

.. _valuebuilder-label:

Cataloguing plugins (value builders)
===============================================================================

With value builders you can enhance your cataloguing with additional features 
like validation, link creation, auto-generation of numbers etc.

A value builder is a perl script that, within a MARC framework, is linked to a 
certain subfield in bibliographic records, authority records or items. 

.. Note::

   Cataloguing plugins are not to be confused with 
   :ref:`Koha plugins <plugin-system-label>`

.. _setup-valuebuilder-label:

Set up
-------------------------------------------------------------------------------

*Get there:* Administration > MARC bibliographic framework

To use a value builder in your MARC framework, navigate to Administration > 
MARC bibliographic framework and then to the MARC structure of the desired 
framework.

Search for or browse to a field, and choose 'Edit subfields' from its 'Actions' 
menu. Go to the subfield's tab, and choose the relevant entry from the drop down
list at "plugin".

Example
-------------------------------------------------------------------------------

Adding the call number browser to the items editor:

#. In your MARC framework, go to field 952 and edit subfield o.
#. Choose cn_browser.pl from the 'Plugin' list.
#. Save your changes.

|image1518|

.. _default-marc21-value-builders-label:

Default value builders for MARC21
-------------------------------------------------------------------------------

These value builders are already integrated to the default MARC bibliographic
framework in MARC21.

To access a value builder from the
:ref:`basic editor <basic-editor-cataloging-label>`, click the icon on the right
of the field.

.. _marc21-biblio-leader-value-builder-label:

Leader (bibliographic record)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The leader value builder is linked to the 000 MARC field in all the default
MARC21 bibliographic frameworks.

|leaderbuilder|

The values in this builder are based on the
`leader values in MARC21 (bibliographic) <https://loc.gov/marc/bibliographic/bdleader.html>`_.

-  00-04 - Record size: this will be filled automatically by Koha.

-  05 - Record status: in new records, this will be set to 'n - New' by default.

-  06 - Type of record: in new records, this will be set to 'a - Language
   material' by default.

-  07 - Bibliographic level: in new records, this will be set to 'm - Monograph/
   item' by default. Some features in Koha, such as
   :ref:`item bundles <bundles-circulation-label>`,
   :ref:`analytics <adding-analytic-records-label>` and
   :ref:`CheckPrevCheckout <checkprevcheckout-label>` might depend on having a
   different value here.

-  08 - Type of control: in new records, this will be set to '# - No specific
   type' by default.

-  09 - Character coding scheme: records in Koha are always in Unicode.

-  10-16 - Indicator/subfields/size: this will be filled automatically by Koha.

-  17 - Encoding level: in new records, this will be set to '7 - Minimal level'
   by default.

-  18 - Descriptive cataloging form: in new records, this will be set to 'a - 
   AACR 2' by default.

-  19 - Multipart resource record level: in new records, this will be set to
   '# - Not specified or not applicable' by default.

-  20-24 - Entry map & lengths: this will be filled automatically by Koha.

.. _marc21-authority-leader-value-builder-label:

Leader (authority record)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The leader value builder is linked to the 000 MARC field in all the default
MARC21 authority frameworks.

|leaderbuilderauthority|

The values in this builder are based on the
`leader values in MARC21 (authority) <https://www.loc.gov/marc/authority/adleader.html>`_.

-  00-04 - Record size: this will be filled automatically by Koha.

-  05 - Record status: in new records, this will be set to 'n - New' by default.

-  06 - Type of record: this will be set to 'z - Authority data'.

-  07-08 - Undefined character positions

-  09 - Character coding scheme: in new records, this will be set to 'a - UCS/
   Unicode' by default.

-  10-16 - Indicator/subfields/size: this will be filled automatically by Koha.

-  17 - Encoding level: in new records, this will be set to 'n - Complete
   authority record' by default.

-  18-19 - Undefined character positions

-  20-24 - Entry map & lengths: this will be filled automatically by Koha.

.. _marc21-biblio-006-value-builder-label:

006 (bibliographic record)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The 006 value builder is linked to the 006 MARC field in all the default MARC21
bibliographic frameworks.

|006builder|

The values in this builder are based on the
`006 field values in MARC21 <https://www.loc.gov/marc/bibliographic/bd006.html>`_.

-  Type of material: this value will change the fields and options below, since
   elements in 006 are defined by type of material. In new records, this will
   be set to 'BKS - Books' by default.

-  00 - Form of material: the default value and options here will depend on the
   type of material above.

The rest of the values are the same as 008/18-34, see the description below.

.. _marc21-biblio-007-value-builder-label:

007 (bibliographic record)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The 007 value builder is linked to the 007 MARC field in all the default MARC21
bibliographic frameworks.

|007builder|

The values in this builder are based on the
`007 field values in MARC21 <https://www.loc.gov/marc/bibliographic/bd007.html>`_.

-  Material type: this value will change the fields and options below, since
   elements in 007 are defined by type of material. In new records, this will
   be set to 'Text' by default.

.. _marc21-biblio-008-value-builder-label:

008 (bibliographic record)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The 008 value builder is linked to the 008 MARC field in all the default MARC21
bibliographic frameworks.

|008plugin|

The values in this builder are based on the
`008 field values in MARC21 (bibliographic) <https://www.loc.gov/marc/bibliographic/bd008.html>`_.

-  Type of material: this value will change the fields and options below, since
   elements in 008 are defined by type of material. The default value depends
   on the value in leader/06 (as well as the value in leader/07 in some cases).

   +--------------------------------------------------------------+--------------------------------+---------------------------+
   | leader/06 value                                              | leader/07 value                | 008 Type of material      |
   +==============================================================+================================+===========================+
   | a - Language material                                        | a - Monographic component part | BKS - Books               |
   |                                                              +--------------------------------+---------------------------+
   |                                                              | b - Serial component part      | CR - Continuing resources |
   |                                                              +--------------------------------+---------------------------+
   |                                                              | c - Collection                 | BKS - Books               |
   |                                                              +--------------------------------+---------------------------+
   |                                                              | d - Subunit                    | BKS - Books               |
   |                                                              +--------------------------------+---------------------------+
   |                                                              | i - Integrating resource       | CR - Continuing resources |
   |                                                              +--------------------------------+---------------------------+
   |                                                              | m - Monograph/Item             | BKS - Books               |
   |                                                              +--------------------------------+---------------------------+
   |                                                              | s - Serial                     | CR - Continuing resources |
   +--------------------------------------------------------------+--------------------------------+---------------------------+
   | c - Notated music                                                                             | MU - Music                |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | d - Manuscript notated music                                                                  | MU - Music                |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | e - Cartographic material                                                                     | MP - Maps                 |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | f - Manuscript cartographic material                                                          | MP - Maps                 |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | g - Projected medium                                                                          | VM - Visual materials     |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | i - Nonmusical sound recording                                                                | MU - Music                |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | j - Musical sound recording                                                                   | MU - Music                |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | k - Two-dimensional nonprojectable graphic                                                    | VM - Visual materials     |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | m - Computer file                                                                             | CF - Computer files       |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | o - Kit                                                                                       | VM - Visual materials     |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | p - Mixed materials                                                                           | MX - Mixed materials      |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | r - Three-dimensional artifact or naturally occurring object                                  | VM - Visual materials     |
   +-----------------------------------------------------------------------------------------------+---------------------------+
   | t - Manuscript language material                                                              | BKS - Books               |
   +-----------------------------------------------------------------------------------------------+---------------------------+

.. _marc21-authority-008-value-builder-label:

008 (authority record)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The 008 value builder is linked to the 008 MARC field in all the default MARC21
authority frameworks.

|008builderauthority|

The values in this builder are based on the
`008 field values in MARC21 (authority) <https://www.loc.gov/marc/authority/ad008.html>`_.
