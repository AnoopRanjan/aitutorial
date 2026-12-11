"""Builders for Videos, 21-category Comparison, 18 Projects, 29 Future Techs, 100-hr Roadmap, Certs, Interview, Glossary, and Quizzes."""

from __future__ import annotations

from typing import Any

from .common import VERIFIED_DATE


def build_videos() -> list[dict[str, Any]]:
    raw = [
        # Step 1: Cloud & AI Foundations (Fresher Starting Point)
        (1, "Step 1: Cloud & AI Foundations", "vid-aws-q-dev", "Getting Started on AWS Just Got Easier", "AWS Developers", "aws", "Cloud Foundations", "beginner", "AWS Cloud & Developer Tools", "hKarVZxyH70", "Verified Official Watch Link", "Tutorial", "Start with cloud accounts, developer setup, and foundational AI infrastructure."),
        (1, "Step 1: Cloud & AI Foundations", "vid-gcp-gemini", "Introduction to Gemini on Vertex AI", "Google Cloud Tech", "gcp", "Generative AI", "beginner", "Vertex AI & Gemini", "YfiLUpNejpE", "Verified Official Watch Link", "Official Tutorial", "Learn how multimodal foundation models work through Vertex AI and Gemini."),
        (1, "Step 1: Cloud & AI Foundations", "vid-anthropic-prompting", "Prompting 101 | Code w/ Claude", "Anthropic", "ai_tools", "Generative AI", "beginner", "Anthropic Claude & Prompting", "ysPbXH0LpIE", "Verified Official Watch Link", "Official Workshop", "Master structured prompting, context framing, and reliable AI output formatting."),
        (1, "Step 1: Cloud & AI Foundations", "vid-nvidia-ai", "I AM AI | NVIDIA GTC Official Keynote Intro", "NVIDIA", "ai_tools", "AI Infrastructure", "beginner", "NVIDIA AI Architecture", "sxHFDKwJGGo", "Verified Official Watch Link", "Official Overview", "Understand GPU/accelerated computing foundations behind modern AI models."),
        # Step 2: AI Frontend & UI Creation
        (2, "Step 2: AI Frontend Creation", "vid-vercel-ship-v0", "ShipSF Workshops - V, from Scratch", "Vercel", "ai_tools", "AI Frontend", "beginner", "Vercel AI Frontend Workflows", "3sCfHalyUos", "2026-10-22", "Official Workshop", "Build and iterate responsive frontend UIs rapidly using AI-assisted workflows."),
        (2, "Step 2: AI Frontend Creation", "vid-playwright-ui-review", "Giving UI Reviews to Coding Agents - Playwright CLI", "Playwright", "ai_tools", "AI Frontend", "intermediate", "Playwright CLI + Coding Agents", "2YWPJjOa-2w", "2026-04-29", "Official Tutorial", "Give coding agents visual/DOM UI verification feedback when generating frontend pages."),
        # Step 3: AI Backend, APIs & RAG Data Creation
        (3, "Step 3: AI Backend & API Creation", "vid-gcp-cloudrun", "Deploy a Python App from Source Code Using Cloud Run", "Google Cloud Tech", "gcp", "AI Backend", "beginner", "Python Backend & Cloud Run", "5aOF-RIZS5c", "Verified Official Watch Link", "Step-by-Step Guide", "Package and deploy Python REST APIs serverlessly from source code."),
        (3, "Step 3: AI Backend & API Creation", "vid-openai-rbac", "How Sierra Built Role-Based Access Control in 2 Days with Codex", "OpenAI", "ai_tools", "AI Backend", "intermediate", "OpenAI Codex Backend & RBAC", "jMTZpXBFiaw", "2026-12-08", "Case Study", "See how coding agents accelerate secure backend RBAC and API engineering."),
        (3, "Step 3: AI Backend & API Creation", "vid-openai-tutorial", "Build Decision Workflows with OpenAI Decisions API", "OpenAI", "ai_tools", "Generative AI", "intermediate", "OpenAI API & Workflows", "8Goad9DKtM0", "2026-12-09", "Official Demo", "Integrate structured AI decision endpoints into backend application logic."),
        (3, "Step 3: AI Backend & API Creation", "vid-aws-bedrock", "Benchmarking Bedrock Knowledge Bases for Agents in Production", "Amazon Web Services", "aws", "Generative AI & RAG", "intermediate", "Amazon Bedrock & RAG", "FWoBgT2Jbzs", "2026-12-10", "Official Session", "Design, ground, and benchmark production RAG pipelines on AWS."),
        # Step 4: Agentic AI, MCP & Forward Deployed Engineering
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-azure-agent-harness", "AI Builder Series: What is an Agent Harness?", "Microsoft Developer", "azure", "Agentic AI", "intermediate", "Microsoft Agent Framework & Harness", "lfe2UYIaLuc", "2026-11-16", "Developer Series", "Understand how agent loops, tools, and execution harnesses turn LLMs into engineers."),
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-azure-mcp-tools", "Work IQ: SharePoint MCP Tools", "Microsoft Developer", "azure", "Agentic AI", "intermediate", "Model Context Protocol (MCP)", "9RN7lsKIbc0", "2026-11-06", "Official Demo", "Connect enterprise agents to external tools and documents via MCP."),
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-microsoft-reactor-fallback", "Build a 360° Business Agent with Microsoft Foundry and Microsoft IQ", "Microsoft Reactor", "azure", "Azure Architecture", "intermediate", "Microsoft Foundry & Agents", "W7z1RVE0GJQ", "2026-12-10", "Official Workshop", "Combine Foundry models and enterprise context into end-to-end business agents."),
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-azure-foundry", "New Agent 365 Controls for Microsoft Admins", "Microsoft Mechanics", "azure", "Agentic Governance", "intermediate", "Microsoft Foundry Governance", "8kmlNeW-MnE", "Verified Official Watch Link", "Official Demo", "Enforce enterprise permissions, admin controls, and governance over deployed agents."),
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-langchain-langgraph", "LangSmith Managed Agents: Build and Deploy Persistent Agents", "LangChain", "ai_tools", "Agentic AI", "intermediate", "LangChain, LangGraph & LangSmith", "-sltx43yKww", "2026-12-09", "Official Tutorial", "Build stateful, persistent multi-step agents with production tracing."),
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-langchain-coding-agent", "How to Build a Coding Agent with LangSmith Managed Agents", "LangChain", "ai_tools", "Agentic AI", "advanced", "Coding Agents & FDE Workflows", "iMHmJ11AUNA", "2026-12-07", "Official Tutorial", "Build autonomous coding agents capable of editing, testing, and verifying repositories."),
        (4, "Step 4: Agentic AI & MCP Engineering", "vid-huggingface-harness", "Don't Train the Model, Evolve the Harness", "Hugging Face", "ai_tools", "AI Models", "intermediate", "Hugging Face & Agent Harnesses", "yZS9o1nhwBw", "2026-12-07", "Official Talk", "Learn Forward Deployed Engineering patterns for iterating on tool harnesses rather than retraining weights."),
        # Step 5: SonarQube Code Smells, Compatibility, Playwright & AI Testing
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-sonarqube-beginners", "SonarQube Tutorial: Everything You Need to Know for Beginners", "Sonar", "ai_tools", "Code Quality & SonarQube", "beginner", "SonarQube (Code Smells, Bugs & Compatibility)", "GRVA4AiO7OM", "Verified Official Watch Link", "Full Beginner Course", "Detect code smells, maintainability debt, compatibility bugs, and security hotspots automatically."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-sonar-ai-gaps", "State of Code Developer Survey | AI Code Review Gaps", "Sonar", "ai_tools", "Code Quality & SonarQube", "intermediate", "SonarQube AI Code Verification", "cXMvKu3czwE", "2026-12-04", "Official Webinar", "Identify hidden code smells, regressions, and quality gaps introduced by AI coding assistants."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-sonar-claude-vortex", "From Context to Confidence: Claude Code and Sonar Vortex in the Agentic Loop", "Sonar", "ai_tools", "Code Quality & SonarQube", "advanced", "Sonar + Claude Code Automated Remediation", "9RWTDnIXwTY", "2026-12-09", "Official Session", "Pair Sonar code smell and compatibility analysis directly inside an AI coding agent loop."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-sonar-gitar-ci", "Hands-on Gitar: An AI Code Verification Agent for Your CI", "Sonar", "ai_tools", "Code Quality & CI/CD", "intermediate", "Sonar CI Verification Agent", "rEykM-IHDtg", "2026-12-10", "Official Demo", "Automate PR verification, code smell fixes, and quality gate checks in CI."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-playwright-beginners", "Playwright for Beginners: Install and Run Tests Using the CLI", "Playwright", "ai_tools", "AI Testing Automation", "beginner", "Playwright E2E Testing", "SLhz2KmBh2Q", "2025-08-26", "Beginner Course", "Install Playwright and write automated cross-browser compatibility and regression tests."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-playwright-healer", "How to Heal Failing Playwright Tests Automatically with the Healer Agent", "Playwright", "ai_tools", "AI Testing Automation", "intermediate", "Playwright AI Healer Agent", "PKZsdyAuuPc", "2025-10-28", "Official Lab", "Use Playwright testing agents to diagnose and self-heal brittle E2E test selectors."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-openai-codex-prs", "How Sierra Used Codex to Test 100+ Pull Requests", "OpenAI", "ai_tools", "AI Testing Automation", "intermediate", "OpenAI Codex Automated Testing", "xs5EmF0Wg_g", "2026-12-08", "Case Study", "Scale pull-request testing and automated regression verification across teams."),
        (5, "Step 5: SonarQube, Code Smells & Testing", "vid-langchain-evals", "LangChain Academy Course: Improving Agents with Evals", "LangChain", "ai_tools", "AI Testing & Evals", "intermediate", "Agent & LLM Quality Evals", "vajWLt7JWyc", "2026-12-03", "Academy Course", "Measure accuracy, regression safety, and tool reliability with structured eval suites."),
        # Step 6: CI/CD, Docker, Terraform IaC & Cloud Deployment
        (6, "Step 6: CI/CD, Docker, IaC & Deployment", "vid-github-actions", "Open Source Friday Special: How GitHub Secures Open Source", "GitHub", "ai_tools", "DevOps & CI/CD", "beginner", "GitHub Actions & Supply Chain Security", "2Y1eC1Tzp8I", "2026-12-05", "Official Session", "Automate CI workflows, dependency audits, and repository security checks on GitHub."),
        (6, "Step 6: CI/CD, Docker, IaC & Deployment", "vid-docker-course", "Docker Tutorial for Beginners (Containers, Dockerfiles & Compose)", "TechWorld with Nana (Docker Curriculum)", "ai_tools", "DevOps & CI/CD", "beginner", "Docker Containers", "3c-iBn73dDE", "Verified Watch Link", "Full Course (3h)", "Containerize Python backends, databases, and CI test runners consistently."),
        (6, "Step 6: CI/CD, Docker, IaC & Deployment", "vid-terraform", "Getting into Terraform, Part 11: Drift Detection & Day 2 Operations", "HashiCorp", "ai_tools", "Infrastructure as Code", "intermediate", "Terraform IaC", "WS1s7XSQuxE", "2026-07-22", "Official Tutorial", "Automate cloud infrastructure provisioning, drift checks, and safe IaC plans."),
        (6, "Step 6: CI/CD, Docker, IaC & Deployment", "vid-vercel-walkthrough", "Sandboxes 101: Give Your Coding Agent a Place to Run", "Vercel", "ai_tools", "Cloud Deployment", "intermediate", "Vercel Serverless & Sandboxes", "rYzMXu1e3SE", "2026-12-03", "Official Walkthrough", "Deploy web apps and isolated agent execution environments on Vercel."),
        (6, "Step 6: CI/CD, Docker, IaC & Deployment", "vid-aws-eks", "Why Can't I Connect to My Amazon EKS Cluster?", "AWS Developers", "aws", "Kubernetes", "intermediate", "Amazon EKS Networking", "9gB-4dtQiXU", "2026-12-10", "Troubleshooting Guide", "Debug Kubernetes networking, IAM access, and production cluster connectivity."),
        (6, "Step 6: CI/CD, Docker, IaC & Deployment", "vid-cncf-agents-k8s", "Running Stateful AI Agents on Kubernetes at Scale | KubeCon NA", "CNCF [Cloud Native Computing Foundation]", "ai_tools", "Cloud Native", "advanced", "Kubernetes & Stateful AI Agents", "nPK7Gxt--es", "2026-12-06", "KubeCon Session", "Operate resilient, autoscaling AI agent workloads on enterprise Kubernetes."),
        # Step 7: AI Observability & Production AIOps
        (7, "Step 7: AI Observability & Production AIOps", "vid-grafana-agent-obs", "Human Review for AI Agents: Catch What LLM Judges Miss with Agent Observability", "Grafana", "ai_tools", "AI Observability", "intermediate", "Grafana & OpenTelemetry Agent Observability", "TYL6oKhUDLY", "2026-12-09", "Official Session", "Monitor agent trajectories, catch silent failures, and combine OpenTelemetry with human review."),
        (7, "Step 7: AI Observability & Production AIOps", "vid-gcp-adk", "Physical AI in Action: Google Cloud, NVIDIA & SoftServe on Digital Twins", "Google Cloud Tech", "gcp", "Future Tech", "advanced", "Vertex AI, Digital Twins & Physical AI", "xiJwXwqiwaU", "2026-12-09", "Architecture Walkthrough", "Explore frontier digital twins, telemetry pipelines, and physical AI deployments."),
    ]
    return [
        {
            "id": vid_id,
            "step_number": step_num,
            "step_label": step_label,
            "title": title,
            "channel": channel,
            "provider": provider,
            "category": category,
            "difficulty": difficulty,
            "technology": technology,
            "youtube_id": yt_id,
            "youtube_url": f"https://www.youtube.com/watch?v={yt_id}",
            "official_url": f"https://www.youtube.com/watch?v={yt_id}",
            "publication_date": pub_date,
            "duration": duration,
            "learning_goal": goal,
            "verified_date": VERIFIED_DATE,
            "video_available": True,
        }
        for step_num, step_label, vid_id, title, channel, provider, category, difficulty, technology, yt_id, pub_date, duration, goal in raw
    ]


