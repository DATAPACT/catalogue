## Let a language model tell which entity a table means

**Lion-Linker 0.1.0** is available to DataPACT partners as a stable tool. It helps data engineers and data scientists resolve the names in their tables, such as "Paris" or "Apple", to the right entity in a knowledge graph like Wikidata, even when a name is ambiguous.

Lion-Linker looks up the possible entities for each cell and asks a large language model to pick the right one, using the rest of the row as context. Each answer comes with the ranked alternatives, so a person can check the result. Users can choose a model that runs on their own machine, which keeps the data local, or a cloud provider.

Lion-Linker was brought into DataPACT as an existing tool. Version 0.1.0, also available on PyPI, is the one used in the project; its documentation now gives the complete installation steps for the Python library and for the REST service. Its approach is the basis of Moose, a new DataPACT tool for ontology-aware annotation.

The tool is available to deploy from [GitHub](https://github.com/enRichMyData/lion_linker) and as the Python package `lion-linker`. Start with the [DataPACT tool page](https://github.com/DATAPACT/lion_linker/blob/main/docs/README.md). For questions, contact Roberto Avogadro (SINTEF).

More information: https://github.com/DATAPACT/lion_linker

**Acknowledgement: The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
