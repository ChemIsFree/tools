from pathlib import Path
import json
import re

import yaml


ROOT = Path(__file__).resolve().parents[2]

TOOLS_FILE = ROOT / "data" / "tools.yaml"
TAXONOMY_FILE = ROOT / "data" / "taxonomy.yaml"
CURATION_FILE = ROOT / "data" / "category_curation.yaml"
ASSAYER_FILE = ROOT / "data" / "assayer_free_registry.json"
CATEGORIES_DIR = ROOT / "categories"


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def normalized_name(value):
    return re.sub(r"[^a-z0-9]+", "", str(value or "").lower())


def name_matches(tool, aliases):
    values = [normalized_name(tool.get("name")), normalized_name(tool.get("id"))]
    targets = [normalized_name(alias) for alias in aliases]
    return any(value and target and (value == target or (value.startswith("assayer") and value[7:] == target))
               for value in values for target in targets)


def format_status(status):

    return {
        "chemisfree-project": "**ChemIsFree Project**",
        "community-project": "Community Project",
        "curated-resource": "Curated Resource",
        "archived": "Archived",
    }.get(
        status,
        status or ""
    )


def format_list(values):

    if not values:
        return "—"

    return " / ".join(
        str(value)
        .replace("-", " ")
        .title()
        for value in values
    )


def get_task_name(
    taxonomy,
    task_id
):

    for domain in taxonomy.get(
        "domains",
        {}
    ).values():

        for task in domain.get(
            "tasks",
            []
        ):

            if task.get("id") == task_id:

                return task.get(
                    "name",
                    task_id
                )

    return (
        str(task_id)
        .replace("-", " ")
        .title()
    )


# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