def build_comparison() -> list[dict[str, Any]]:
    rows = [
        ("Generative AI platforms", "Microsoft Foundry & Azure OpenAI", "Amazon Bedrock & SageMaker Unified Studio", "Vertex AI & Google AI Studio", "OpenAI Platform, Anthropic API, Dify", "Foundry emphasizes Entra/M365 integration & Responses API; Bedrock emphasizes multi-vendor model choice inside AWS IAM; Vertex AI unifies Gemini, Model Garden & BigQuery."),
        ("Foundation models", "Azure OpenAI (GPT/o-series), Phi, Partner Models", "Amazon Nova, Claude, Llama, Mistral on Bedrock", "Gemini 2.5, Imagen, Veo, Gemma, Partner Models", "OpenAI, Anthropic, Meta Llama, DeepSeek, Mistral", "Azure has exclusive managed OpenAI hosting; AWS provides Nova + deep Anthropic integration; GCP excels at native multimodal long-context Gemini."),
        ("AI agents", "Foundry Agent Service & Microsoft Agent Framework", "Bedrock AgentCore & Strands Agents SDK", "Vertex AI Agent Engine & ADK", "LangGraph, CrewAI, Pydantic AI, OpenAI Agents SDK", "All three clouds now pair open-source SDKs (MAF, Strands, ADK) with managed serverless agent runtimes; portable protocols (MCP/A2A) bridge frameworks."),
        ("Machine learning", "Azure Machine Learning", "Amazon SageMaker AI", "Vertex AI Training & Workbench", "MLflow, Weights & Biases, Hugging Face", "SageMaker offers granular HyperPod/training infra; Vertex AI integrates tightly with BigQuery/TPUs; Azure ML integrates with Fabric & Foundry."),
        ("Vector search", "Azure AI Search, Cosmos DB DiskANN, pgvector", "OpenSearch Serverless, Bedrock KBs, Aurora pgvector", "Vertex AI Vector Search, Vertex AI Search, AlloyDB ScaNN", "Pinecone, Qdrant, Weaviate, Milvus, ChromaDB", "Azure AI Search excels at hybrid BM25 + semantic reranking; GCP AlloyDB/Vector Search leverages ScaNN; dedicated vector DBs give multi-cloud portability."),
        ("API gateways", "Azure API Management (APIM)", "Amazon API Gateway", "Apigee & Cloud API Gateway", "Kong, Cloudflare AI Gateway, LiteLLM", "APIM and Apigee provide full enterprise portals and AI token policies; AWS API Gateway focuses on tight serverless Lambda/HTTP routing."),
        ("Serverless functions", "Azure Functions", "AWS Lambda", "Cloud Run functions", "Cloudflare Workers, Vercel Functions", "AWS Lambda leads event ecosystem breadth; GCP Cloud Run functions unify FaaS and container runtime; Azure Functions integrates deeply with Durable workflows."),
        ("Web application hosting", "Azure App Service & Static Web Apps", "AWS Amplify & Elastic Beanstalk", "Firebase App Hosting & App Engine", "Vercel, Netlify, Render, Railway", "Vercel/Netlify lead developer preview UX and edge SSR; cloud-native hosts shine when apps need deep VPC/private backend access."),
        ("Container platforms", "Azure Container Apps & ACI", "AWS Fargate (ECS) & App Runner", "Cloud Run", "Render, Railway, Fly.io", "Cloud Run supports scale-to-zero + GPUs with simple UX; Azure Container Apps integrates Dapr/KEDA; ECS/Fargate excels in deep AWS VPC setups."),
        ("Kubernetes", "Azure Kubernetes Service (AKS)", "Amazon EKS", "Google Kubernetes Engine (GKE)", "Upstream Kubernetes, Argo CD, Helm", "GKE Autopilot leads automated Kubernetes operations; AKS Automatic simplifies enterprise Azure onboarding; EKS gives maximum AWS ecosystem control."),
        ("SQL databases", "Azure SQL DB, Managed Instance, Azure PostgreSQL", "Amazon RDS & Amazon Aurora", "Cloud SQL, AlloyDB, Cloud Spanner", "Neon, Supabase (Postgres), PlanetScale", "Cloud Spanner offers global active-active ACID; Aurora separates compute/storage; AlloyDB boosts Postgres analytics/vector workloads."),
        ("NoSQL databases", "Azure Cosmos DB", "Amazon DynamoDB", "Firestore & Bigtable", "MongoDB Atlas, Redis", "Cosmos DB offers multi-API & tunable consistency models; DynamoDB excels at predictable single-digit-ms key-value scale; Firestore adds live client sync."),
        ("Object storage", "Azure Blob Storage & ADLS Gen2", "Amazon S3", "Cloud Storage", "Cloudflare R2, MinIO", "S3 defines the industry API standard with Lake Formation; ADLS Gen2 adds hierarchical POSIX directories; GCS provides uniform global bucket naming."),
        ("Messaging", "Azure Service Bus & Event Hubs", "Amazon SQS, SNS & MSK", "Pub/Sub & Cloud Tasks", "Apache Kafka, RabbitMQ, NATS", "Azure Service Bus provides rich FIFO/sessions/DLQ semantics; AWS splits queuing (SQS) and fanout (SNS); GCP Pub/Sub unifies global messaging."),
        ("Event-driven architecture", "Azure Event Grid & Logic Apps", "Amazon EventBridge & Step Functions", "Eventarc & Cloud Workflows", "Temporal, n8n, Apache Airflow", "Step Functions & Workflows handle JSON/YAML state orchestration; Temporal provides durable code-first execution surviving long human pauses."),
        ("CI/CD", "Azure Pipelines & GitHub Actions", "AWS CodePipeline & CodeBuild", "Cloud Build & Cloud Deploy", "GitHub Actions, GitLab CI, Argo CD", "GitHub Actions dominates cross-cloud OIDC CI; Cloud Deploy & Argo CD specialize in progressive Canary/GitOps delivery."),
        ("Monitoring", "Azure Monitor, Application Insights & Log Analytics", "Amazon CloudWatch & AWS X-Ray", "Cloud Monitoring, Logging, Trace & Profiler", "OpenTelemetry, Grafana, Datadog, Langfuse", "Cloud-native tools integrate billing/infra alarms out of the box; OpenTelemetry + Langfuse prevent lock-in and add LLM trace evaluations."),
        ("Identity management", "Microsoft Entra ID", "AWS IAM & Amazon Cognito", "Cloud IAM & Firebase Auth", "Auth0, Okta, Keycloak", "Entra ID unifies workforce SSO and Azure Managed Identities; AWS distinguishes infra IAM from app-user Cognito; GCP binds IAM cleanly across org folders."),
        ("Secrets management", "Azure Key Vault", "AWS Secrets Manager & SSM Parameter Store", "Secret Manager", "HashiCorp Vault, Doppler", "All three support KMS encryption and IAM/Managed Identity injection; Key Vault also bundles TLS certificates and HSM keys."),
        ("Security", "Defender for Cloud, Sentinel, Azure WAF", "Security Hub, GuardDuty, AWS WAF", "Security Command Center & Cloud Armor", "Snyk, Trivy, CodeQL, Garak, Promptfoo", "Cloud CNAPPs secure infrastructure posture and runtime threats; AppSec/AI tools (CodeQL, Trivy, Garak) secure source code and LLM prompts in CI."),
        ("Infrastructure automation", "Bicep, ARM & Terraform on Azure", "AWS CloudFormation, AWS CDK & Terraform", "Infrastructure Manager & Terraform", "Terraform, OpenTofu, Pulumi, Ansible", "Bicep and CDK/CloudFormation optimize single-cloud native velocity; Terraform/OpenTofu/Pulumi standardize multi-cloud infrastructure state."),
    ]
    return [
        {
            "category": cat,
            "azure": az,
            "aws": aws,
            "gcp": gcp,
            "independent": ind,
            "key_differences": diff,
        }
        for cat, az, aws, gcp, ind, diff in rows
    ]


