# Diagram assets and icon selection

Links resolve relative to this reference file. Bundled icons are embedded in each generated diagram, so the delivered `.drawio` file does not depend on the skill folder.

**Red Hat icon libraries** (official draw.io mxlibrary files with embedded SVG icons):
- [../diagrams/RH_Technology_Library.xml](../diagrams/RH_Technology_Library.xml) - Red Hat product icons (OpenShift, RHEL, Quay, ACM, ACS, etc.) — **use this as the primary icon source**
- [../diagrams/RH_Ansible_Library.xml](../diagrams/RH_Ansible_Library.xml) - Ansible Automation Platform icons
- [../diagrams/RH_Software_Tech_Library.xml](../diagrams/RH_Software_Tech_Library.xml) - General software/technology concept icons
- [../diagrams/RH_Hardware_Library.xml](../diagrams/RH_Hardware_Library.xml) - Hardware and infrastructure icons (servers, storage, network)

**How to use icons in generated diagrams:**

1. Read the relevant icon library XML file (primarily `RH_Technology_Library.xml`)
2. Each icon entry has a `"data"` field containing `data:image/svg+xml;base64,...` and a `"title"` field
3. **CRITICAL — convert base64 to URL-encoded before embedding:** The `"data"` field uses `data:image/svg+xml;base64,<b64>` format, but the semicolon before `base64` breaks draw.io's style parser (which splits on `;`). You MUST decode the base64 to raw SVG and re-encode as URL-encoded: `data:image/svg+xml,<percent-encoded-svg>`. Use Python: `urllib.parse.quote(base64.b64decode(b64).decode('utf-8'), safe='')`
4. Set the icon cell style to: `shape=image;html=1;verticalLabelPosition=bottom;labelBackgroundColor=default;verticalAlign=top;aspect=fixed;imageAspect=0;image=<url-encoded-data-uri>;fontFamily=Red Hat Text;fontSize=11;fontColor=#151515;`
5. Always include `html=1` in the style so that `&#xa;` line breaks in labels render correctly
6. Each icon entry also has `"w"` and `"h"` — the cell geometry MUST use this native ratio (`height = width * h/w`). Square icons get square cells; adding label padding to the height stretches the image because `imageAspect=0` fills the cell
7. **For `RH_Technology_Library` icons: ALWAYS use the `Standard-RGB` variant.** These are the full-color product icons with the rounded-square brand background. When searching for a Technology Library icon, match titles ending in `-Standard-RGB`. Only fall back to Black/Red/White variants if no Standard-RGB variant exists for that icon.
8. For `RH_Hardware_Library` and `RH_Software_Tech_Library` icons (which have no Standard-RGB variant): use `*-Black-RGB` on light backgrounds, `*-Red-RGB` for accent, `*-White-RGB` on dark backgrounds
9. **Use a Python script** to generate diagram XML — this handles base64-to-URL conversion, XML escaping, and validation automatically. Never hand-write data URIs into XML.

**Icon mapping table — which icon to use for each component:**

