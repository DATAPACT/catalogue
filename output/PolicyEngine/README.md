# Policy Engine

Powered by

[![UoSLOGO](./images/UniSouthampton.png)](https://dips.soton.ac.uk/#home)

## **General Description**

The Policy Engine provides an integrated suite of functionalities to inspect, process and use ODRL policies. 
The core components of the ODRL Engine are:
* __The OVAL Policy Evaluator__ A comprehensive and semantically-grounded ODRL Evaluator that supports both the Monitoring 
and the Access Control scenarios and includes reasoning.
  * In __Monitoring Mode__ it can parse CSV files 
containing a log of events and compute whether such events comply or not with a given ODRL policy. A list of supported 
features can be found [here](documentation/evaluator_feature_support.md). 
  * With its __Access Control Mode__, it can ingest an access 
request and a policy and provides a report, based on configurable semantics, on whether the access request can be granted, and if yes, under which conditions.
* __The DIPS ODRL Validator__ A utility validator that inspects ODRL files to determine if they are correct RDF files 
containing syntactically correct ODRL files, using SHACL shapes for validation. Generates policy macro-statistics (e.g. 
number and types of rules) if the ODRL file is valid, or else generates a SHACL validation report showing the validation 
errors.
* __The DIPS ODRL Generator__ A generator of synthetic ODRL policies that can generate ODRL policies of any size based 
on a large amount of configuration options.
* __The DIPS State of the World Generator__ A generator capable of creating synthetic logs of events of any size based 
on a specific ODRL policy passed as input. The resulting State of the World objects, along with the policy used to 
generate them, can be evaluated by the OVAL Evaluator.

## **Main Goal/Functionalities**

Currently the following main functionalities are supported: 

* Validating the correctness of an ODRL policy file against the specification
* Evaluating one or more ODRL policies against a State of the World (like an event log, or a data access request)
* Generating synthetic ODRL policies, and generating synthetic States of the World about policies to be used for testing purposes.
* Generating ODRL Profiles (ontologies) that contain domain-specific vocabulary compatible with this tool.

## **Commercial Information**


| Organisation (s) | License Nature | License |
| --- | --- | --- |
| University of Southampton  | Open Source | MIT Licence |


## **How To Install**

### Requirements

Python, and Docker.

### Detailed Steps

The most updated installation instructions can be found [here](https://github.com/DATAPACT/ODRL-Engine/blob/main/README.md).

## Expected KPIs

| What | How | Values |
| --- | --- | --- |
| 1) Support Policy Comparison 2) Support different policy evaluation semantics (see paper) and complex language features (such as obligations, duties, remedies, consequence) | 1) fully fledged comparison of policies, supporting all common ODRL features (85% of features, see KPI for policy editor) 2) experiments comparing different semantics and features  | 1) at least two semantics and two complex features 2) support of ODRL 2.2 (ODRL Lite and Full ODRL) and main semantics from Jaime et al. Evaluation and Comparison Semantics for ODRL, 2025   |

Progress towards KPIs:
* 04/03/2026: 1) Implemented "refinements" and "constraints" on policy comparison engine 2) the engine currently supports ODRL lite semantics with permissions and prohibitions