def build_projects() -> list[dict[str, Any]]:
    raw = [
        (1, "AI-Generated Full-Stack Python Web Application", ["Azure", "AWS", "GCP"], "beginner", ["Python 3.12", "Flask", "HTML5/CSS3", "GitHub Copilot", "Pytest"], "Scaffold and ship a responsive Flask educational portal using AI spec-driven workflows, Pytest, and Vercel serverless routing."),
        (2, "Azure-Based Enterprise RAG Chatbot", ["Azure"], "intermediate", ["Microsoft Foundry", "Azure OpenAI", "Azure AI Search", "Azure AI Content Safety", "Entra ID"], "Build a security-trimmed corporate knowledge assistant indexing SharePoint/Blob PDFs with hybrid vector + semantic search."),
        (3, "Amazon Bedrock Customer Support Assistant", ["AWS"], "intermediate", ["Amazon Bedrock", "Amazon Nova", "Bedrock Knowledge Bases", "Bedrock Guardrails", "AWS Lambda"], "Create an automated support triage bot grounding replies in S3 product manuals with PII masking and Lambda ticket lookups."),
        (4, "Google Gemini and Vertex AI Intelligent Assistant", ["GCP"], "intermediate", ["Vertex AI", "Gemini API", "Vertex AI Search", "Cloud Run", "Cloud IAM"], "Deploy a multimodal Gemini assistant on serverless Cloud Run processing user queries, PDFs, and structured JSON actions."),
        (5, "Multi-Cloud AI Chatbot", ["Azure", "AWS", "GCP"], "advanced", ["Azure OpenAI", "Amazon Bedrock", "Vertex AI", "OpenTelemetry", "Terraform"], "Architect a provider-agnostic Python chat gateway routing between Azure, AWS, and GCP with automatic health-based failover."),
        (6, "AI-Powered Document Processing Application", ["Azure", "AWS", "GCP"], "intermediate", ["Azure AI Document Intelligence", "Amazon Textract", "Document AI", "Python", "PostgreSQL"], "Automate invoice and contract extraction pipelines turning scanned PDFs into validated relational database records."),
        (7, "Agentic AI Software Development Workflow", ["GCP", "Azure"], "advanced", ["LangGraph", "MCP", "GitHub Actions", "Pytest", "Claude Code"], "Orchestrate a multi-step coding workflow (Spec -> Code -> Pytest -> Review) with mandatory human PR approval."),
        (8, "AI-Generated CI/CD Pipeline", ["Azure", "AWS"], "intermediate", ["GitHub Actions", "Ruff", "Pytest", "pip-audit", "Vercel"], "Design an automated GitHub Actions pipeline with linting, JSON validation, vulnerability scanning, and PR preview deployments."),
        (9, "Automated Cloud Infrastructure Using Terraform", ["AWS", "Azure", "GCP"], "intermediate", ["Terraform", "OpenTofu", "OIDC", "S3 / Blob / GCS"], "Provision encrypted storage, private networks, and serverless compute reproducibly using modular Terraform with manual plan gates."),
        (10, "AI-Powered Application Modernization", ["Azure", "AWS"], "advanced", ["Amazon Q Developer", "GitHub Copilot", "Docker", "PostgreSQL"], "Refactor a legacy monolithic service into containerized Python/REST microservices with automated regression tests."),
        (11, "Intelligent DevOps Incident Management", ["Azure", "GCP"], "advanced", ["OpenTelemetry", "Azure Monitor", "Gemini Cloud Assist", "PagerDuty / Runbooks"], "Correlate production 5xx spikes, trace IDs, and recent commits to draft root-cause briefs and human-approved rollback plans."),
        (12, "AI-Based Code Review and Security Scanning", ["Azure", "AWS"], "intermediate", ["GitHub CodeQL", "Trivy", "Snyk", "Garak", "Promptfoo"], "Combine SAST, dependency audits, container scanning, and LLM prompt red-teaming on every pull request."),
        (13, "Autonomous Testing Using Playwright", ["Azure", "GCP"], "intermediate", ["Playwright", "Pytest", "GitHub Actions"], "Verify responsive UI layouts, theme toggles, global search, and quiz scoring end-to-end in headless Chromium."),
        (14, "MCP-Enabled Enterprise AI Assistant", ["AWS", "Azure"], "advanced", ["Model Context Protocol (MCP)", "Pydantic AI", "PostgreSQL"], "Expose read-only enterprise analytics and ticketing APIs via a standardized MCP server consumed safely by multiple AI clients."),
        (15, "Multi-Agent Application Development Team", ["GCP", "AWS"], "advanced", ["Microsoft Agent Framework", "Google ADK", "CrewAI", "A2A"], "Coordinate Architect, Developer, QA, and Security Reviewer agents collaborating via structured artifacts and human checkpoints."),
        (16, "Python Web Application Deployment on Vercel", ["GCP", "Azure"], "beginner", ["Python 3.12", "Flask", "Vercel", "vercel.json"], "Package a stateless Flask + Jinja2 application using `api/index.py` and `vercel.json` rewrites for zero-config preview deploys."),
        (17, ".NET Enterprise Application Modernization with AI", ["Azure"], "advanced", ["C# / .NET 8", "Semantic Kernel", "Azure App Service", "Azure SQL"], "Upgrade legacy .NET Framework APIs to .NET 8 with Entra ID authentication and Semantic Kernel AI summarization."),
        (18, "Enterprise AI Architecture with Human-in-the-Loop Approvals", ["Azure", "AWS", "GCP"], "advanced", ["LangGraph", "AWS Step Functions", "Azure Logic Apps", "Temporal"], "Implement durable pause-and-resume approval workflows guarding destructive database changes, IAM updates, and production releases."),
    ]

    projects: list[dict[str, Any]] = []
    for num, title, clouds, diff, stack, summary in raw:
        pid = f"project-{num:02d}"
        primary_cloud = clouds[0].lower()
        docs_map = {
            "azure": "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/",
            "aws": "https://docs.aws.amazon.com/solutions/",
            "gcp": "https://cloud.google.com/architecture/ai-ml",
        }
        projects.append(
            {
                "id": pid,
                "number": num,
                "title": title,
                "clouds": clouds,
                "difficulty": diff,
                "stack": stack,
                "summary": summary,
                "prerequisites": [
                    f"Python 3.12+ and Git installed locally",
                    f"Familiarity with {', '.join(stack[:3])}",
                    "Sandbox or free-tier cloud credentials (optional for local mock runs)",
                ],
                "architecture_diagram": (
                    "flowchart LR\n"
                    '  User["Developer / End User"] --> Edge["HTTPS Edge & Auth"]\n'
                    f'  Edge --> App["{stack[0]} + {stack[1]}"]\n'
                    '  App --> Gate{"Human Approval Gate"}\n'
                    '  Gate --> Obs["Telemetry & Audit Logs"]'
                ),
                "implementation_steps": [
                    f"Create a clean Git repository branch and define requirements + architecture diagram for {title}.",
                    f"Configure core components ({', '.join(stack[:3])}) using environment variables and least-privilege identity.",
                    "Write automated Pytest/Playwright verification checks and run security scans (`pip-audit`, lint).",
                    "Deploy to a staging/preview environment and enforce human sign-off before production promotion.",
                ],
                "code_example": (
                    f"# Reference starter for Project {num}: {title}\n"
                    "def execute_stage(payload: dict, human_approved: bool = False) -> dict:\n"
                    "    if payload.get('requires_approval') and not human_approved:\n"
                    "        return {'status': 'pending_human_approval'}\n"
                    f"    return {{'project': '{title}', 'status': 'verified'}}"
                ),
                "deployment_instructions": "Validate locally with `pytest`, preview on Vercel or cloud staging via PR workflow, and promote only after automated checks and human review pass.",
                "cost_considerations": "Use serverless scale-to-zero tiers, prompt caching, and small/flash models for routing; set monthly cloud budget alerts before enabling production traffic.",
                "official_resource_url": docs_map.get(primary_cloud, "https://learn.microsoft.com/"),
            }
        )
    return projects


