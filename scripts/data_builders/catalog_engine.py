"""Domain-intelligent synthesis helpers for cloud and independent AI service cards."""

from __future__ import annotations

from typing import Any

from .common import build_service_record, slugify


def make_mermaid(provider: str, name: str, category: str) -> str:
    safe_name = name.replace('"', "'")
    if "AI" in category or "Generative" in category or "Agent" in category or "Model" in category:
        return (
            "flowchart LR\n"
            '  Client["App / Developer Client"] --> Gateway["API Gateway & Auth"]\n'
            f'  Gateway --> Core["{safe_name}"]\n'
            '  Core --> Guard["Guardrails, Telemetry & Policies"]\n'
            '  Core --> Store["Grounding / State Store"]'
        )
    if "Database" in category or "Data" in category or "Vector" in category:
        return (
            "flowchart LR\n"
            '  Ingest["ETL / App Producers"] --> Core["' + safe_name + '"]\n'
            '  Core --> Index["Query & Vector / Analytics Engine"]\n'
            '  Index --> AI["AI App / BI Consumers"]\n'
            '  Core --> Gov["Encryption, RBAC & Backup"]'
        )
    if "DevOps" in category or "Testing" in category or "Security" in category or "Observability" in category:
        return (
            "flowchart LR\n"
            '  Repo["Git Source & Specs"] --> Pipe["CI/CD & Policy Engine"]\n'
            f'  Pipe --> Core["{safe_name}"]\n'
            '  Core --> Gate{"Human Approval Gate"}\n'
            '  Gate --> Prod["Hardened Production"]'
        )
    return (
        "flowchart LR\n"
        '  User["End User / Service"] --> Edge["Edge / Ingress & Auth"]\n'
        f'  Edge --> Core["{safe_name}"]\n'
        '  Core --> Data["Managed Data & Cache"]\n'
        '  Core --> Obs["Logs, Metrics & Traces"]'
    )


def default_python_snippet(provider: str, name: str, category: str, docs_url: str) -> str:
    if provider == "azure":
        return (
            f"# Reference pattern for {name}\n"
            f"# Docs: {docs_url}\n"
            "import os\n"
            "from azure.identity import DefaultAzureCredential\n\n"
            "credential = DefaultAzureCredential()\n"
            "endpoint = os.environ.get('AZURE_SERVICE_ENDPOINT', 'https://example.services.ai.azure.com')\n"
            "print(f'Authenticated to {endpoint} using Managed Identity / Entra ID')"
        )
    if provider == "aws":
        return (
            f"# Reference pattern for {name}\n"
            f"# Docs: {docs_url}\n"
            "import boto3\n\n"
            "session = boto3.Session()\n"
            "sts = session.client('sts')\n"
            "identity = sts.get_caller_identity()\n"
            "print(f'AWS IAM identity verified: {identity[\"Arn\"]}')"
        )
    if provider == "gcp":
        return (
            f"# Reference pattern for {name}\n"
            f"# Docs: {docs_url}\n"
            "import os\n"
            "import google.auth\n\n"
            "credentials, project_id = google.auth.default()\n"
            "target_project = os.environ.get('GOOGLE_CLOUD_PROJECT', project_id)\n"
            "print(f'Initialized ADC client for project: {target_project}')"
        )
    return (
        f"# Reference Python integration for {name}\n"
        f"# Docs: {docs_url}\n"
        "import os\n\n"
        "def run_workflow(task_input: str) -> dict:\n"
        "    api_mode = os.environ.get('APP_MODE', 'local-sandbox')\n"
        f"    return {{'tool': '{name}', 'mode': api_mode, 'input': task_input}}\n\n"
        "print(run_workflow('validate architecture'))"
    )


def default_csharp_snippet(provider: str, name: str, docs_url: str) -> str:
    if provider == "azure":
        return (
            f"// .NET 8 / C# pattern for {name}\n"
            f"// Docs: {docs_url}\n"
            "using Azure.Identity;\n\n"
            "var credential = new DefaultAzureCredential();\n"
            f"Console.WriteLine(\"Configured Entra ID credential for {name}\");"
        )
    if provider == "aws":
        return (
            f"// .NET 8 / C# pattern for {name}\n"
            f"// Docs: {docs_url}\n"
            "using Amazon.SecurityToken;\n\n"
            "using var client = new AmazonSecurityTokenServiceClient();\n"
            f"Console.WriteLine(\"Initialized AWS SDK client for {name}\");"
        )
    if provider == "gcp":
        return (
            f"// .NET 8 / C# pattern for {name}\n"
            f"// Docs: {docs_url}\n"
            "using Google.Apis.Auth.OAuth2;\n\n"
            "var credential = await GoogleCredential.GetApplicationDefaultAsync();\n"
            f"Console.WriteLine(\"Initialized ADC for {name}\");"
        )
    return (
        f"// .NET 8 / C# HTTP integration for {name}\n"
        f"// Docs: {docs_url}\n"
        "using System.Net.Http;\n\n"
        "using var http = new HttpClient();\n"
        f"Console.WriteLine(\"Ready to integrate {name} via REST/MCP\");"
    )


