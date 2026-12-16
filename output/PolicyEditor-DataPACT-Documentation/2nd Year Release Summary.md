## Towards a reference ODRL 2.2 Policy Editor

**Policy Editor (extended version)** is now available. 

The Open Digital Rights Language (ODRL) is a standardised machine-readable vocabulary and policy expression language, maintained and developed by W3C. 
It allows data providers and consumers to explicitly define and agree policies that can be used to automatically manage the permissions, prohibitions, and obligations controlling the usage of digital content and services. 
ODRL is being increasingly adopted to help automate compliance within ever more complex machine driven commercial ecosystems. 
However, the ODRL specification is complex for non-specialist users and there is a lack of comprehensive user-facing tooling to assist in the creation of the required policies. 
Therefore, the creation of machine processable policies remains difficult for business domain experts who may not be specialists in ODRL and associated semantic development standards (e.g. JSON-LD and RDF Turtle). 
Here we have the UoS Policy Editor actively developing towards solving this problem. 
We intend that this work will underpin the creation of a reference editor capability to enhance the evolution of the full ODRL specification

Existing ODRL policy edit tooling using ODRL only focus on small subsets of this policy language. 

**In this release, we have majorly reworked the UI and processing capabilities from the previous DataPACT editor.**

Notably, we have simplified and extended profile support along with dynamic validation and policy output checking.
We have also extended support for rule specification. Notably full logical refinement/constraint and Duty/Remedy/Consequence support.
We have also greatly improved the user configurabilty capablities to allow better seamless integration with user workflows.



The tool is available to try live at [DIPS website](https://dips.soton.ac.uk/odrl-editor-demo/), and the code is available [here](https://github.com/DATAPACT/ODRL_Editor_Demo_v2). 

For more information please contact Dr Chris Maidens (c.maidens@soton.ac.uk)

More documentation can be found [here](https://github.com/DATAPACT/PolicyEditor-DataPACT-Documentation)