def build_future_technologies() -> list[dict[str, Any]]:
    items = [
        ("Agentic AI", "AI Agents", "ga", "Generally Available", "Goal-directed LLM systems capable of multi-step planning, tool use, and memory persistence.", "Already powering customer support, coding assistants, and enterprise workflow automation."),
        ("Autonomous coding agents", "AI Engineering", "ga", "Generally Available", "Agents that inspect repositories, edit multiple files, execute tests, and submit pull requests.", "Accelerating feature delivery and migrations while requiring strict human code review."),
        ("Multi-agent orchestration", "AI Agents", "ga", "Generally Available", "Coordinating specialized planner, coder, researcher, and verifier agents under shared state.", "Enables modular separation of concerns with deterministic workflow guardrails."),
        ("AI-native software development", "Methodology", "preview", "Public Preview", "Engineering workflows designed around AI-first specs, automated test harnesses, and continuous agent collaboration.", "Reshaping team structures toward smaller product pods with higher architectural review rigor."),
        ("Spec-driven development", "Methodology", "ga", "Generally Available", "Treating structured requirements, PRDs, and OpenAPI contracts as executable truth consumed by coding agents.", "Dramatically reduces prompt ambiguity and drift across large codebases."),
        ("AI-assisted architecture", "Architecture", "ga", "Generally Available", "Using cloud assistants and frontier models to draft ADRs, threat models, and Mermaid/C4 diagrams.", "Speeds architectural exploration while keeping lead architects accountable for trade-offs."),
        ("Model Context Protocol", "Protocols", "ga", "Generally Available", "Open standard enabling uniform, permissioned connections between AI hosts and external tools/data.", "Becoming the de facto enterprise adapter layer across IDEs and agent runtimes."),
        ("Agent-to-Agent communication", "Protocols", "preview", "Public Preview", "Interoperability standards (such as A2A) allowing cross-vendor agents to discover capabilities and delegate tasks.", "Enables cross-department and multi-vendor agent collaboration without brittle custom glue."),
        ("Context engineering", "AI Engineering", "ga", "Generally Available", "Systematic design of memory, retrieval, tool definitions, and dynamic context windows rather than static prompts alone.", "Often yields greater reliability gains than switching base foundation models."),
        ("Retrieval-Augmented Generation", "Knowledge AI", "ga", "Generally Available", "Grounding LLM generations in retrieved, permission-trimmed organizational documents with citations.", "Standard baseline for enterprise factual accuracy and auditability."),
        ("GraphRAG", "Knowledge AI", "ga", "Generally Available", "Combining vector search with knowledge graphs to answer multi-hop, global thematic queries across connected entities.", "Valuable for complex compliance, supply chain, and investigative datasets."),
        ("Multimodal AI", "Models", "ga", "Generally Available", "Single models natively processing and generating text, images, audio, and video streams.", "Unlocks automated UI inspection, document layout understanding, and voice agents."),
        ("Small Language Models", "Models", "ga", "Generally Available", "Compact 1B–14B models (Phi, Gemma, Llama) tuned for low-latency, low-cost specialized tasks.", "Reduces inference costs by 5–20x when paired with smart routing."),
        ("Edge AI", "Infrastructure", "ga", "Generally Available", "Running quantized ML/SLM inference in retail stores, factories, telecom PoPs, and IoT gateways.", "Solves strict latency, bandwidth, and intermittent-connectivity requirements."),
        ("On-device AI", "Infrastructure", "ga", "Generally Available", "Executing models directly on laptop NPUs and mobile silicon for zero-cloud-cost privacy.", "Expanding local developer assistants (Ollama/LM Studio) and privacy-preserving mobile UX."),
        ("AI model routing", "AI Operations", "ga", "Generally Available", "Dynamically sending simple queries to fast/cheap SLMs and complex tasks to frontier reasoning models.", "Core FinOps lever balancing quality SLAs against token spend."),
        ("AI gateways", "AI Operations", "ga", "Generally Available", "Centralized proxy layer enforcing auth, token quotas, semantic caching, PII redaction, and multi-provider fallback.", "Essential enterprise control point before scaling GenAI across business units."),
        ("LLMOps", "Operations", "ga", "Generally Available", "Lifecycle practices for prompt versioning, evaluation datasets, safety guardrails, and trace observability.", "Brings software CI/CD discipline to non-deterministic model outputs."),
        ("AgentOps", "Operations", "preview", "Public Preview", "Operational discipline tracking agent trajectories, tool reliability, loop budgets, and human approval rates.", "Emerging rapidly alongside managed agent runtimes like AgentCore and Agent Engine."),
        ("MLOps", "Operations", "ga", "Generally Available", "Mature engineering practices for dataset lineage, reproducible training, model registries, and drift monitoring.", "Remains foundational for custom predictive ML and fine-tuned domain models."),
        ("AI FinOps", "Governance", "ga", "Generally Available", "Measuring, attributing, and optimizing GPU/TPU, PTU, and per-token AI spend across teams.", "Prevents runaway cloud bills when autonomous agent loops scale."),
        ("AI governance", "Governance", "ga", "Generally Available", "Policies, model inventories, risk assessments, and compliance controls (EU AI Act, NIST AI RMF).", "Mandatory for regulated industries deploying customer-facing or HR/credit AI."),
        ("Responsible AI", "Governance", "ga", "Generally Available", "Practices ensuring fairness, transparency, content safety, privacy, and human accountability.", "Embedded directly into cloud content safety filters and evaluation pipelines."),
        ("AI cybersecurity", "Security", "ga", "Generally Available", "Dual discipline of securing AI apps (prompt injection, data poisoning) and using AI for threat detection.", "Critical as attackers automate exploit discovery and social engineering."),
        ("AI-powered platform engineering", "Platform", "preview", "Public Preview", "Internal developer portals augmented by AI agents generating golden-path IaC templates and self-service runbooks.", "Lowers cognitive load on product teams while preserving platform compliance."),
        ("Self-healing infrastructure", "Operations", "experimental", "Experimental Research", "Closed-loop AIOps systems detecting anomalies and executing automated remediation within strict blast-radius guardrails.", "Adoption requires proven rollback safety; high-risk actions still require human sign-off."),
        ("Digital twins", "Simulation", "ga", "Generally Available", "Real-time virtual replicas of physical factories, supply chains, or cloud topologies fed by telemetry.", "Pairing with GenAI allows natural-language 'what-if' scenario simulation."),
        ("Physical AI", "Frontier", "experimental", "Experimental Research", "Embodied foundation models controlling robotics, autonomous logistics, and industrial manipulation.", "Active research and pilot deployments in warehousing and manufacturing; high safety barriers."),
        ("Forward Deployed Engineering", "Engineering Role", "ga", "Generally Available", "Embeds hybrid AI/cloud solution engineers directly alongside enterprise users to ship tailored production systems rapidly.", "Bridges the gap between general model capabilities and messy enterprise workflows."),
    ]
    return [
        {
            "id": f"future-{i:02d}",
            "name": name,
            "category": cat,
            "maturity_code": mcode,
            "maturity": mlabel,
            "summary": summary,
            "enterprise_impact": impact,
        }
        for i, (name, cat, mcode, mlabel, summary, impact) in enumerate(items, start=1)
    ]


