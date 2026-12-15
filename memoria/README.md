# Memoria LaTeX

Estructura provisional V3.1 basada en la plantilla facilitada por el tutor. La portada queda pendiente de título oficial y datos definitivos. Sin una huella histórica de la plantilla original, su integridad completa no puede certificarse retrospectivamente.

Desde esta carpeta, ejecutar pdfLaTeX sobre `memoria.tex`, BibTeX sobre `memoria` y dos pasadas posteriores de pdfLaTeX. La bibliografía combina la exportación de Zotero (`../references/references.bib`) y la base temporal `../references/mec.bib`, compartida por MEC y ECMTC.

La consolidación queda pendiente. Importar la referencia de Nunes et al. en Zotero, reconciliar la clave BibTeX con las dos citas y regenerar la exportación. Comprobar que contiene una sola entrada para el DOI, retirar la base temporal de la declaración bibliográfica de `memoria.tex` y eliminar el fichero redundante. Tras compilar, verificar que ambas citas remiten a la misma entrada.

En la preparación de J32 no se localizó un compilador LaTeX en PATH ni pdfLaTeX en las ubicaciones habituales comprobadas de MiKTeX y TeX Live. La compilación y el aspecto del PDF quedan pendientes.

La referencia de Lai et al. (2021) se carga temporalmente desde `../references/oort.bib`. Al incorporarla a Zotero, reconciliar la clave 273723, regenerar la exportación, comprobar que existe una sola entrada y retirar la base temporal de la memoria. Verificar la cita al compilar.
