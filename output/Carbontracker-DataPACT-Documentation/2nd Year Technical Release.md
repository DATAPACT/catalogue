### Carbontracker 3.0.0 preview (v3.0.0.dev4)

- Release date: 2026-12-09
- Repository: https://github.com/dadyownes15/carbontracker_3
- Release/tag: https://github.com/dadyownes15/carbontracker_3/releases/tag/v3.0.0.dev4
- Release owner/contact: Mikkel Dahl and Raghavendra Selvan, SAINTS Lab, University of Copenhagen (https://saintslab.github.io)
- Previous version: 2.4.7 (https://github.com/saintslab/carbontracker)
- Status: preview

### Summary

With the 3.0.0 preview release, we introduce a completely rewritten engine in Rust, which measures the energy use and carbon emissions of a program without slowing it down. Alongside it come features that help researchers and practitioners develop machine learning models with their carbon cost in view, and architectural changes that make carbontracker easier to build into downstream tools.

The release also makes every figure traceable. Each run records which source measured or estimated each value, what an emissions figure counts (CO2 or CO2eq), and does so in a record format that is frozen at 3.0.0, so logs written today stay readable by later releases.

### Tool update

Version 3.0.0 (preview) is a full rewrite of carbontracker. The changes against 2.4.7:

**New engine**
- The measuring engine is now written in Rust instead of Python. It runs on its own thread next to the user's code, and each power or grid provider is read on a separate worker thread. Starting and ending a span never waits on a reading, so tracking adds no delay to the experiment.
- Energy is integrated at nanosecond resolution. Predictions print within one fetch timeout of falling due, even when the program is idle.
- Pre-built wheels are published for Linux (x86_64 and Arm) and macOS on Apple silicon. Each release has to pass an install check before it is published.

**Spans: tracking beyond training loops**
- `epoch_start`/`epoch_end` are now one kind of *span*. A span can be any part of a program: an epoch, a pipeline stage, a function (`@track`), or a single request to a server (`@tracker.span("chat")`). Spans can be nested. When spans overlap, as with concurrent requests, they share the energy used during the overlap.
- `tracker.predict()` gives a prediction for the whole run while it is going. A run can use it to stop before it goes over a carbon budget.
- `tracker.span(..., sources=...)` sets which power sources a span is charged for.
- Runs can be given a `project` and a `name`, and `report --project` reads back all runs of a project.
- Profiler mode (`mode="profiler"`) measures short stages that run one after another, waiting for a fresh power reading at each span's start and end and subtracting the idle draw.

**Command-line tool**
- `carbontracker <command>` tracks any command without code changes. Output goes to stderr, and the command's own output and exit code pass through unchanged.
- `carbontracker init` checks an Electricity Maps API key before saving it, and stores it in a config file readable only by the user.
- `carbontracker check` shows each source on the machine and how its value is obtained (`live`, `stated`, `modelled`, `fallback`), in a full-screen view with live readings.
- `carbontracker report` sums the recorded runs and writes a ready-made sentence for papers. `--spans` groups the totals by span, and `--csv` exports a spreadsheet.

**Power and grid sources**
- Power: Intel RAPL and NVIDIA NVML on Linux. On Apple silicon, IOReport and macmon are new alongside powermetrics, covering CPU, GPU, ANE and RAM. Where nothing can be measured, the CPU's draw is estimated from its rated power (TDP). Fixed wattages can be set with `power=`, `cpu_power=` and `gpu_power=`.
- Carbon intensity: adds Energy-Charts (Europe, by country) to the existing Energinet (DK) and NESO (GB) sources. Lookups go in a fixed order: Electricity Maps, then the open sources, then the built-in country average ([#26](https://github.com/dadyownes15/carbontracker_3/pull/26)).
- Location can be found from the IP address or given as `zone=`, `country=`, `coordinates=` or `global_=True`. A fixed intensity can be set with `intensity=`, which needs no network.
- Every value is labelled as measured or estimated. Failed reads and modelled sources produce warnings at every verbosity level, and the final report says which parts of the total are estimates.

**Emissions say what they count** ([#24](https://github.com/dadyownes15/carbontracker_3/issues/24))
- Grid operators publish different quantities. Each intensity source now declares its unit: Energinet and NESO publish direct CO2 (`gCO2/kWh`); Electricity Maps, Energy-Charts and the country table publish lifecycle CO2eq (`gCO2eq/kWh`). An intensity given with `intensity=` states no unit and prints as `g/kWh`.
- Printouts, `check`, the live screen and reports show each figure in its own unit instead of labelling everything gCO2eq.
- `carbontracker report` never adds figures in different units. It keeps one emissions total per unit; energy still adds across all runs. The CSV export gains an `emissions_unit` column, and Python's `Usage` carries `emissions_unit`. When a report mixes units, its combined emissions are left empty, and `select(emissions_unit=...)` sums each unit.
- The world-average fallback is now Our World in Data's World figure, 471 gCO2eq/kWh (2024, lifecycle), from the same source as the country table. It was 475 gCO2/kWh (IEA, 2018 data), a different quantity from the country averages above it.

**Records state their sources** ([#48](https://github.com/dadyownes15/carbontracker_3/issues/48))
- Each source in a run's record names the provider that served it, so every figure can be traced to where it came from.
- Records store data, not display text. Warnings are stored as a kind with the ids of the sources involved, instead of English sentences, so they can be read and filtered by tools.
- A fixed intensity given without a location no longer claims to be the world-average grid; its location is recorded as unknown.

**A frozen record format** ([#49](https://github.com/dadyownes15/carbontracker_3/issues/49), [#51](https://github.com/dadyownes15/carbontracker_3/pull/51))
- Each run is stored as a structured record (`run-<id>.ct`, JSON lines) in format 1, which is frozen at 3.0.0. Any later change to what is written, additions included, becomes a new format, and later releases convert older records when reading them.
- A record is read only with the format its header names. A line that does not match is an error naming the line, never guessed at; the one exception is a cut-off last line from a run killed mid-write, which is dropped. Records from a newer release are refused.
- Every fixed vocabulary in the record (roles, units, fidelity, outcomes, warning kinds) is a closed set, tested value by value, so a new value cannot be written without a format decision.

**Reading runs back in Python** ([#64](https://github.com/dadyownes15/carbontracker_3/pull/64))
- `report()` reads each run back in full: its spans and epochs, its usage per device, and every raw reading. 2.4.7's `parser` offered this for text logs; nothing replaced it until now.
- A report is made of `Run`, `Span` and `Usage` objects, with helpers such as `latest()`, `select(project=, name=, complete=)`, `epoch_durations()`, `epoch_power(part)`, `samples(part)`, `citation()`, `csv()` and `to_pandas()`.

**Fixes and hardening**
- API keys no longer appear in any message, log or record. They are stored only in the config file.
- Each record line is written to disk as soon as it is produced, so a crashed run still leaves a usable log.
- A failed read now answers its request right away, so `stop()` waits at most one timeout instead of 30 s ([#2](https://github.com/dadyownes15/carbontracker_3/pull/2)).
- The wrapped command's exit code is kept even when the tracking session fails to finish.
- A run no longer warns that its emissions rest on an old intensity when the grid publishes in steps longer than the run, as Energinet does ([#63](https://github.com/dadyownes15/carbontracker_3/pull/63)).

**Compatibility, removals and deprecations**
- The core 2.4.7 Python API still works unchanged: `CarbonTracker(...)`, `epoch_start`/`epoch_end`, `stop`, `parser.print_aggregate` and `parser.aggregate_consumption`.
- Removed: `stop_and_confirm`, because it waited on `input()` and hung jobs that have no terminal.
- Removed: the `sim_cpu*` and `sim_gpu*` arguments, replaced by `cpu_power=` and `gpu_power=`. Passing a removed argument raises a `TypeError` that names the replacement.
- Removed: PDF reports (`carbontracker --report`), replaced by `carbontracker report`, which prints a table or saves CSV.
- Removed: 2.4.7's `parser` functions that read text logs (`parse_logs`, `get_avg_power_usages`, …). Calling one raises an `AttributeError` that names its replacement in `report()`. `print_aggregate` and `aggregate_consumption` keep their names.
- Python 3.9 or later is now required (was 3.7).

### Requirements and compatibility
- Supported platforms/runtimes:
  - Python 3.9 or later.
  - Linux on x86_64 and Arm (manylinux wheels), measuring Intel CPUs through RAPL and NVIDIA GPUs through NVML.
  - macOS on Apple silicon, measuring CPU, GPU, neural engine and RAM through IOReport, macmon or powermetrics.
  - Windows and macOS on Intel are not supported.
- Dependencies/integrations:
  - No Python dependencies beyond the wheel itself.
  - NVIDIA GPUs need the NVIDIA driver, which provides NVML.
  - Optional: an Electricity Maps API key for live grid data. Without one, carbontracker uses Energy-Charts (Europe), Energinet (DK) or NESO (GB) where they cover the location, and otherwise the country average.
- Compatibility with previous versions:
  - Code written for 2.4.7 runs unchanged, apart from the removed arguments listed above, which raise a `TypeError` naming their replacement.
  - The console output for training loops keeps 2.4.7's layout. Runs billed by Energinet or NESO now print `gCO2` instead of `gCO2eq`, because those publishers count CO2 only.
  - Log files written by 2.4.7 are not read by 3.0.0. `report()` and `parser` read only 3.0.0 records.
  - Records written by 3.0.0 (format 1) will stay readable by later 3.x releases.
- Known limitations:
  - Power is measured per device, not per process. Other programs using the same CPU or GPU count towards a run, so on shared machines the figures include their load.
  - On most Linux systems the CPU's energy counters are readable by root only; a normal user must make them readable after each boot (see Installation).
  - On Linux, only Intel CPUs (RAPL) and NVIDIA GPUs (NVML) are measured. Other CPUs, and Intel CPUs whose counters are not readable, fall back to an estimate from the CPU's rated power (TDP), which is far less accurate. Other GPUs are not measured unless a fixed wattage is given (`gpu_power=`).
  - Without an Electricity Maps key, locations outside the open sources' coverage use a yearly country average, reported as modelled.
  - Emission totals in different units (CO2, CO2eq, unstated) are reported side by side and cannot be combined into one figure.
  - Profiler mode reports energy and power only, measures components rather than the whole system, and does not support `epoch_start()` or `predict()`.

### Upgrade and migration

Starting version: 2.4.x.

1. Install 3.0.0 into the environment (see Installation). It replaces the `carbontracker` package.
2. Replace any removed arguments. `sim_cpu*` becomes `cpu_power=<watts>`, `sim_gpu*` becomes `gpu_power=<watts>`, and `stop_and_confirm` is dropped. The `TypeError` raised for each names the replacement.
3. Replace `carbontracker --report` (PDF) with `carbontracker report`, and any other `carbontracker.parser` helpers with `report()`.
4. Optionally run `carbontracker init` to save an Electricity Maps key, and `carbontracker check` to see which sources the machine offers.

No configuration or data conversion is needed. Logs written by 2.4.7 are not read by 3.0.0, so keep them, and the 2.4.7 installation that reads them, if you still need to aggregate them. To roll back, install 2.4.7 again: it does not read records written by 3.0.0.

### Installation and deployment

#### Requirements

* Python 3.9 or later
* Linux with Intel CPUs (RAPL) and/or NVIDIA GPUs, or macOS on Apple silicon
* Optional: an [Electricity Maps](https://www.electricitymaps.com) API key for
  live grid data. Without one, open sources or the country average are used.

#### Detailed Steps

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

The most up-to-date installation and usage instructions can be found
[here](https://github.com/dadyownes15/carbontracker_3/blob/v3.0.0.dev4/README.md).

### Security, privacy, and data handling

- **Where data is processed and stored.** Carbontracker runs entirely on the user's machine. Measurements and run records are written to the local `log_dir` (`run-<id>.ct` and `output.log`) and are not uploaded anywhere.
- **What a record contains.** Timestamps, the tracked command line, the names of the measured devices, the grid location used, power and energy readings, and the emissions figures with their sources. Command lines can contain paths or arguments, so operators should handle log folders as they would other job logs.
- **External services.** Carbontracker contacts these services only to find the grid's carbon intensity and the machine's location:
  - ipinfo.io, to find the location from the machine's IP address, when no location is given;
  - Electricity Maps, when an API key is saved;
  - Energy-Charts, Energinet (Energi Data Service) and NESO (Carbon Intensity API), when they cover the location.

  Giving a location (`zone=`, `country=`, `coordinates=`) avoids the IP lookup. Giving a fixed `intensity=` as well, or using profiler mode, contacts no network service.
- **API keys.** The Electricity Maps key is stored only in `~/.config/carbontracker/config.toml`, created readable by the user alone (mode 0600). Keys never appear in any printout, log or record.
- **Access to energy counters.** Reading Intel RAPL counters as a normal user requires making them world-readable (see Installation). This is a choice for the machine's operator: the counters reveal the CPU's energy use to all local users.

### Documentation
- Tool description: [docs/README.md](README.md)
- User guide: https://github.com/dadyownes15/carbontracker_3/blob/v3.0.0.dev4/README.md
- API/technical reference: Not available yet

### Demo and media
- Demo video: N/A

## Acknowledgements
The development and integration of this tool was funded by the DataPACT project, EC Horizon Europe Grant Agreement No. 101189771 (https://cordis.europa.eu/project/id/101189771)