def build_roadmap() -> dict[str, Any]:
    tracks = [
        ("track-01", 1, "Cloud Fundamentals (Fresher Foundation)", 5, "beginner", "azure", "Start from zero: master cloud regions, IAM, networking, Git, and AI fundamentals to prepare for Forward Deployed Engineering.", ["Cloud service models (IaaS, PaaS, Serverless)", "Identity, VPC/VNet basics, and budget alerts", "Prompting 101 & Git fundamentals"], "Cloud Fundamentals Readiness Quiz", "/comparison", "/videos?step=1"),
        ("track-02", 2, "AI and Generative AI Fundamentals", 10, "beginner", "ai_tools", "Understand tokens, embeddings, context engineering, multimodal models, and responsible AI guardrails.", ["LLM mechanics and structured JSON outputs", "Multimodal APIs (Vision, Speech, Document AI)", "Responsible AI & content safety filters"], "GenAI Concepts Assessment", "/topics/generative-ai-and-rag", "/videos?step=1"),
        ("track-03", 3, "AI-Powered Frontend Creation", 10, "beginner", "ai_tools", "Automate responsive HTML5/CSS3/ES6+ and React UI generation from prompts and Figma specs with Playwright UI reviews.", ["Prompting Vercel v0, Figma Make, and Lovable", "Responsive CSS Grid/Flexbox, light/dark themes & localStorage", "Automated UI review with Playwright CLI & XSS prevention"], "Build a Responsive Light-Theme Dashboard", "/topics/ai-frontend-development", "/videos?step=2"),
        ("track-04", 4, "AI Python Backend & REST API Creation", 10, "intermediate", "ai_tools", "Use AI coding agents (Copilot, Claude Code, Codex) to build stateless Python Flask/FastAPI backends and RBAC endpoints.", ["Flask blueprints, REST contracts, and clean service layers", "Query/JSON validation, RBAC, and safe HTTP status codes", "Serverless Python packaging for Vercel & Cloud Run"], "Build & Test a Stateless Flask API", "/topics/ai-backend-development", "/videos?step=3"),
        ("track-05", 5, "Database, Vector & API Integration", 5, "intermediate", "gcp", "Automate SQL, NoSQL, caching, and pgvector schemas while enforcing human DBA approval gates on migrations.", ["PostgreSQL + pgvector vs Cosmos DB / DynamoDB", "API Gateway throttling and OpenAPI contracts", "Reversible schema migrations with human sign-off"], "Design a Multi-Tenant RAG Schema", "/topics/database-automation", "/videos?step=3"),
        ("track-06", 6, "Azure AI Architecture", 10, "intermediate", "azure", "Architect enterprise AI solutions using Microsoft Foundry, Azure OpenAI, AI Search, Fabric, and Entra ID.", ["Foundry Agent Service & Microsoft Agent Framework", "Private Link + Managed Identity zero-trust RAG", "Synapse-to-Fabric & Managed Redis migrations"], "Azure AI Architecture Quiz", "/azure", "/videos?step=4"),
        ("track-07", 7, "AWS AI Architecture", 10, "intermediate", "aws", "Build scalable AI backends with Amazon Bedrock, AgentCore, Nova, Strands SDK, Lambda, and CDK.", ["Bedrock Converse API, Knowledge Bases & Guardrails", "Strands Agents SDK + Bedrock AgentCore Runtime", "Step Functions human-approval workflows"], "AWS AI Architecture Quiz", "/aws", "/videos?step=3"),
        ("track-08", 8, "Google Cloud AI Architecture", 10, "intermediate", "gcp", "Deploy multimodal Gemini apps and multi-agent systems with Vertex AI, ADK, Agent Engine, and Cloud Run.", ["Gemini API & Vertex AI Search grounding", "Google ADK & Vertex AI Agent Engine", "Serverless containers on Cloud Run + BigQuery"], "Google Cloud AI Architecture Quiz", "/gcp", "/videos?step=1"),
        ("track-09", 9, "Agentic AI, RAG & Forward Deployed Engineering", 10, "advanced", "ai_tools", "Master hybrid RAG, LangGraph, MCP tool servers, coding agent harnesses, and Forward Deployed Engineer delivery patterns.", ["Hybrid retrieval + semantic reranking + evals", "Stateful coding agents with HITL interrupts", "MCP tool servers & evolving agent harnesses"], "RAG & Agentic Architecture Quiz", "/topics/agentic-ai", "/videos?step=4"),
        ("track-10", 10, "SonarQube Code Smells, Compatibility Testing & CI/CD", 10, "intermediate", "ai_tools", "Run automated SonarQube code smell & compatibility gates, AI-assisted refactoring, Playwright E2E, Pytest, Trivy, and GitHub Actions CI/CD.", ["SonarQube static analysis: code smells, cognitive complexity & cross-version compatibility", "AI-assisted code smell cleanup (Sonar + Claude Code / Gitar) with human PR review", "Playwright CLI & Healer Agent + Pytest + CodeQL + pip-audit in GitHub Actions"], "SonarQube + Playwright + CI/CD Lab", "/topics/ai-testing-automation", "/videos?step=5"),
        ("track-11", 11, "Enterprise Deployment, Observability & AIOps", 10, "advanced", "ai_tools", "Ship full applications from frontend to backend to Vercel/Cloud, monitor with OpenTelemetry/Grafana, and practice Forward Deployed Engineering.", ["Vercel Edge + Python serverless production deploys", "OpenTelemetry, Grafana & LangSmith agent observability", "Multi-cloud portability & human-gated AIOps rollbacks"], "Capstone End-to-End FDE Production Review", "/projects", "/videos?step=6"),
    ]
    total = sum(t[3] for t in tracks)
    return {
        "total_hours": total,
        "tracks": [
            {
                "id": tid,
                "order": order,
                "title": title,
                "hours": hrs,
                "difficulty": diff,
                "accent": accent,
                "description": desc,
                "outcomes": outcomes,
                "assessment": assess,
                "link": link,
                "video_step_url": vid_url,
            }
            for tid, order, title, hrs, diff, accent, desc, outcomes, assess, link, vid_url in tracks
        ],
    }