def main():

    with open(
        TOOLS_FILE,
        "r",
        encoding="utf-8"
    ) as handle:

        tools_data = yaml.safe_load(
            handle
        )

    with open(
        TAXONOMY_FILE,
        "r",
        encoding="utf-8"
    ) as handle:

        taxonomy = yaml.safe_load(
            handle
        )

    with open(CURATION_FILE, "r", encoding="utf-8") as handle:
        curation_data = yaml.safe_load(handle) or {}

    curated_keep = {
        category_id: list((rule or {}).get("keep") or [])
        for category_id, rule in (curation_data.get("category_curation", {}) or {}).items()
        if isinstance(rule, dict) and rule.get("keep")
    }

    tools = tools_data.get(
        "tools",
        []
    )

    with open(ASSAYER_FILE, "r", encoding="utf-8") as handle:
        imported_tools = json.load(handle)

    domains = taxonomy.get(
        "domains",
        {}
    )


    # -----------------------------------------------------
    # Remove obsolete generated pages
    # -----------------------------------------------------

    CATEGORIES_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for file in CATEGORIES_DIR.glob(
        "*.md"
    ):

        file.unlink()


    # -----------------------------------------------------
    # Generate one page per major domain
    # -----------------------------------------------------

    for domain_id, domain in domains.items():

        if domain_id == "libraries-datasets":
            # Libraries & Datasets has a resource whitelist plus a very small set of
            # relevant applications. Keep it separate from the broader legacy tags.
            libraries_rule = (curation_data.get("category_curation", {}) or {}).get(domain_id, {}) or {}
            selected_keep = list(libraries_rule.get("resources") or []) + list(libraries_rule.get("tools") or [])
            primary_names = {normalized_name(tool.get("name")) for tool in tools}
            primary_urls = {
                str(tool.get("website") or "").strip().lower().rstrip("/")
                for tool in tools if tool.get("website")
            }
            curated_imports = []
            seen_names = set(primary_names)
            seen_urls = set(primary_urls)
            for source_item in imported_tools:
                item = dict(source_item)
                if not name_matches(item, selected_keep):
                    continue
                item_name = normalized_name(item.get("name"))
                item_url = str(item.get("website") or "").strip().lower().rstrip("/")
                if (item_name and item_name in seen_names) or (item_url and item_url in seen_urls):
                    continue
                curated_imports.append(item)
                if item_name:
                    seen_names.add(item_name)
                if item_url:
                    seen_urls.add(item_url)

            curated_pool = [dict(tool) for tool in tools] + curated_imports
            for item in curated_pool:
                for override in (curation_data.get("category_curation", {}) or {}).get("record_overrides", []):
                    if name_matches(item, override.get("names") or []):
                        for field in ("name", "description", "catalogue", "resource_type", "type", "tasks", "access",
                                      "source_available", "license", "platforms", "interface", "languages",
                                      "gpu", "installation", "status", "developers", "website", "repository",
                                      "documentation", "citation", "notes", "verification", "chemisfree_status",
                                      "interface_classification"):
                            if field in override and override[field] is not None:
                                item[field] = override[field]
                        if override.get("clear_resource_type"):
                            item.pop("resource_type", None)
            domain_tools = [tool for tool in curated_pool if name_matches(tool, selected_keep)]
        elif domain_id in curated_keep:
            # Editorial categories use an explicit shortlist, including imported Assayer
            # records when they provide the best existing metadata. Reuse records rather
            # than creating duplicate rows for the same name or official URL.
            selected_keep = curated_keep[domain_id]
            primary_names = {normalized_name(tool.get("name")) for tool in tools}
            primary_urls = {
                str(tool.get("website") or "").strip().lower().rstrip("/")
                for tool in tools if tool.get("website")
            }
            curated_imports = []
            seen_names = set(primary_names)
            seen_urls = set(primary_urls)
            for source_item in imported_tools:
                item = dict(source_item)
                if not name_matches(item, selected_keep):
                    continue
                item_name = normalized_name(item.get("name"))
                item_url = str(item.get("website") or "").strip().lower().rstrip("/")
                if (item_name and item_name in seen_names) or (item_url and item_url in seen_urls):
                    continue
                curated_imports.append(item)
                if item_name:
                    seen_names.add(item_name)
                if item_url:
                    seen_urls.add(item_url)

            curated_pool = [dict(tool) for tool in tools] + curated_imports
            for item in curated_pool:
                for override in (curation_data.get("category_curation", {}) or {}).get("record_overrides", []):
                    if name_matches(item, override.get("names") or []):
                        for field in ("name", "description", "catalogue", "resource_type", "type", "access",
                                      "source_available", "license", "platforms", "interface", "languages",
                                      "gpu", "installation", "status", "developers", "website", "repository",
                                      "documentation", "citation", "notes", "verification", "chemisfree_status",
                                      "interface_classification"):
                            if field in override and override[field] is not None:
                                item[field] = override[field]
                        if override.get("clear_resource_type"):
                            item.pop("resource_type", None)
            domain_tools = [
                tool for tool in curated_pool
                if name_matches(tool, selected_keep)
            ]
        else:
            domain_tools = [
                tool
                for tool in tools
                if domain_id in (
                    tool.get(
                        "domain",
                        []
                    )
                )
            ]

        if not domain_tools:
            continue


        output = []

        domain_name = domain.get(
            "name",
            domain_id
        )

        domain_description = domain.get(
            "description",
            ""
        )


        output.append(
            f"# {domain_name}\n"
        )

        if domain_description:

            output.append(
                f"{domain_description}\n"
            )


        output.append(
            "---\n"
        )

        output.append(
            "## Applications\n"
        )


        applications = [
            tool
            for tool in domain_tools
            if tool.get(
                "catalogue"
            ) == "app"
        ]


        resources = [
            tool
            for tool in domain_tools
            if tool.get(
                "catalogue"
            ) == "resource"
        ]


        # -------------------------------------------------
        # Applications
        # -------------------------------------------------

        if applications:
            category_rule = (curation_data.get("category_curation", {}) or {}).get(domain_id, {}) or {}
            category_groups = category_rule.get("subcategories") or {}
            category_labels = category_rule.get("subcategory_labels") or {}

            def render_application_rows(group_apps, organization=False, aliases=None):
                rows = []
                for tool in group_apps:
                    name = tool.get("name", "Unnamed")
                    website = tool.get("website", "")
                    if website:
                        name = f"[{name}]({website})"
                    task_names = [
                        get_task_name(taxonomy, task_id)
                        for task_id in tool.get("tasks", [])
                    ]
                    interfaces = tool.get("interface", [])
                    interface = []
                    if "gui" in interfaces or "web" in interfaces:
                        interface.append("GUI / Web")
                    if "cli" in interfaces:
                        interface.append("CLI")

                    if organization:
                        organization_rule = (curation_data.get("category_curation", {}) or {}).get("organization", {}) or {}
                        organization_groups = organization_rule.get("subcategories") or {}
                        organization_area = next(
                            (group_id.replace("-", " ").title() for group_id, values in organization_groups.items()
                             if name_matches(tool, values or [])),
                            "—",
                        )
                        rows.append(
                            "| " + f"{name} | {organization_area} | " +
                            f"{'; '.join(task_names) or '—'} | " +
                            f"{format_list(tool.get('access', []))} | " +
                            f"{' + '.join(interface) or '—'} | " +
                            f"{format_list(tool.get('platforms', []))} | " +
                            f"{format_status(tool.get('chemisfree_status'))} |"
                        )
                    else:
                        rows.append(
                            "| " + f"{name} | " +
                            f"{'; '.join(task_names) or '—'} | " +
                            f"{format_list(tool.get('access', []))} | " +
                            f"{' + '.join(interface) or '—'} | " +
                            f"{format_list(tool.get('platforms', []))} | " +
                            f"{format_status(tool.get('chemisfree_status'))} |"
                        )
                return rows

            if category_groups and domain_id in {"target-identification", "protein-structures", "visualization", "binding-pockets"}:
                output.append("## Applications")
                assigned = []
                for subcategory_id, aliases in category_groups.items():
                    group_apps = [tool for tool in applications if name_matches(tool, aliases or [])]
                    assigned.extend(group_apps)
                    if not group_apps:
                        continue
                    heading = category_labels.get(
                        subcategory_id,
                        subcategory_id.replace("-", " ").title(),
                    )
                    output.append(f"\n### {heading}\n")
                    output.append("| Application | Tasks | Access | Interface | Platforms | Status |")
                    output.append("|---|---|---|---|---|---|")
                    group_apps = sorted(
                        group_apps,
                        key=lambda item: next(
                            (index for index, alias in enumerate(aliases or []) if name_matches(item, [alias])),
                            len(aliases or []),
                        ),
                    )
                    output.extend(render_application_rows(group_apps))
                unmatched = [tool.get("name", tool.get("id", "Unnamed")) for tool in applications
                             if not any(name_matches(tool, aliases or []) for aliases in category_groups.values())]
                if unmatched:
                    raise ValueError(f"{domain_id} applications missing subcategory assignments: {unmatched}")
            elif domain_id == "organization":
                output.append("| Application | Workflow area | Tasks | Access | Interface | Platforms | Status |")
                output.append("|---|---|---|---|---|---|---|")
                organization_order = category_rule.get("keep") or []
                ordered = sorted(
                    applications,
                    key=lambda item: next(
                        (index for index, alias in enumerate(organization_order) if name_matches(item, [alias])),
                        len(organization_order),
                    ),
                )
                output.extend(render_application_rows(ordered, organization=True))
            else:
                output.append("| Application | Tasks | Access | Interface | Platforms | Status |")
                output.append("|---|---|---|---|---|---|")
                output.extend(render_application_rows(sorted(applications, key=lambda item: item.get("name", "").lower())))


        else:

            output.append(
                "No applications are currently listed in this area.\n"
            )


        # -------------------------------------------------
        # Supporting resources
        # -------------------------------------------------

        if resources:
            if domain_id == "organization":
                organization_rule = (curation_data.get("category_curation", {}) or {}).get("organization", {}) or {}
                organization_groups = organization_rule.get("subcategories") or {}
                output.append("\n## Supporting Resources\n")
                output.append("| Resource | Workflow area | Type | Primary use | Access | Licence |")
                output.append("|---|---|---|---|---|---|")
                resource_order = organization_rule.get("resources") or []
                for tool in sorted(
                    resources,
                    key=lambda item: next(
                        (index for index, alias in enumerate(resource_order) if name_matches(item, [alias])),
                        len(resource_order),
                    ),
                ):
                    name = tool.get("name", "Unnamed")
                    website = tool.get("website", "")
                    if website:
                        name = f"[{name}]({website})"
                    organization_area = next(
                        (group_id.replace("-", " ").title() for group_id, aliases in organization_groups.items()
                         if name_matches(tool, aliases or [])),
                        "—",
                    )
                    description = " ".join(str(tool.get("description") or "—").split()).replace("|", "&#124;")
                    licence = str(tool.get("license") or "Not specified").replace("|", "&#124;")
                    resource_type = tool.get("resource_type") or tool.get("type", "resource")
                    output.append(
                        "| "
                        f"{name} | "
                        f"{organization_area} | "
                        f"{resource_type} | "
                        f"{description} | "
                        f"{format_list(tool.get('access', []))} | "
                        f"{licence} |"
                    )
            elif domain_id == "libraries-datasets":
                libraries_rule = (curation_data.get("category_curation", {}) or {}).get(domain_id, {}) or {}
                resource_order = libraries_rule.get("resources") or []
                groups = libraries_rule.get("subcategories") or {}
                group_layout = {
                    "core-cheminformatics-libraries": ("Libraries", "A. Core cheminformatics libraries"),
                    "drug-discovery-ml-libraries": ("Libraries", "B. Drug-discovery ML libraries"),
                    "molecular-modelling-libraries": ("Libraries", "C. Molecular modelling and bioinformatics libraries"),
                    "compound-and-natural-product-collections": ("Databases and compound collections", "D. Chemical compound, screening, and natural-product collections"),
                    "bioactivity-target-databases": ("Bioactivity and target data", "E. Bioactivity and target databases"),
                    "protein-structure-archives": ("Structural and predictive datasets", "F. Protein structures and biological reference archives"),
                    "admet-qsar-benchmarks": ("Structural and predictive datasets", "G. ADMET, QSAR, and molecular-property datasets"),
                    "structure-based-benchmarks": ("Structural and predictive datasets", "H. Structure-based screening and docking benchmarks"),
                    "generative-and-reaction-datasets": ("Structural and predictive datasets", "I. Generative chemistry and reaction datasets"),
                }
                current_parent = None

                for subcategory_id, aliases in groups.items():
                    group_resources = [
                        tool for tool in resources
                        if name_matches(tool, aliases or [])
                    ]
                    if not group_resources:
                        continue

                    parent, heading = group_layout.get(
                        subcategory_id,
                        ("Supporting datasets and libraries", subcategory_id.replace("-", " ").title()),
                    )
                    if parent != current_parent:
                        output.append(f"\n## {parent}\n")
                        current_parent = parent
                    output.append(f"\n### {heading}\n")
                    output.append("| Resource | Type | Primary use | Access | Licence |")
                    output.append("|---|---|---|---|---|")

                    def resource_priority(item):
                        return next(
                            (index for index, alias in enumerate(resource_order)
                             if name_matches(item, [alias])),
                            len(resource_order),
                        )

                    for tool in sorted(group_resources, key=resource_priority):
                        name = tool.get("name", "Unnamed")
                        website = tool.get("website", "")
                        if website:
                            name = f"[{name}]({website})"
                        resource_type = tool.get("resource_type") or tool.get("type", "resource")
                        description = " ".join(str(tool.get("description") or "—").split())
                        description = description.replace("|", "&#124;")
                        licence = str(tool.get("license") or "Not specified").replace("|", "&#124;")
                        output.append(
                            "| "
                            f"{name} | "
                            f"{resource_type} | "
                            f"{description} | "
                            f"{format_list(tool.get('access', []))} | "
                            f"{licence} |"
                        )

                output.append(
                    "\n**Data use:** Availability does not imply unrestricted reuse. Check the original "
                    "source licence, redistribution terms, provenance, assay units and conditions, "
                    "dataset version, and train/test leakage before modelling or publication. "
                    "Predicted structures, experimental archives, vendor catalogues and curated "
                    "benchmark sets are not interchangeable.\n"
                )
            elif category_groups and domain_id in {"target-identification", "protein-structures", "visualization", "binding-pockets"}:
                output.append("\\n## Supporting Resources\\n")
                assigned = []
                for subcategory_id, aliases in category_groups.items():
                    group_resources = [tool for tool in resources if name_matches(tool, aliases or [])]
                    assigned.extend(group_resources)
                    if not group_resources:
                        continue
                    heading = category_labels.get(
                        subcategory_id,
                        subcategory_id.replace("-", " ").title(),
                    )
                    output.append(f"\\n### {heading}\\n")
                    output.append("| Resource | Type | Primary use | Access | Licence |")
                    output.append("|---|---|---|---|---|")
                    for tool in sorted(
                        group_resources,
                        key=lambda item: next(
                            (index for index, alias in enumerate(aliases or []) if name_matches(item, [alias])),
                            len(aliases or []),
                        ),
                    ):
                        name = tool.get("name", "Unnamed")
                        website = tool.get("website", "")
                        if website:
                            name = f"[{name}]({website})"
                        resource_type = tool.get("resource_type") or tool.get("type", "resource")
                        description = " ".join(str(tool.get("description") or "—").split()).replace("|", "&#124;")
                        licence = str(tool.get("license") or "Not specified").replace("|", "&#124;")
                        output.append(
                            "| " + f"{name} | " + f"{resource_type} | " +
                            f"{description} | " + f"{format_list(tool.get('access', []))} | " +
                            f"{licence} |"
                        )
                unmatched = [tool.get("name", tool.get("id", "Unnamed")) for tool in resources
                             if not any(name_matches(tool, aliases or []) for aliases in category_groups.values())]
                if unmatched:
                    raise ValueError(f"{domain_id} resources missing subcategory assignments: {unmatched}")
            else:
                output.append("\\n## Supporting Resources\\n")
                output.append("| Resource | Type | Tasks | Access | Interface |")
                output.append("|---|---|---|---|---|")

                for tool in sorted(
                    resources,
                    key=lambda item: item.get("name", "").lower()
                ):
                    name = tool.get("name", "Unnamed")
                    website = tool.get("website", "")
                    if website:
                        name = f"[{name}]({website})"

                    task_names = [
                        get_task_name(taxonomy, task_id)
                        for task_id in tool.get("tasks", [])
                    ]
                    interface = []
                    interfaces = tool.get("interface", [])
                    if "gui" in interfaces or "web" in interfaces:
                        interface.append("GUI / Web")
                    if "cli" in interfaces:
                        interface.append("CLI")

                    resource_type = tool.get("resource_type") or tool.get("type", "resource")
                    output.append(
                        "| "
                        f"{name} | "
                        f"{resource_type} | "
                        f"{'; '.join(task_names) or '—'} | "
                        f"{format_list(tool.get('access', []))} | "
                        f"{' + '.join(interface) or '—'} |"
                    )

        output.append(
            "\n---\n"
        )

        output.append(
            "[← Back to ChemIsFree Tools](../README.md)\n"
        )


        filename = (
            domain_id
            .replace(
                "/",
                "-"
            )
            + ".md"
        )


        output_file = (
            CATEGORIES_DIR /
            filename
        )


        output_file.write_text(
            "\n".join(output),
            encoding="utf-8"
        )


        print(
            f"Generated {output_file}"
        )


if __name__ == "__main__":
    main()