| Component | Exact icon title | Library file |
|---|---|---|
| OpenShift cluster | `Technology icon-Red Hat-OpenShift-Standard-RGB` | RH_Technology_Library |
| ACM (cluster management) | `Technology icon-Red Hat-Advanced Cluster Management for Kubernetes-Standard-RGB` | RH_Technology_Library |
| ACS (cluster security) | `Technology icon-Red Hat-Advanced Cluster Security for Kubernetes-Standard-RGB` | RH_Technology_Library |
| OpenShift GitOps / ArgoCD | `Technology icon-Red Hat-OpenShift GitOps-Standard-RGB` | RH_Technology_Library |
| OpenShift Pipelines / Tekton | `Technology icon-Red Hat-OpenShift Pipelines-Standard-RGB` | RH_Technology_Library |
| Service Mesh / Istio | `Technology icon-Red Hat-OpenShift Service Mesh-Standard-RGB` | RH_Technology_Library |
| OpenShift Serverless | `Technology icon-Red Hat-OpenShift Serverless-Standard-RGB` | RH_Technology_Library |
| OpenShift Virtualization | `Technology icon-Red Hat-OpenShift Virtualization-Standard-RGB` | RH_Technology_Library |
| Quay / container registry | `Technology icon-Red Hat-Quay-Standard-RGB` | RH_Technology_Library |
| RHEL node | `Technology icon-Red Hat-Enterprise Linux-Standard-RGB` | RH_Technology_Library |
| SSO / IdP | `Technology icon-Red Hat-Single sign on-Standard-RGB` | RH_Technology_Library |
| 3scale API Management | `Technology icon-Red Hat-3scale API Management-Standard-RGB` | RH_Technology_Library |
| AMQ / messaging | `Technology icon-Red Hat-AMQ-Standard-RGB` | RH_Technology_Library |
| Dev Spaces | `Technology icon-Red Hat-OpenShift Dev Spaces-Standard-RGB` | RH_Technology_Library |
| Data Science | `Technology icon-Red Hat-OpenShift Data Science-Standard-RGB` | RH_Technology_Library |
| Compliance operator | `Technology icon-Red Hat-Compliance operator-Standard-RGB` | RH_Technology_Library |
| OpenStack | `Technology icon-Red Hat-OpenStack Platform-Standard-RGB` | RH_Technology_Library |
| Insights / Monitoring | `Technology icon-Red Hat-Insights-Standard-RGB` | RH_Technology_Library |
| Distributed tracing | `Technology icon-Red Hat-Distributed tracing-Standard-RGB` | RH_Technology_Library |
| Migration toolkit | `Technology icon-Red Hat-Migration toolkit-Standard-RGB` | RH_Technology_Library |
| Developer Hub | `Technology icon-Red Hat-Developer Hub-Standard-RGB` | RH_Technology_Library |
| Runtimes | `Technology icon-Red Hat-Runtimes-Standard-RGB` | RH_Technology_Library |
| JBoss EAP | `Technology icon-Red Hat-JBoss EAP-Standard-RGB` | RH_Technology_Library |
| Quarkus | `Technology icon-Red Hat-build of Quarkus-Standard-RGB` | RH_Technology_Library |
| Apache Camel | `Technology icon-Red Hat-build of Apache Camel-Standard-RGB` | RH_Technology_Library |
| Sandboxed containers | `Technology icon-Red Hat-OpenShift sandboxed containers-Standard-RGB` | RH_Technology_Library |
| Trusted App Pipeline | `Technology icon-Red Hat-Trusted Application Pipeline-Standard-RGB` | RH_Technology_Library |
| Device Edge | `Technology icon-Red Hat-Device Edge-Standard-RGB` | RH_Technology_Library |
| Ansible Automation Platform | `Technology icon-Red Hat-Ansible Automation Platform-Standard-RGB` | RH_Technology_Library |
| Automation controller | `Technology icon-Red Hat-Automation controller-Standard-RGB` | RH_Technology_Library |
| Automation mesh | `Technology icon-Red Hat-Automation mesh-Standard-RGB` | RH_Technology_Library |
| Server / node | `Icon-Red Hat-Server-A-Black-RGB` | RH_Hardware_Library |
| Server rack | `Icon-Red Hat-Server stack-A-Black-RGB` | RH_Hardware_Library |
| Virtual server / VM | `Icon-Red Hat-Virtual server-A-Black-RGB` | RH_Hardware_Library |
| Storage | `Icon-Red Hat-Storage-A-Black-RGB` | RH_Hardware_Library |
| Storage stack | `Icon-Red Hat-Storage stack-A-Black-RGB` | RH_Hardware_Library |
| Virtual storage | `Icon-Red Hat-Virtual storage-A-Black-RGB` | RH_Hardware_Library |
| Load balancer | `Icon-Red Hat-Router load balancer-A-Black-RGB` | RH_Hardware_Library |
| Firewall | `Icon-Red Hat-Firewall A-Black-RGB` (note: no hyphen before `A`) | RH_Software_Tech_Library |
| Cloud | `Icon-Red Hat-Cloud-A-Black-RGB` | RH_Software_Tech_Library |
| Container | `Icon-Red Hat-Container-A-Black-RGB` | RH_Software_Tech_Library |
| Container registry | `Icon-Red Hat-Container registry-A-Black-RGB` | RH_Software_Tech_Library |
| Kubernetes pod | `Icon-Red Hat-Kubernetes pod-A-Black-RGB` | RH_Software_Tech_Library |
| API endpoint | `Icon-Red Hat-API-A-Black-RGB` | RH_Software_Tech_Library |
| Microservices | `Icon-Red Hat-Microservices-A-Black-RGB` | RH_Software_Tech_Library |
| Network | `Icon-Red Hat-Network-A-Black-RGB` | RH_Software_Tech_Library |
| Virtual machine (guest) | `Icon-Red Hat-Virtual server-A-Black-RGB` | RH_Hardware_Library |
| AWS / public cloud account | `Icon-Red Hat-Cloud-A-Black-RGB` | RH_Software_Tech_Library |
| End users | Use `load_icons()["__users__"]` or `Sheet.person()` from [../scripts/c4_drawio.py](../scripts/c4_drawio.py) | (inline) |
| Data center | `Icon-Red Hat-Datacenter-A-Black-RGB` | RH_Software_Tech_Library |
| Edge computing | `Icon-Red Hat-Edge-A-Black-RGB` | RH_Software_Tech_Library |

> **Icon variant preference:**
> - **RH_Technology_Library**: ALWAYS use `Standard-RGB` variants (full-color product icons with rounded-square brand background). These are the canonical product icons.
> - **RH_Ansible_Library**: Also use `Standard-RGB` variants when available.
> - **RH_Hardware_Library / RH_Software_Tech_Library**: These libraries do not have Standard-RGB variants. Use `Black-RGB` on light backgrounds, `Red-RGB` for accent, `White-RGB` on dark backgrounds.
> - When a component maps to a Technology Library product (e.g., monitoring = Insights, registry = Quay), prefer the Technology Library Standard-RGB icon over a generic Software/Hardware library icon.

Drawio requirements:
- All text uses Red Hat Display (headings) and Red Hat Text (labels)
- Use Red Hat brand colors: Red (#EE0000), Dark Gray (#151515), Medium Gray (#6A6E73), Light Gray (#F0F0F0)
- Use Red Hat icons from the library XML files for all major components
- Use shapes from `drawio-redhat-style.xml` for zone boundaries, namespaces, and structural groupings
- Each diagram sheet must include a title block with solution name and date

