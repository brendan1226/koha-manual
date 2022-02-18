.. include:: images.rst

.. _valuebuilder-label:

Cataloguing plugins (value builders)
====================================

With value builders you can enhance your cataloguing with additional features like ...

A value builder is a perl script that is linked via a MARC framework to a certain subfield in biblios, authorities or items.



value builders = Katalogisierungsplugins
− Perlskripte, die über die MARC-Frameworks mit Unterfeldern in Titel-, Norm- und
Exemplardaten verknüpft werden
− Realisierung von Zusatzfunktionen, wie
− Ausfüllhilfen
− Validierung
− Erstellen von Verknüpfungen
− Nummern- und Wertegenerierung

− Nicht: `Koha-Plugins` --> LINK!!!


.. _setup-valuebuilder-label:

Set up
-------------------------

To use a value builder in your MARC framework you navigate to the subfield structure of the field and choose the relevant entry from the drop down list at "plugin"

cn_browser.pl
− Kann mit 952$o (Signatur)
verknüpft werden
− Browserfenster zeigt, ob
Signatur bereits vergeben
wurde und für welche Titel
