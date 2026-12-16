## Carbontracker 3.0.0 preview

Carbontracker measures the energy a program uses and the carbon emissions of that energy while the program runs. Version 3 is a rewrite, now in preview.

Earlier versions tracked model training. Version 3 tracks any program: a command can be tracked by putting `carbontracker` in front of it, with no code changes. For training runs, it estimates the total emissions after the first epochs, so a run can be stopped before it exceeds a set budget. Each figure is marked as measured or estimated, with its source. It furthermore introduces a set of abstractions that allows to reuse the same engine for a large range of task. 

Carbontracker is developed by SAINTS Lab at the University of Copenhagen: Preview can be found in https://github.com/dadyownes15/carbontracker_3.

**Acknowledgement:** The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771).