def build_certifications() -> list[dict[str, Any]]:
    return [
        {
            "id": "cert-azure-ai-901",
            "provider": "azure",
            "provider_label": "Microsoft Azure",
            "code": "AI-901",
            "name": "Microsoft Certified: Azure AI Fundamentals",
            "level": "Foundational",
            "status_code": "ga",
            "status": "Current (Updated from AI-900)",
            "description": "Validates foundational knowledge of AI workloads, generative AI, Microsoft Foundry concepts, computer vision, and NLP on Azure.",
            "prerequisites": "No formal prerequisites; ideal starting point for developers, managers, and IT freshers.",
            "domains": ["AI workloads & Responsible AI", "Generative AI & Microsoft Foundry fundamentals", "Computer vision, NLP & Document Intelligence"],
            "official_url": "https://learn.microsoft.com/en-us/credentials/",
        },
        {
            "id": "cert-azure-ai-103",
            "provider": "azure",
            "provider_label": "Microsoft Azure",
            "code": "AI-103",
            "name": "Microsoft Certified: Azure AI Apps and Agents Developer Associate",
            "level": "Associate",
            "status_code": "ga",
            "status": "Current (Replaced Retired AI-102)",
            "description": "Tests production skills building generative AI applications, RAG pipelines, content safety, and agentic workflows on Microsoft Foundry.",
            "prerequisites": "Proficiency in Python or C# and REST APIs; replaces the legacy AI-102 Azure AI Engineer Associate exam.",
            "domains": ["Plan & govern Microsoft Foundry solutions", "Implement generative AI & RAG with Azure AI Search", "Build & deploy AI agents and multimodal pipelines"],
            "official_url": "https://learn.microsoft.com/en-us/credentials/",
        },
        {
            "id": "cert-azure-az-305",
            "provider": "azure",
            "provider_label": "Microsoft Azure",
            "code": "AZ-305",
            "name": "Microsoft Certified: Azure Solutions Architect Expert",
            "level": "Expert",
            "status_code": "ga",
            "status": "Active",
            "description": "Validates enterprise architecture design for identity, governance, data storage, business continuity, and scalable Azure infrastructure.",
            "prerequisites": "Requires active AZ-104 (Microsoft Certified: Azure Administrator Associate) alongside passing AZ-305.",
            "domains": ["Design identity, governance & monitoring", "Design data storage & Fabric/SQL architectures", "Design infrastructure, networking & BCDR"],
            "official_url": "https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/",
        },
        {
            "id": "cert-aws-aif-c01",
            "provider": "aws",
            "provider_label": "Amazon AWS",
            "code": "AIF-C01",
            "name": "AWS Certified AI Practitioner",
            "level": "Foundational",
            "status_code": "ga",
            "status": "Active",
            "description": "Validates practical understanding of AI/ML fundamentals, Amazon Bedrock, foundation model trade-offs, and responsible AI security.",
            "prerequisites": "Recommended general familiarity with AWS Cloud concepts.",
            "domains": ["Fundamentals of AI & ML", "Generative AI & Amazon Bedrock applications", "Security, compliance & governance for AI"],
            "official_url": "https://aws.amazon.com/certification/certified-ai-practitioner/",
        },
        {
            "id": "cert-aws-mla-c02",
            "provider": "aws",
            "provider_label": "Amazon AWS",
            "code": "MLA-C02",
            "name": "AWS Certified Machine Learning Engineer – Associate",
            "level": "Associate",
            "status_code": "ga",
            "status": "Current (Legacy MLS-C01 Retired)",
            "description": "Assesses hands-on engineering of data preparation, SageMaker AI training, Bedrock generative pipelines, and MLOps monitoring.",
            "prerequisites": "Hands-on AWS ML/Python experience; note that the older ML Specialty (MLS-C01) exam has been retired.",
            "domains": ["Data preparation for ML & RAG", "Model development, Bedrock & SageMaker tuning", "Deployment, orchestration & MLOps security"],
            "official_url": "https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/",
        },
        {
            "id": "cert-aws-saa-c03",
            "provider": "aws",
            "provider_label": "Amazon AWS",
            "code": "SAA-C03",
            "name": "AWS Certified Solutions Architect – Associate",
            "level": "Associate",
            "status_code": "ga",
            "status": "Active (Professional path: SAP-C03)",
            "description": "Core credential validating resilient, secure, high-performing, and cost-optimized distributed system design on AWS.",
            "prerequisites": "1+ year of hands-on AWS architecture experience recommended; leads into SAP-C03 Solutions Architect – Professional.",
            "domains": ["Design secure architectures", "Design resilient architectures", "Design high-performing & cost-optimized systems"],
            "official_url": "https://aws.amazon.com/certification/certified-solutions-architect-associate/",
        },
        {
            "id": "cert-gcp-genai-leader",
            "provider": "gcp",
            "provider_label": "Google Cloud",
            "code": "GenAI Leader",
            "name": "Google Cloud Generative AI Leader",
            "level": "Foundational",
            "status_code": "ga",
            "status": "Active",
            "description": "Foundational certification focused on GenAI strategy, Gemini/Vertex AI capabilities, prompt techniques, and enterprise governance.",
            "prerequisites": "No coding prerequisites; suited for technical leads, architects, and engineering managers.",
            "domains": ["Fundamentals of generative AI", "Google Cloud GenAI offerings", "Responsible AI & business value implementation"],
            "official_url": "https://cloud.google.com/learn/certification",
        },
        {
            "id": "cert-gcp-pca",
            "provider": "gcp",
            "provider_label": "Google Cloud",
            "code": "PCA",
            "name": "Google Cloud Certified Professional Cloud Architect",
            "level": "Professional",
            "status_code": "ga",
            "status": "Active",
            "description": "Validates ability to design, secure, scale, and operate enterprise Google Cloud architectures across GKE, Cloud Run, BigQuery, and VPCs.",
            "prerequisites": "3+ years industry experience including 1+ year designing solutions on Google Cloud.",
            "domains": ["Designing & planning cloud solution architecture", "Managing & provisioning cloud infrastructure", "Security, compliance & operational reliability"],
            "official_url": "https://cloud.google.com/learn/certification/cloud-architect",
        },
        {
            "id": "cert-gcp-pml",
            "provider": "gcp",
            "provider_label": "Google Cloud",
            "code": "PMLE",
            "name": "Google Cloud Certified Professional Machine Learning Engineer",
            "level": "Professional",
            "status_code": "ga",
            "status": "Active",
            "description": "Tests end-to-end MLOps and GenAI engineering using Vertex AI, Model Garden, Agent Builder, BigQuery ML, and feature pipelines.",
            "prerequisites": "Hands-on experience building and serving ML/GenAI systems on Google Cloud.",
            "domains": ["Architecting low-code & custom AI solutions", "Training, tuning & serving Vertex AI models", "Automating MLOps & GenAI evaluation pipelines"],
            "official_url": "https://cloud.google.com/learn/certification/machine-learning-engineer",
        },
    ]