def build_from_spec(
    spec: dict[str, Any],
    *,
    provider: str,
    provider_label: str,
    default_docs: str,
    default_video_url: str,
) -> dict[str, Any]:
    name = spec["name"]
    category = spec["category"]
    service_id = spec.get("id") or f"{provider}-{slugify(name)}"
    docs_url = spec.get("docs", default_docs)
    status_code = spec.get("status_code", "ga")
    availability = spec.get(
        "availability_status",
        {
            "ga": "Generally Available",
            "preview": "Public Preview",
            "deprecated": "Deprecated (Migration Recommended)",
            "retired": "Retired / Shut Down",
        }[status_code],
    )
    summary = spec["summary"]
    enterprise = spec.get(
        "enterprise",
        f"In enterprise architectures, {name} integrates with identity, private networking, and centralized observability to deliver governed {category.lower()} workloads at scale.",
    )
    why = spec.get(
        "why",
        f"Engineering teams adopt {name} to standardize {category.lower()} workflows without building undifferentiated plumbing or sacrificing compliance.",
    )
    how = spec.get(
        "how",
        f"{name} exposes managed APIs/SDKs and declarative configuration backed by role-based access control, telemetry pipelines, and automated scaling.",
    )

    return build_service_record(
        service_id=service_id,
        name=name,
        provider=provider,
        provider_label=provider_label,
        category=category,
        difficulty=spec.get("difficulty", "intermediate"),
        status_code=status_code,
        availability_status=availability,
        beginner_definition=summary,
        advanced_explanation=enterprise,
        why_required=why,
        how_it_works=how,
        key_features=spec.get(
            "features",
            [
                f"Managed {category} workflow capabilities for {name}",
                "API/SDK and IaC automation support",
                "Role-based access control and audit logging",
                "Integration with enterprise CI/CD and monitoring pipelines",
            ],
        ),
        enterprise_use_cases=spec.get(
            "use_cases",
            [
                f"Production {category.lower()} workloads powered by {name}",
                "AI-automated SDLC integration with human-in-the-loop governance",
                "Regulated enterprise deployments requiring auditability and private endpoints",
            ],
        ),
        advantages=spec.get(
            "advantages",
            [
                "Reduces operational overhead compared to self-managed alternatives",
                "Native integration with cloud identity, secrets, and monitoring",
            ],
        ),
        limitations=spec.get(
            "limitations",
            [
                "Requires careful IAM/RBAC scoping, quota planning, and cost monitoring",
                "Vendor-specific abstractions should be wrapped behind clean interfaces for multi-cloud portability",
            ],
        ),
        security_considerations=spec.get(
            "security",
            f"Enforce least-privilege identity/RBAC, store credentials in a dedicated secrets vault, enable audit logs, and isolate network traffic via private endpoints when operating {name}.",
        ),
        pricing_model=spec.get(
            "pricing",
            "Consumption / pay-as-you-go or tiered SaaS/enterprise licensing; verify current vendor pricing calculators before production sizing.",
        ),
        prerequisites=spec.get(
            "prerequisites",
            [
                f"Active {provider_label} account or tool environment with least-privilege permissions",
                "Basic familiarity with REST APIs, Git workflows, and JSON/YAML configuration",
            ],
        ),
        implementation_steps=spec.get(
            "steps",
            [
                f"Provision or enable {name} via IaC (Terraform/Bicep/CDK) or official CLI.",
                "Configure least-privilege identity, secrets management, and network boundaries.",
                "Connect application or agent logic using official SDKs and validate outputs in staging.",
                "Attach telemetry/alerts and require human approval before production promotion.",
            ],
        ),
        python_example=spec.get("python", default_python_snippet(provider, name, category, docs_url)),
        csharp_example=spec.get("csharp", default_csharp_snippet(provider, name, docs_url)),
        architecture_diagram=spec.get("diagram", make_mermaid(provider, name, category)),
        equivalents=spec.get(
            "equivalents",
            {
                "azure": name if provider == "azure" else "See Multi-Cloud Comparison Matrix",
                "aws": name if provider == "aws" else "See Multi-Cloud Comparison Matrix",
                "gcp": name if provider == "gcp" else "See Multi-Cloud Comparison Matrix",
            },
        ),
        official_docs_url=docs_url,
        official_training_video_url=spec.get("video_url", default_video_url),
        video_id=spec.get("video_id"),
        interview_questions=spec.get(
            "interview",
            [
                {
                    "question": f"When should an enterprise architect choose {name} over a custom self-hosted alternative?",
                    "answer": f"Choose {name} when managed reliability, built-in identity/compliance controls, and faster time-to-production outweigh the flexibility of maintaining custom infrastructure.",
                },
                {
                    "question": f"What security and cost controls are essential before deploying {name} to production?",
                    "answer": "Enforce least-privilege RBAC, private network routing where supported, centralized secrets management, budget alerts, and human approval gates for destructive or production changes.",
                },
            ],
        ),
        practical_assignment=spec.get(
            "assignment",
            f"Design a minimal staging prototype using {name}, document its IAM permissions, add automated smoke validation, and draft a Mermaid architecture diagram.",
        ),
        future_relevance=spec.get(
            "future",
            f"{name} continues evolving toward deeper AI-assisted automation, open standards (such as OpenTelemetry/MCP where applicable), and stronger governance controls.",
        ),
    )
