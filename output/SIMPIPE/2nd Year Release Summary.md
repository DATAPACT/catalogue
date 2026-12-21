## Test data pipelines on different hardware and check their data for personal information

**SIM-PIPE 0.6.0** is now available. It helps developers of data pipelines test a pipeline on sample data before it goes into production, and see how much time, memory, computing power and energy each step uses.

In this release, users can run a pipeline on emulated machines with a chosen operating system, number of processors and amount of memory. This shows how the pipeline will behave on smaller or larger hardware without setting up extra computers. Users can also check the input and output of any pipeline step for personal data. SIM-PIPE sends the file to the DataPACT Moose service, lists the personal data it finds and saves a report that policy tools can compare against a data sharing policy. The update also lets users import a pipeline designed in the DataPACT inLUMEN tool and test it directly.

SIM-PIPE is open source and available to deploy at https://github.com/DataCloud-project/SIM-PIPE. It installs on a laptop running Linux, macOS or Windows, or on a Kubernetes cluster. Questions and problem reports go to the project's GitHub issue tracker.

More information: https://datapact.github.io/catalogue/

**Acknowledgement:** The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