def build_interview_questions() -> list[dict[str, Any]]:
    return [
        {
            "id": "iq-01",
            "provider": "azure",
            "provider_label": "Microsoft Azure",
            "topic": "RAG & Zero-Trust Networking",
            "difficulty": "advanced",
            "question": "How do you architect an enterprise RAG chatbot on Azure so zero traffic traverses the public internet and users only see documents they are permitted to read?",
            "answer": "Place Azure OpenAI, Azure AI Search, Blob Storage, and Container Apps inside an Azure Virtual Network using Azure Private Link endpoints. Authenticate services via Entra ID Managed Identities (zero API keys in code), enable document-level security trimming in Azure AI Search using Entra ID group/user OID filters, and attach Azure AI Content Safety prompt shields.",
        },
        {
            "id": "iq-02",
            "provider": "azure",
            "provider_label": "Microsoft Azure",
            "topic": "Service Modernization",
            "difficulty": "intermediate",
            "question": "A client plans a new analytics + caching architecture on Azure and asks about Azure Synapse Analytics and Azure Cache for Redis. What should you advise?",
            "answer": "Recommend Microsoft Fabric for new analytics investments (as Synapse Data Explorer and Synapse Link for Cosmos DB are retired/deprecated in favor of Fabric, though existing Synapse workloads remain supported) and recommend Azure Managed Redis (built on Redis Enterprise) because legacy Azure Cache for Redis tiers have announced retirement timelines (2027–2028).",
        },
        {
            "id": "iq-03",
            "provider": "aws",
            "provider_label": "Amazon AWS",
            "topic": "Agentic Runtime",
            "difficulty": "advanced",
            "question": "How do Strands Agents SDK and Amazon Bedrock AgentCore complement each other in production AWS architectures?",
            "answer": "Strands Agents SDK provides the open-source code-first agent loop, tool decorators, and MCP integration (paired with models like Amazon Nova or Claude in Bedrock). Bedrock AgentCore supplies the managed serverless production runtime: isolated session microVMs, persistent memory, MCP gateway wrapping Lambda/APIs, Cognito identity isolation, and OpenTelemetry observability.",
        },
        {
            "id": "iq-04",
            "provider": "aws",
            "provider_label": "Amazon AWS",
            "topic": "Safety & Guardrails",
            "difficulty": "intermediate",
            "question": "Why should enterprises use Amazon Bedrock Guardrails in addition to system prompt instructions?",
            "answer": "System prompts alone can be bypassed by adversarial inputs or indirect prompt injection in retrieved documents. Bedrock Guardrails enforces independent policy checks for denied topics, PII redaction, harmful content, and contextual groundedness checks before responses reach end users.",
        },
        {
            "id": "iq-05",
            "provider": "gcp",
            "provider_label": "Google Cloud",
            "topic": "Agent Deployment",
            "difficulty": "intermediate",
            "question": "When deploying a Google ADK agent, how do you choose between Vertex AI Agent Engine and Cloud Run?",
            "answer": "Choose Vertex AI Agent Engine when you want turnkey managed session state, memory banks, built-in agent evaluation, and telemetry out of the box. Choose Cloud Run when you want full control over custom HTTP/WebSocket middleware, bespoke container dependencies, or side-by-side web UI hosting with scale-to-zero serverless billing.",
        },
        {
            "id": "iq-06",
            "provider": "gcp",
            "provider_label": "Google Cloud",
            "topic": "Data + AI Integration",
            "difficulty": "intermediate",
            "question": "How does AlloyDB differ from standard Cloud SQL PostgreSQL for AI applications?",
            "answer": "AlloyDB is Google-engineered PostgreSQL with disaggregated storage, a built-in columnar engine for fast hybrid analytical queries, ScaNN-accelerated vector indexing for high-recall RAG retrieval, and native Vertex AI SQL integration.",
        },
        {
            "id": "iq-07",
            "provider": "ai_tools",
            "provider_label": "Architecture & AI",
            "topic": "Protocols (MCP vs A2A)",
            "difficulty": "intermediate",
            "question": "What is the difference between Model Context Protocol (MCP) and Agent-to-Agent Protocol (A2A)?",
            "answer": "MCP standardizes vertical integration between an AI agent/host and external tools, databases, or resources ('USB-C for AI tools'). A2A standardizes horizontal collaboration between independent autonomous agents—allowing them to publish Agent Cards, negotiate capabilities, and exchange asynchronous tasks across frameworks.",
        },
        {
            "id": "iq-08",
            "provider": "ai_tools",
            "provider_label": "Architecture & AI",
            "topic": "SDLC Governance",
            "difficulty": "beginner",
            "question": "Which stages of an AI-automated SDLC must retain mandatory human-in-the-loop (HITL) approval gates?",
            "answer": "Human approval must remain mandatory for solution architecture trust boundaries, destructive database schema migrations, authentication/authorization and IAM changes, security vulnerability waivers, IaC plans that modify/destroy stateful infrastructure, production deployments, and AI-proposed incident rollbacks.",
        },
        {
            "id": "iq-09",
            "provider": "ai_tools",
            "provider_label": "Architecture & AI",
            "topic": "RAG Evaluation",
            "difficulty": "intermediate",
            "question": "How do you diagnose whether a poor RAG answer is caused by bad retrieval or bad generation?",
            "answer": "Evaluate the two stages independently using tools like Arize Phoenix, Langfuse, or Promptfoo: measure retrieval precision/recall against the ground-truth source chunks first; if the right context wasn't retrieved, fix chunking, hybrid BM25+vector search, or reranking. If the right chunks were retrieved but ignored or hallucinated, tune the prompt, model, or groundedness guardrails.",
        },
        {
            "id": "iq-10",
            "provider": "ai_tools",
            "provider_label": "Architecture & AI",
            "topic": "Serverless Python",
            "difficulty": "beginner",
            "question": "What architectural constraints must a Python Flask app follow to run cleanly on Vercel Serverless Functions?",
            "answer": "Expose a WSGI `app` instance via `api/index.py` with `vercel.json` rewrites, avoid permanent background worker threads or local writable SQLite/file persistence, load bundled read-only JSON/templates via absolute `Path(__file__)` paths, and store user-level UI state in browser `localStorage` or external managed cloud databases.",
        },
    ]


