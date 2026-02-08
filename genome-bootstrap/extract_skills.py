#!/usr/bin/env python3
"""
Comprehensive skill/agent extractor and analyzer for genome-bootstrap.
Parses all SKILL.md and agent .md files across 12 repos, extracts metadata,
infers implicit assumptions, generates required_context questions,
genome triggers, complements/conflicts.
"""

import json
import os
import re
import sys
from pathlib import Path
from collections import defaultdict, Counter

REPOS_DIR = Path("/root/genome-bootstrap/repos")
OUTPUT_DIR = Path("/root/genome-bootstrap/output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================================
# KEYWORD DICTIONARIES FOR INFERENCE
# ============================================================================

# Keywords marked with r"\b" prefix require word-boundary matching
# to avoid false positives from short tokens in code examples
LANGUAGE_KEYWORDS = {
    "typescript": ["typescript", "tsconfig", "tsc"],
    "javascript": ["javascript", "nodejs", "npm install", "yarn add"],
    "python": ["python", "pip install", "poetry", "django", "flask", "fastapi", "pytest", "uvicorn"],
    "rust": ["rust", "cargo.toml", "cargo", "tokio", "actix"],
    "golang": ["golang", "goroutine", "go module", "go build"],
    "java": ["java ", "jvm", "maven", "gradle", "spring boot", "springboot", "quarkus", "hibernate"],
    "kotlin": ["kotlin", "ktor", "coroutines"],
    "csharp": ["csharp", "c#", "dotnet", ".net core", "aspnet", "blazor", "entity framework"],
    "ruby": ["ruby", "rails", "bundler", "sinatra", "rspec"],
    "php": ["php ", "laravel", "symfony", "composer require"],
    "swift": ["swift", "swiftui", "uikit", "xcode"],
    "scala": ["scala", "sbt ", "akka", "play framework", "zio"],
    "elixir": ["elixir", "phoenix", "ecto", "genserver", "erlang"],
    "haskell": ["haskell", "cabal", "ghc"],
    "clojure": ["clojure", "lein", "deps.edn"],
    "lua": ["lua "],
    "nim": ["nimble", "nim "],
    "zig": ["zig "],
    "ocaml": ["ocaml", "opam"],
    "cpp": ["c++", "cmake", "cpp "],
    "sql": ["sql query", "plpgsql", "pl/sql", "t-sql"],
    "graphql": ["graphql"],
    "solidity": ["solidity", "hardhat", "foundry", "ethers.js"],
}

FRAMEWORK_KEYWORDS = {
    "react": ["react", "jsx", "tsx", "hooks", "redux", "zustand", "next.js", "nextjs", "remix"],
    "vue": ["vue", "vuex", "pinia", "nuxt"],
    "angular": ["angular", "rxjs", "ngrx"],
    "svelte": ["svelte", "sveltekit"],
    "django": ["django", "drf", "django rest"],
    "flask": ["flask", "jinja", "werkzeug"],
    "fastapi": ["fastapi", "pydantic", "uvicorn"],
    "spring": ["spring", "springboot", "spring boot", "spring cloud"],
    "rails": ["rails", "ruby on rails", "activerecord"],
    "express": ["express", "expressjs"],
    "nestjs": ["nestjs", "nest.js"],
    "nextjs": ["nextjs", "next.js", "next"],
    "flutter": ["flutter", "dart", "widget"],
    "react-native": ["react native", "react-native", "expo"],
    "electron": ["electron", "electronjs"],
    "laravel": ["laravel", "blade", "eloquent"],
}

DATABASE_KEYWORDS = {
    "postgres": ["postgres", "postgresql", "pg", "psql", "plpgsql"],
    "mysql": ["mysql", "mariadb"],
    "mongodb": ["mongodb", "mongo", "mongoose", "bson"],
    "redis": ["redis", "redisearch", "redis streams"],
    "elasticsearch": ["elasticsearch", "elastic", "opensearch", "kibana"],
    "dynamodb": ["dynamodb", "dynamo"],
    "cassandra": ["cassandra", "scylladb"],
    "sqlite": ["sqlite", "sqlite3"],
    "neo4j": ["neo4j", "graph database", "cypher"],
    "cockroachdb": ["cockroachdb", "cockroach"],
    "timescaledb": ["timescaledb", "timescale"],
    "clickhouse": ["clickhouse"],
    "supabase": ["supabase"],
    "firebase": ["firebase", "firestore"],
    "prisma": ["prisma"],
    "drizzle": ["drizzle"],
}

INFRA_KEYWORDS = {
    "kubernetes": ["kubernetes", "k8s", "kubectl", "helm", "kustomize", "pod", "deployment", "service mesh", "istio", "linkerd"],
    "docker": ["docker", "dockerfile", "docker-compose", "container", "containerize"],
    "aws": ["aws", "amazon web services", "ec2", "s3", "lambda", "ecs", "eks", "sqs", "sns", "cloudformation", "cdk", "dynamodb", "rds"],
    "gcp": ["gcp", "google cloud", "cloud run", "gke", "bigquery", "pub/sub", "cloud functions"],
    "azure": ["azure", "aks", "cosmos", "azure functions", "blob storage"],
    "terraform": ["terraform", "hcl", "tfstate", "provider"],
    "pulumi": ["pulumi"],
    "ansible": ["ansible", "playbook", "inventory"],
    "github-actions": ["github actions", "github action", ".github/workflows", "workflow"],
    "gitlab-ci": ["gitlab", "gitlab-ci", ".gitlab-ci"],
    "jenkins": ["jenkins", "jenkinsfile", "pipeline"],
    "cloudflare": ["cloudflare", "workers", "pages", "r2"],
    "vercel": ["vercel", "vercel.json"],
    "netlify": ["netlify"],
    "serverless": ["serverless", "lambda", "cloud functions", "faas"],
    "nginx": ["nginx", "reverse proxy"],
    "traefik": ["traefik"],
}

ARCHITECTURE_KEYWORDS = {
    "microservices": ["microservices", "micro-services", "service mesh", "service discovery", "api gateway pattern", "inter-service"],
    "event-driven": ["event-driven architecture", "event sourcing", "event bus", "event store", "domain events", "message broker"],
    "monolith": ["monolith", "monolithic", "modular monolith"],
    "serverless": ["serverless architecture", "function as a service"],
    "clean-architecture": ["clean architecture", "hexagonal architecture", "ports and adapters", "onion architecture"],
    "ddd": ["domain-driven design", "ddd ", "bounded context", "aggregate root", "value object pattern", "domain model", "ubiquitous language"],
    "cqrs": ["cqrs", "command query responsibility"],
    "event-sourcing": ["event sourcing", "event store", "event replay", "aggregate stream"],
    "rest": ["rest api", "restful api", "resource-oriented"],
    "grpc": ["grpc", "protobuf", "protocol buffer"],
    "graphql-arch": ["graphql api", "graphql schema", "graphql server"],
    "websocket": ["websocket", "socket.io", "server-sent events"],
}

PATTERN_KEYWORDS = {
    "saga": ["saga", "choreography", "orchestration", "compensating transaction", "compensation"],
    "circuit-breaker": ["circuit breaker", "circuit-breaker", "bulkhead", "retry", "fallback"],
    "cqrs": ["cqrs", "command query", "read model", "projection"],
    "event-sourcing": ["event sourcing", "event store", "append-only", "event replay"],
    "tdd": ["tdd", "test-driven", "red-green-refactor", "test first"],
    "bdd": ["bdd", "behavior-driven", "gherkin", "cucumber", "given when then"],
    "ci-cd": ["ci/cd", "ci-cd", "continuous integration", "continuous delivery", "continuous deployment", "pipeline"],
    "observability": ["observability", "tracing", "distributed tracing", "opentelemetry", "jaeger", "zipkin", "metrics", "prometheus", "grafana"],
    "api-gateway": ["api gateway", "reverse proxy", "rate limiting", "load balancing"],
    "rate-limiting": ["rate limiting", "rate-limiting", "throttling", "token bucket", "leaky bucket"],
    "caching": ["caching", "cache", "cdn", "redis cache", "memoization", "cache invalidation"],
    "auth": ["authentication", "authorization", "oauth", "jwt", "oidc", "saml", "rbac", "abac"],
    "idempotency": ["idempotent", "idempotency", "idempotency key", "exactly once"],
    "retry": ["retry", "exponential backoff", "jitter", "retry policy"],
    "dead-letter": ["dead letter", "dlq", "dead-letter queue", "poison message"],
    "schema-versioning": ["schema versioning", "schema evolution", "avro", "protobuf", "schema registry"],
}

QUALITY_KEYWORDS = {
    "testing": ["testing", "unit test", "integration test", "e2e test", "end-to-end", "test suite", "coverage"],
    "security": ["security", "vulnerability", "owasp", "xss", "csrf", "sql injection", "penetration", "audit"],
    "accessibility": ["accessibility", "wcag", "a11y", "screen reader", "aria"],
    "performance": ["performance", "optimization", "profiling", "benchmark", "latency", "throughput"],
    "monitoring": ["monitoring", "alerting", "logging", "tracing", "metrics", "observability"],
    "documentation": ["documentation", "docs", "api docs", "openapi", "swagger"],
    "code-review": ["code review", "pull request", "pr review", "peer review"],
    "linting": ["linting", "eslint", "prettier", "rubocop", "pylint", "flake8", "black"],
    "refactoring": ["refactoring", "code smell", "technical debt", "clean code"],
}

# Category classification rules
CATEGORY_RULES = {
    "architecture": ["microservices", "event-driven", "cqrs", "event-sourcing", "clean-architecture", "ddd", "api gateway",
                     "architect", "domain model", "bounded context", "hexagonal", "modular monolith", "service mesh"],
    "language": ["typescript", "javascript", "python", "rust", "golang", "java", "kotlin", "ruby", "php", "swift",
                 "scala", "elixir", "haskell", "clojure", "cpp", "csharp", "lua", "nim", "zig", "ocaml",
                 "react", "vue", "angular", "svelte", "django", "flask", "fastapi", "spring", "rails", "nextjs",
                 "flutter", "electron", "laravel", "nestjs", "express"],
    "data": ["database", "postgres", "mysql", "mongodb", "redis", "elasticsearch", "dynamodb", "data engineering",
             "data pipeline", "etl", "sql", "nosql", "migration", "schema", "orm", "prisma", "drizzle"],
    "infra": ["kubernetes", "docker", "aws", "gcp", "azure", "terraform", "ci/cd", "devops", "deployment",
              "infrastructure", "cloud", "serverless", "helm", "ansible", "jenkins", "github actions", "vercel"],
    "quality": ["testing", "tdd", "bdd", "code review", "linting", "refactoring", "debugging", "code quality",
                "coverage", "static analysis"],
    "workflow": ["git", "workflow", "collaboration", "brainstorming", "planning", "agile", "scrum",
                 "project management", "documentation", "skill creator", "prompt engineering", "command"],
    "security": ["security", "vulnerability", "owasp", "penetration", "audit", "authentication", "authorization",
                 "encryption", "compliance", "hardening", "sast", "dast", "dependency scanning"],
    "frontend": ["frontend", "ui", "ux", "css", "html", "accessibility", "wcag", "responsive", "design system",
                 "component", "animation", "svg", "canvas"],
    "ai-ml": ["machine learning", "ml", "deep learning", "llm", "ai", "neural", "transformer", "model training",
              "nlp", "computer vision", "data science", "embeddings", "fine-tuning", "rag",
              "langchain", "prompt engineering", "agent", "mcp"],
}


def parse_frontmatter(content):
    """Extract YAML frontmatter from markdown content."""
    fm = {}
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            fm_text = parts[1].strip()
            for line in fm_text.split("\n"):
                line = line.strip()
                if ":" in line:
                    key, _, val = line.partition(":")
                    key = key.strip()
                    val = val.strip()
                    # Handle YAML arrays
                    if val.startswith("[") and val.endswith("]"):
                        val = [v.strip().strip('"').strip("'") for v in val[1:-1].split(",")]
                    elif val.startswith('"') and val.endswith('"'):
                        val = val[1:-1]
                    elif val.startswith("'") and val.endswith("'"):
                        val = val[1:-1]
                    fm[key] = val
    return fm


def get_body(content):
    """Get markdown body without frontmatter."""
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            return parts[2].strip()
    return content.strip()


def extract_description(fm, body):
    """Extract description from frontmatter or first paragraph."""
    if "description" in fm and fm["description"]:
        return fm["description"] if isinstance(fm["description"], str) else " ".join(fm["description"])
    # Get first meaningful paragraph
    for line in body.split("\n"):
        line = line.strip()
        if line and not line.startswith("#") and not line.startswith("```") and not line.startswith("-") and not line.startswith("|"):
            return line[:300]
    return ""


def infer_from_keywords(text_lower, keyword_dict):
    """Match text against keyword dictionary, return matched categories."""
    matches = []
    for category, keywords in keyword_dict.items():
        for kw in keywords:
            if kw.lower() in text_lower:
                matches.append(category)
                break
    return matches


def infer_from_keywords_weighted(name_desc_lower, body_lower, keyword_dict, name_threshold=1, body_threshold=2):
    """Match with weighting: name/description matches always count, body needs multiple hits.
    Returns list of matched categories."""
    matches = []
    for category, keywords in keyword_dict.items():
        name_hits = 0
        body_hits = 0
        for kw in keywords:
            kw_l = kw.lower()
            if kw_l in name_desc_lower:
                name_hits += 1
            if kw_l in body_lower:
                body_hits += 1
        # Name/desc is strong signal; body needs more evidence
        if name_hits >= name_threshold or body_hits >= body_threshold:
            matches.append(category)
    return matches


def classify_category(name, description, body_lower):
    """Classify skill into primary category."""
    combined = f"{name} {description}".lower()
    scores = Counter()

    for cat, keywords in CATEGORY_RULES.items():
        for kw in keywords:
            if kw in combined:
                scores[cat] += 3  # Name/desc matches weight more
            if kw in body_lower:
                scores[cat] += 1

    if scores:
        return scores.most_common(1)[0][0]
    return "other"


def infer_assumptions(name_lower, body_lower, description_lower):
    """Infer what the skill implicitly assumes about the project.
    Uses weighted matching: name/description matches count more than body text."""
    name_desc = f"{name_lower} {description_lower}"

    assumptions = {
        "architecture": infer_from_keywords_weighted(name_desc, body_lower, ARCHITECTURE_KEYWORDS, name_threshold=1, body_threshold=1),
        "languages": infer_from_keywords_weighted(name_desc, body_lower, LANGUAGE_KEYWORDS, name_threshold=1, body_threshold=2),
        "frameworks": infer_from_keywords_weighted(name_desc, body_lower, FRAMEWORK_KEYWORDS, name_threshold=1, body_threshold=2),
        "databases": infer_from_keywords_weighted(name_desc, body_lower, DATABASE_KEYWORDS, name_threshold=1, body_threshold=1),
        "infrastructure": infer_from_keywords_weighted(name_desc, body_lower, INFRA_KEYWORDS, name_threshold=1, body_threshold=1),
        "patterns": infer_from_keywords_weighted(name_desc, body_lower, PATTERN_KEYWORDS, name_threshold=1, body_threshold=1),
    }

    # Deduplicate
    for key in assumptions:
        assumptions[key] = sorted(set(assumptions[key]))

    return assumptions


def generate_required_context(assumptions, category, name, body_lower):
    """Generate questions that SHOULD have been asked before applying this skill."""
    questions = []

    # Architecture questions
    if assumptions.get("architecture"):
        if any(a in assumptions["architecture"] for a in ["microservices", "event-driven"]):
            questions.append("What are the service boundaries and how do services communicate?")
        if "cqrs" in assumptions["architecture"] or "event-sourcing" in assumptions["architecture"]:
            questions.append("What consistency model does the system require (strong vs eventual)?")
        if "ddd" in assumptions["architecture"]:
            questions.append("What are the bounded contexts and how are they mapped?")
        if "microservices" in assumptions["architecture"]:
            questions.append("What messaging/event platform is used (Kafka, RabbitMQ, SQS, NATS)?")
            questions.append("How is service discovery handled?")

    # Language questions
    if assumptions.get("languages"):
        if len(assumptions["languages"]) > 0:
            questions.append("What are the primary programming languages and their versions?")

    # Framework questions
    if assumptions.get("frameworks"):
        questions.append("What web framework(s) are used and what version?")

    # Database questions
    if assumptions.get("databases"):
        questions.append("What database(s) are used and what ORM/query builder?")
        if len(assumptions["databases"]) > 1:
            questions.append("Is there a polyglot persistence strategy? What data goes where?")

    # Infrastructure questions
    if assumptions.get("infrastructure"):
        if "kubernetes" in assumptions["infrastructure"]:
            questions.append("What Kubernetes distribution and version is used?")
        if any(c in assumptions["infrastructure"] for c in ["aws", "gcp", "azure"]):
            questions.append("What cloud provider and which specific services are used?")
        if any(c in assumptions["infrastructure"] for c in ["terraform", "pulumi", "ansible"]):
            questions.append("What IaC tool manages the infrastructure?")
        if any(c in assumptions["infrastructure"] for c in ["github-actions", "gitlab-ci", "jenkins"]):
            questions.append("What CI/CD platform and pipeline structure is used?")

    # Pattern questions
    if assumptions.get("patterns"):
        if "saga" in assumptions["patterns"]:
            questions.append("What saga pattern is used (choreography vs orchestration)?")
            questions.append("What are the compensation/rollback strategies for failed transactions?")
        if "event-sourcing" in assumptions["patterns"]:
            questions.append("What event store technology is used?")
            questions.append("How are event schemas versioned?")
        if "auth" in assumptions["patterns"]:
            questions.append("What authentication/authorization system is used?")
        if "observability" in assumptions["patterns"]:
            questions.append("What observability stack is deployed (logging, metrics, tracing)?")
        if "caching" in assumptions["patterns"]:
            questions.append("What caching strategy and technology is used?")

    # Category-specific questions
    if category == "security":
        questions.append("What compliance requirements apply (SOC2, HIPAA, PCI-DSS, GDPR)?")
        questions.append("What is the threat model for this system?")
    elif category == "quality":
        questions.append("What is the testing philosophy (TDD, BDD, test-after)?")
        questions.append("What is the target test coverage?")
    elif category == "frontend":
        questions.append("What frontend framework and component library is used?")
        questions.append("What are the browser/device support requirements?")
    elif category == "data":
        questions.append("What is the data volume and growth rate?")
        questions.append("What are the data retention requirements?")
    elif category == "ai-ml":
        questions.append("What ML framework is used (PyTorch, TensorFlow, scikit-learn)?")
        questions.append("What is the model serving strategy?")
    elif category == "infra":
        questions.append("What is the deployment strategy (blue-green, canary, rolling)?")
        questions.append("What are the SLA/SLO requirements?")

    # Generic fallbacks
    if not questions:
        questions.append("What is the overall architecture style of the project?")
        questions.append("What are the primary technologies in use?")

    return list(dict.fromkeys(questions))  # Deduplicate preserving order


def generate_genome_trigger(assumptions, category, name):
    """Generate a genome trigger expression."""
    conditions = []

    if assumptions.get("architecture"):
        for arch in assumptions["architecture"][:2]:
            conditions.append(f"style = {arch}")

    if assumptions.get("languages"):
        langs = assumptions["languages"][:3]
        if len(langs) == 1:
            conditions.append(f"language = {langs[0]}")
        elif len(langs) > 1:
            conditions.append(f"language IN ({', '.join(langs)})")

    if assumptions.get("databases"):
        dbs = assumptions["databases"][:2]
        if len(dbs) == 1:
            conditions.append(f"database = {dbs[0]}")
        elif len(dbs) > 1:
            conditions.append(f"database IN ({', '.join(dbs)})")

    if assumptions.get("infrastructure"):
        infra = assumptions["infrastructure"][:2]
        for i in infra:
            conditions.append(f"infra = {i}")

    if assumptions.get("patterns"):
        for p in assumptions["patterns"][:2]:
            conditions.append(f"pattern = {p}")

    if category and not conditions:
        conditions.append(f"category = {category}")

    return " AND ".join(conditions) if conditions else f"category = {category}"


def find_complements(skill_id, category, assumptions, all_skills_by_category):
    """Find potentially complementary skills."""
    complements = []

    # Skills in the same category are potential complements
    if category in all_skills_by_category:
        for other_id in all_skills_by_category[category]:
            if other_id != skill_id:
                complements.append(other_id)

    return complements[:10]  # Limit to top 10


def determine_type(filepath):
    """Determine if a file is a skill definition or agent definition."""
    fp = str(filepath).lower()
    if "skill" in fp or filepath.name == "SKILL.md":
        return "skill"
    if "/agents/" in fp:
        return "agent"
    if "/commands/" in fp:
        return "command"
    return "skill"


def process_file(filepath, repo_name):
    """Process a single .md file and extract skill/agent metadata."""
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return None

    if len(content) < 50:
        return None

    fm = parse_frontmatter(content)
    body = get_body(content)
    body_lower = body.lower()

    # Derive name
    name = fm.get("name", "")
    if not name:
        # Try from filename or directory
        if filepath.name == "SKILL.md":
            name = filepath.parent.name
        else:
            name = filepath.stem

    name = str(name).strip()

    # Skip if clearly not a skill/agent definition
    skip_names = ["readme", "changelog", "contributing", "code_of_conduct", "security",
                  "installation", "license", "about", "requests"]
    if name.lower() in skip_names:
        return None

    description = extract_description(fm, body)
    if isinstance(description, list):
        description = " ".join(str(d) for d in description)
    description = str(description)
    description_lower = description.lower()

    category = classify_category(name, description, body_lower)
    assumptions = infer_assumptions(name.lower(), body_lower, description_lower)
    required_context = generate_required_context(assumptions, category, name, body_lower)
    genome_trigger = generate_genome_trigger(assumptions, category, name)
    file_type = determine_type(filepath)

    # Build relative path from repos dir
    rel_path = str(filepath.relative_to(REPOS_DIR))

    skill_id = f"{repo_name}/{name}".lower().replace(" ", "-")

    return {
        "id": skill_id,
        "name": name,
        "type": file_type,
        "source_repo": repo_name,
        "source_path": rel_path,
        "category": category,
        "description": description[:500],
        "implicit_assumptions": assumptions,
        "required_context": required_context,
        "genome_trigger": genome_trigger,
        "complements": [],  # Filled in post-processing
        "conflicts_with": [],
        "frontmatter": {k: v for k, v in fm.items() if k in ["name", "description", "tools", "model", "tags", "when_to_use", "version", "languages"]},
    }


def find_all_skill_files():
    """Find all skill and agent definition .md files across all repos."""
    files = []

    for repo_dir in sorted(REPOS_DIR.iterdir()):
        if not repo_dir.is_dir() or repo_dir.name.startswith("."):
            continue

        repo_name = repo_dir.name

        # Find SKILL.md files
        for f in repo_dir.rglob("SKILL.md"):
            files.append((f, repo_name))

        # Find agent .md files (in agents/ directories)
        for f in repo_dir.rglob("*.md"):
            if f.name == "SKILL.md":
                continue
            fp = str(f)
            # Agent definition files
            if "/agents/" in fp and f.name not in ["README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md"]:
                files.append((f, repo_name))
            # Command definition files in wshobson/agents
            elif "/commands/" in fp and f.name not in ["README.md"]:
                files.append((f, repo_name))

    return files


def build_complement_map(skills):
    """Build complement relationships between skills."""
    # Group by category
    by_category = defaultdict(list)
    for s in skills:
        by_category[s["category"]].append(s["id"])

    # Group by shared assumptions
    by_assumption = defaultdict(list)
    for s in skills:
        for arch in s["implicit_assumptions"].get("architecture", []):
            by_assumption[f"arch:{arch}"].append(s["id"])
        for pat in s["implicit_assumptions"].get("patterns", []):
            by_assumption[f"pattern:{pat}"].append(s["id"])
        for lang in s["implicit_assumptions"].get("languages", []):
            by_assumption[f"lang:{lang}"].append(s["id"])

    # Build complements
    for s in skills:
        complement_scores = Counter()
        sid = s["id"]

        # Same architecture = strong complement
        for arch in s["implicit_assumptions"].get("architecture", []):
            for other in by_assumption.get(f"arch:{arch}", []):
                if other != sid:
                    complement_scores[other] += 3

        # Same pattern = complement
        for pat in s["implicit_assumptions"].get("patterns", []):
            for other in by_assumption.get(f"pattern:{pat}", []):
                if other != sid:
                    complement_scores[other] += 2

        # Same language = weak complement
        for lang in s["implicit_assumptions"].get("languages", []):
            for other in by_assumption.get(f"lang:{lang}", []):
                if other != sid:
                    complement_scores[other] += 1

        # Pick top 8 complements
        top = complement_scores.most_common(8)
        s["complements"] = [c[0] for c in top]

    return skills


def identify_conflicts(skills):
    """Identify potential conflicts between skills."""
    # Skills from different repos covering the same narrow topic might conflict
    by_name_stem = defaultdict(list)
    for s in skills:
        # Normalize name for comparison
        stem = re.sub(r'[^a-z0-9]', '', s["name"].lower())
        by_name_stem[stem].append(s["id"])

    for s in skills:
        stem = re.sub(r'[^a-z0-9]', '', s["name"].lower())
        conflicts = [sid for sid in by_name_stem.get(stem, []) if sid != s["id"]]
        # Also check for near-duplicates from different repos with same category
        s["conflicts_with"] = conflicts[:5]

    return skills


def main():
    print("Finding all skill/agent files...")
    all_files = find_all_skill_files()
    print(f"Found {len(all_files)} files to process")

    # Process all files
    skills = []
    errors = []
    for filepath, repo_name in all_files:
        result = process_file(filepath, repo_name)
        if result:
            skills.append(result)
        else:
            errors.append(str(filepath))

    print(f"Successfully processed {len(skills)} skill/agent definitions")
    print(f"Skipped {len(errors)} files (too small, non-skill, or errors)")

    # Build relationships
    print("Building complement relationships...")
    skills = build_complement_map(skills)

    print("Identifying conflicts...")
    skills = identify_conflicts(skills)

    # Statistics
    stats = {
        "total_skills": len(skills),
        "by_type": dict(Counter(s["type"] for s in skills)),
        "by_category": dict(Counter(s["category"] for s in skills).most_common()),
        "by_repo": dict(Counter(s["source_repo"] for s in skills).most_common()),
        "total_files_scanned": len(all_files),
        "files_skipped": len(errors),
    }

    print("\n=== STATISTICS ===")
    print(f"Total definitions: {stats['total_skills']}")
    print(f"By type: {stats['by_type']}")
    print(f"By category: {json.dumps(stats['by_category'], indent=2)}")
    print(f"By repo: {json.dumps(stats['by_repo'], indent=2)}")

    # Write skill-registry.json
    output = {
        "metadata": {
            "generated_at": "2026-02-08",
            "total_skills_analyzed": stats["total_skills"],
            "repos_analyzed": len(stats["by_repo"]),
            "statistics": stats,
        },
        "skills": skills,
    }

    registry_path = OUTPUT_DIR / "skill-registry.json"
    with open(registry_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\nWrote {registry_path}")

    # Collect all required_context questions
    all_questions = []
    question_to_skills = defaultdict(list)
    for s in skills:
        for q in s.get("required_context", []):
            question_to_skills[q].append(s["id"])
            all_questions.append(q)

    # Write question mapping for the interview generator
    questions_path = OUTPUT_DIR / "question-mapping.json"
    with open(questions_path, "w") as f:
        json.dump({
            "total_unique_questions": len(question_to_skills),
            "total_question_instances": len(all_questions),
            "questions": {q: sorted(set(sids)) for q, sids in sorted(question_to_skills.items())},
        }, f, indent=2)
    print(f"Wrote {questions_path}")

    return stats


if __name__ == "__main__":
    main()
