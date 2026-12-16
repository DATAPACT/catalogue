# Carbontracker

Developed and maintained by [SAINTS Lab](https://saintslab.github.io) at the University of Copenhagen.


## **General Description**

Carbontracker records the energy use and carbon emissions of machine learning,
and of any other program. It lets researchers and practitioners see what an
experiment costs in energy and CO2eq, without the tracking slowing the
experiment down.

Version 3 is a rewrite. The measuring engine is written in Rust and runs on its
own thread next to the user's code, so marking work never waits on a reading.
The Python API of carbontracker 2 is kept, so existing code runs unchanged.

Carbontracker combines two kinds of data:

* __Power__, measured on the machine: Intel RAPL and NVIDIA NVML on Linux;
  IOReport, macmon and powermetrics on Apple silicon (CPU, GPU, neural engine,
  RAM). Fixed wattages can be given where no counter is available.
* __Carbon intensity__ of the local electricity grid: Electricity Maps (with an
  API key), the open sources Energy-Charts (Europe), Energinet (DK) and NESO
  (GB), and a built-in country average as the last resort.

## **Related Compliance Aspects**

Carbontracker supports transparent reporting of the energy use and emissions
of computational work, for research papers, institutional sustainability
reporting and ESG disclosures. `carbontracker report` writes a ready-made
statement of a project's energy use and emissions.

Every figure is traceable. Each value is labelled by how it was obtained
(`live`, `stated`, `modelled` or `fallback`), each run's record names the
provider of every source, and each emissions figure states what it counts:
direct CO2 or lifecycle CO2eq, as published by the grid data provider. Figures
in different units are never added together. Run records use a versioned
format that is frozen at 3.0.0, so records written today stay readable by
later releases.

## **Main Goal/Functionalities**

Currently the following main functionalities are supported:

* Tracking the energy and emissions of a training loop through the
  carbontracker 2 API (`epoch_start` / `epoch_end`), with a prediction of the
  whole run after the first epochs.
* Tracking any part of a program as a *span*: a pipeline stage, a function
  (`@track`) or a single request to a server. Spans can be nested, and
  concurrent spans share the energy used while they overlap.
* Stopping a run before it exceeds a carbon budget, using the live prediction
  (`tracker.predict()`).
* Tracking any command without code changes: `carbontracker <command>`.
* Profiling short, consecutive stages (profiler mode), with the idle draw
  measured and subtracted.
* Reporting: `carbontracker report` sums recorded runs, groups them by span,
  exports CSV, and writes a ready-made sentence for papers.
* Reading runs back in Python with `report()`: spans, epochs, energy per
  device and every raw reading, ready for analysis (e.g. `to_pandas()`).

## **Architecture**

Carbontracker 3 is a Rust workspace with a Python package on top:

* __Engine__: integrates power over time into energy, pairs it with the grid's
  carbon intensity, and charges it to spans. It runs on its own thread, and
  each source is read on a separate worker thread, so starting and ending a
  span never waits on a reading.
* __Providers__: probe the machine for power sources (RAPL, NVML, IOReport,
  macmon, powermetrics, or fixed wattages) and the grid for intensity sources
  (Electricity Maps, Energy-Charts, Energinet, NESO, country average), and pick
  the best available for each.
* __Run__: a run's lifecycle, its console output, predictions, and the record
  it writes: one JSON-lines file per run (`run-<id>.ct`), written line by line
  so a crashed run still leaves a usable log. Reports are computed from these
  records.
* __Frontends__: the Python package (`carbontracker`, built with PyO3) and the
  `carbontracker` command-line tool share the same engine and record format.

Everything runs on the user's machine. Network access is only used to look up
the grid's carbon intensity and, when no location is given, the machine's
location from its IP address.

## **Screenshots**

n/a

## **Commercial Information**

The software is developed and maintained by the University of Copenhagen and is distributed as an Open Source project under the MIT License.

## **Expected KPIs**

| Optimization Objective | Process | Values |
| :--- | :--- | :--- |
| Release of carbontracker 3.0.0 | Public, tagged release with installable packages and documentation | Version 3.0.0 released |
| Profiling of energy consumption and carbon footprint of AI pipelines | Energy reported by carbontracker compared with an external hardware power measurement, over a range of workloads | Measurement of energy consumption correlated with hardware measurements (correlation > 0.9) |

Progress towards KPIs:
* 2026-12-08: 1) In progress 2) In progress

## **Related Project Links**

* Source code of the 3.0.0 preview: [https://github.com/dadyownes15/carbontracker_3](https://github.com/dadyownes15/carbontracker_3) (release [v3.0.0.dev4](https://github.com/dadyownes15/carbontracker_3/releases/tag/v3.0.0.dev4))
* CarbonTracker GitHub repository (versions up to 2.4.7): [https://github.com/saintslab/carbontracker](https://github.com/saintslab/carbontracker)

## **How To Install**

Requirements:

* Python 3.9 or later
* Linux with Intel CPUs (RAPL) and/or NVIDIA GPUs, or macOS on Apple silicon
* Optional: an [Electricity Maps](https://www.electricitymaps.com) API key for
  live grid data. Without one, open sources or the country average are used.

Install the pre-built wheel (Linux x86_64 and Arm, macOS on Apple silicon):

```sh
pip install --no-index --find-links https://github.com/dadyownes15/carbontracker_3/releases/expanded_assets/v3.0.0.dev4 carbontracker
```

On Linux, the CPU's energy counters are readable by root only on most systems.
To measure the CPU as a normal user, run this once after each boot:

```sh
sudo chmod o+r /sys/class/powercap/intel-rapl:*/energy_uj
```

Optionally save an Electricity Maps key and check which sources the machine
offers:

```sh
carbontracker init
carbontracker check
```

The most up-to-date installation instructions can be found
[here](https://github.com/dadyownes15/carbontracker_3/blob/v3.0.0.dev4/README.md).

## **How To Use**

Track a training loop with the carbontracker 2 API:

```python
from carbontracker import CarbonTracker

tracker = CarbonTracker(epochs=max_epochs, log_dir="logs")
for epoch in range(max_epochs):
    tracker.epoch_start()
    # Your model training.
    tracker.epoch_end()
tracker.stop()
```

Or track any command without changing it, and sum the recorded runs:

```sh
carbontracker python train.py
carbontracker report logs
```

The full user guide, including spans, servers, profiler mode and all options,
is in the [README](https://github.com/dadyownes15/carbontracker_3/blob/v3.0.0.dev4/README.md).

## **Other Information**

* [User documentation](User%20documentation.md)
* [2nd Year Technical Release](2nd%20Year%20Technical%20Release.md)
* [2nd Year Release Summary](2nd%20Year%20Release%20Summary.md)

## **OpenAPI Specification**

n/a

## **Additional Links**

[Anthony, L. F. W., Kanding, B., & Selvan, R. (2020). Carbontracker: Tracking and Predicting the Carbon Footprint of Training Deep Learning Models. arXiv preprint arXiv:2007.03051.](https://arxiv.org/abs/2007.03051)