def build_glossary() -> list[dict[str, Any]]:
    terms = [
        ("gloss-rag", "Retrieval-Augmented Generation (RAG)", "Generative AI", "A pattern that searches trusted documents first and supplies relevant excerpts to an LLM so answers are grounded in facts with citations.", "Standard enterprise pattern pairing Azure AI Search, Bedrock KBs, or Vertex AI Search with safety filters and ACL trimming."),
        ("gloss-mcp", "Model Context Protocol (MCP)", "Agentic Protocols", "An open standard defining how AI models and coding tools connect cleanly to external tools, APIs, and data sources.", "Eliminates bespoke per-framework tool wrappers across Claude Code, Cline, Kiro, Strands, and MAF."),
        ("gloss-a2a", "Agent-to-Agent Protocol (A2A)", "Agentic Protocols", "An open protocol enabling independent AI agents from different vendors or frameworks to discover each other and collaborate on tasks.", "Uses Agent Cards and structured task states for cross-system multi-agent orchestration."),
        ("gloss-hitl", "Human-in-the-Loop (HITL)", "Governance", "Designing automated workflows to pause and require explicit human approval before high-risk or irreversible actions execute.", "Essential safeguard for production deployments, IAM changes, destructive SQL migrations, and incident rollbacks."),
        ("gloss-iac", "Infrastructure as Code (IaC)", "DevOps", "Managing cloud networks, compute, and databases through version-controlled declarative code files instead of manual console clicks.", "Implemented via Terraform, OpenTofu, Bicep, AWS CDK, or Pulumi with PR plan reviews."),
        ("gloss-oidc", "OIDC Workload Identity Federation", "Security", "Passwordless authentication allowing CI/CD pipelines like GitHub Actions to obtain short-lived cloud tokens without storing static secrets.", "Replaces fragile long-lived AWS access keys or Azure service principal secrets in GitHub Secrets."),
        ("gloss-hybrid-search", "Hybrid Search", "Vector & Search", "Combining traditional keyword matching (BM25) with semantic vector similarity and reranking.", "Outperforms pure vector search on exact product codes, error strings, and technical acronyms."),
        ("gloss-slm", "Small Language Model (SLM)", "AI Models", "Compact language models (e.g., Phi, Gemma, Llama 8B) optimized for speed, lower cost, and edge or private deployment.", "Paired with AI model routing to handle classification, extraction, and simple queries cheaply."),
        ("gloss-aiops", "AIOps", "Observability", "Applying machine learning and generative AI to telemetry (logs, metrics, traces) to detect anomalies and accelerate incident triage.", "Must surface evidence and draft runbooks while keeping production rollback authority with engineers."),
        ("gloss-cspm", "Cloud Security Posture Management (CSPM)", "Security", "Continuous scanning of cloud accounts for misconfigurations such as public buckets, unencrypted disks, or overly broad IAM roles.", "Delivered natively by Microsoft Defender for Cloud, AWS Security Hub, and GCP Security Command Center."),
        ("gloss-otel", "OpenTelemetry (OTel)", "Observability", "Vendor-neutral open standard and SDKs for collecting distributed traces, metrics, and logs across microservices and LLM gateways.", "Feeds Application Insights, AWS X-Ray, Cloud Trace, Grafana, Datadog, and Arize Phoenix."),
        ("gloss-guardrails", "AI Guardrails", "AI Safety", "Policy enforcement layers checking model inputs and outputs for prompt injection, PII exposure, toxicity, and ungrounded claims.", "Implemented via Azure AI Content Safety, Amazon Bedrock Guardrails, Vertex AI Safety, and Garak/Promptfoo."),
    ]
    return [
        {
            "id": gid,
            "term": term,
            "category": cat,
            "definition": defn,
            "enterprise_note": note,
        }
        for gid, term, cat, defn, note in terms
    ]


def build_quizzes() -> list[dict[str, Any]]:
    return [
        {
            "id": "quiz-multi-cloud-foundations",
            "module_id": "multi-cloud",
            "module_label": "Multi-Cloud & Lifecycle",
            "provider": "ai_tools",
            "difficulty": "beginner",
            "title": "AI Cloud Architecture & Automated SDLC Foundations",
            "questions": [
                {
                    "id": "q1",
                    "prompt": "Which protocol standardizes how an AI agent connects vertically to external tools, databases, and APIs?",
                    "options": ["Model Context Protocol (MCP)", "Simple Mail Transfer Protocol (SMTP)", "BGP Routing", "SOAP XML"],
                    "correct_index": 0,
                    "explanation": "MCP acts as a standardized adapter ('USB-C for AI') connecting AI clients and agents to external tools and data sources.",
                },
                {
                    "id": "q2",
                    "prompt": "Why should a Vercel serverless Python Flask application store user bookmarks in browser localStorage or an external cloud database rather than local files?",
                    "options": [
                        "Python cannot read JSON files locally",
                        "Serverless function filesystems are ephemeral/read-only across invocations",
                        "localStorage is required by PEP 8",
                        "Flask disables HTTP GET requests on serverless",
                    ],
                    "correct_index": 1,
                    "explanation": "Serverless functions scale statelessly and do not preserve local filesystem writes across invocations or instances.",
                },
                {
                    "id": "q3",
                    "prompt": "In an enterprise AI-automated SDLC, which action MUST pass a mandatory human-in-the-loop approval gate?",
                    "options": [
                        "Formatting Python files with Ruff",
                        "Generating a local Mermaid diagram",
                        "Applying destructive database migrations or promoting to production",
                        "Running read-only unit tests in CI",
                    ],
                    "correct_index": 2,
                    "explanation": "Destructive database changes, security policy modifications, and production deployments require explicit human accountability.",
                },
            ],
        },
        {
            "id": "quiz-azure-aws-gcp",
            "module_id": "cloud-services",
            "module_label": "Azure, AWS & GCP AI",
            "provider": "azure",
            "difficulty": "intermediate",
            "title": "Verified Azure, AWS, and Google Cloud AI Platforms",
            "questions": [
                {
                    "id": "q1",
                    "prompt": "Which Azure service is Microsoft's designated target replacement for retiring Azure Cache for Redis SKUs?",
                    "options": ["Azure Table Storage", "Azure Managed Redis", "Azure Synapse Data Explorer", "Azure Artifacts"],
                    "correct_index": 1,
                    "explanation": "Azure Managed Redis (built on Redis Enterprise) is Microsoft's strategic replacement for retiring Azure Cache for Redis tiers.",
                },
                {
                    "id": "q2",
                    "prompt": "Which AWS offering provides a framework-agnostic managed runtime with Runtime, Memory, and MCP Gateway for production agents?",
                    "options": ["Amazon Polly", "Amazon Bedrock AgentCore", "Amazon Glacier", "AWS CodeArtifact"],
                    "correct_index": 1,
                    "explanation": "Amazon Bedrock AgentCore supplies serverless microVM Runtime, Memory, MCP Gateway, Identity, and Observability for AI agents.",
                },
                {
                    "id": "q3",
                    "prompt": "Which Google Cloud pair combines an open-source code-first agent SDK with its managed serverless agent runtime?",
                    "options": [
                        "Cloud Scheduler + Memorystore",
                        "Agent Development Kit (ADK) + Vertex AI Agent Engine",
                        "Bigtable + Cloud Armor",
                        "App Engine + Cloud DNS",
                    ],
                    "correct_index": 1,
                    "explanation": "Google's Agent Development Kit (ADK) builds single/multi-agent logic that deploys cleanly to Vertex AI Agent Engine or Cloud Run.",
                },
            ],
        },
        {
            "id": "quiz-devsecops-rag",
            "module_id": "devsecops-rag",
            "module_label": "RAG, Security & DevSecOps",
            "provider": "aws",
            "difficulty": "advanced",
            "title": "Enterprise RAG, Testing, and AI Security Verification",
            "questions": [
                {
                    "id": "q1",
                    "prompt": "Why does enterprise RAG typically combine BM25 keyword search with vector similarity and ACL trimming?",
                    "options": [
                        "To increase database storage fees",
                        "To catch exact identifiers/acronyms AND prevent unauthorized users from retrieving restricted chunks",
                        "To bypass HTTPS TLS encryption",
                        "Because LLMs only accept CSV input",
                    ],
                    "correct_index": 1,
                    "explanation": "Hybrid search preserves exact keyword recall while semantic vectors capture meaning, and ACL trimming prevents cross-tenant/unauthorized data leaks.",
                },
                {
                    "id": "q2",
                    "prompt": "Which pair of open-source tools specializes in LLM red-teaming/vulnerability probing and prompt regression testing in CI?",
                    "options": [
                        "Garak & Promptfoo",
                        "Nginx & Gunicorn",
                        "Bicep & CloudFormation",
                        "HTML5 & Flexbox",
                    ],
                    "correct_index": 0,
                    "explanation": "Garak probes LLMs for jailbreaks/leakage/toxicity, while Promptfoo runs automated prompt evaluation assertions in CI.",
                },
                {
                    "id": "q3",
                    "prompt": "Which Azure certification replaced the retired AI-102 (Azure AI Engineer Associate) exam?",
                    "options": ["AZ-900", "AI-103 (Azure AI Apps and Agents Developer Associate)", "MLS-C01", "DP-100"],
                    "correct_index": 1,
                    "explanation": "Microsoft replaced AI-102 with AI-103 (Azure AI Apps and Agents Developer Associate) and updated AI-900 to AI-901.",
                },
            ],
        },
    ]
