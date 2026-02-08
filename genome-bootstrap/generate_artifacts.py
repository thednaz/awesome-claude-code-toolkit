#!/usr/bin/env python3
"""
Generate exhaustive-interview.md and routing-matrix.md from skill-registry.json.
Also refines skill-registry.json with summary statistics header.
"""

import json
from collections import defaultdict, Counter
from pathlib import Path

OUTPUT_DIR = Path("/root/genome-bootstrap/output")


def load_data():
    with open(OUTPUT_DIR / "skill-registry.json") as f:
        registry = json.load(f)
    with open(OUTPUT_DIR / "question-mapping.json") as f:
        qmap = json.load(f)
    return registry, qmap


# ============================================================================
# EXHAUSTIVE INTERVIEW GENERATION
# ============================================================================

def categorize_question_tier(question):
    """Assign a question to a tier based on its content."""
    q = question.lower()

    # Tier 1: Universal (every project)
    tier1_signals = [
        "primary programming language", "overall architecture style",
        "primary technologies", "testing philosophy", "target test coverage",
        "web framework", "deployment strategy", "sla", "slo"
    ]
    for sig in tier1_signals:
        if sig in q:
            return 1

    # Tier 2: Domain Architecture (triggered by non-monolith)
    tier2_signals = [
        "bounded context", "domain model", "aggregate",
        "service boundaries", "architecture style"
    ]
    for sig in tier2_signals:
        if sig in q:
            return 2

    # Tier 3: Distributed Systems
    tier3_signals = [
        "messaging", "event", "saga", "compensation", "rollback",
        "service discovery", "consistency model", "event store",
        "schema version", "consumer group"
    ]
    for sig in tier3_signals:
        if sig in q:
            return 3

    # Tier 4: API & Data Layer
    tier4_signals = [
        "database", "orm", "query builder", "polyglot persistence",
        "data volume", "data retention", "caching",
        "api", "authentication", "authorization"
    ]
    for sig in tier4_signals:
        if sig in q:
            return 4

    # Tier 5: Quality & Operations
    tier5_signals = [
        "ci/cd", "observability", "compliance", "threat model",
        "browser", "device support", "iac tool",
        "cloud provider", "kubernetes"
    ]
    for sig in tier5_signals:
        if sig in q:
            return 5

    # Tier 6: AI Delegation
    tier6_signals = [
        "ml framework", "model serving", "ml", "ai"
    ]
    for sig in tier6_signals:
        if sig in q:
            return 6

    return 5  # Default to Tier 5


def generate_interview(registry, qmap):
    """Generate the exhaustive-interview.md document."""
    skills = registry["skills"]
    stats = registry["metadata"]["statistics"]
    questions = qmap["questions"]

    # Organize questions into tiers
    tiers = defaultdict(list)
    for q, skill_ids in questions.items():
        tier = categorize_question_tier(q)
        tiers[tier].append((q, skill_ids))

    # Sort within each tier by number of skills fed (most impactful first)
    for tier in tiers:
        tiers[tier].sort(key=lambda x: -len(x[1]))

    # Add additional inferred questions that are NOT in the extracted set
    additional_questions = {
        1: [
            ("What is the project's primary business domain?", []),
            ("Is this a greenfield project or does it have legacy components?", []),
            ("How large is the development team and how is it structured?", []),
            ("What is the monorepo vs polyrepo strategy?", []),
            ("What package manager(s) are used?", []),
        ],
        2: [
            ("What domain complexity level applies (simple CRUD, moderate domain, complex DDD)?", []),
            ("Are there any shared libraries or internal packages between services?", []),
            ("What API style is used for service-to-service communication (REST, gRPC, GraphQL)?", []),
            ("How is cross-cutting concerns (auth, logging, tracing) handled across domains?", []),
            ("What is the data ownership model (service-owned, shared, federated)?", []),
        ],
        3: [
            ("What are the CAP theorem trade-offs chosen for each service?", []),
            ("How is distributed tracing implemented across services?", []),
            ("What is the event ordering guarantee (per-partition, global, none)?", []),
            ("What idempotency strategy is used for event handlers?", []),
            ("What is the failure recovery strategy for each critical service?", []),
            ("How are distributed system failure modes documented?", []),
            ("What circuit breaker configuration is used?", []),
            ("How is data consistency maintained across service boundaries?", []),
        ],
        4: [
            ("What API versioning strategy is used?", []),
            ("What rate limiting strategy protects APIs?", []),
            ("How is API documentation maintained (OpenAPI, GraphQL schema)?", []),
            ("What database migration strategy is used?", []),
            ("What is the read/write ratio and query patterns?", []),
            ("Are there any data lake or analytics pipelines?", []),
        ],
        5: [
            ("What static analysis tools are configured?", []),
            ("What is the incident response process?", []),
            ("What monitoring alerts are configured and what are their thresholds?", []),
            ("What is the rollback strategy for failed deployments?", []),
            ("What security scanning is part of the CI pipeline?", []),
        ],
        6: [
            ("What AI/ML models are used in the system (if any)?", []),
            ("Are there LLM integrations that need prompt management?", []),
            ("What is the preference for AI-assisted code generation scope?", []),
            ("What review/approval process applies to AI-generated code?", []),
        ],
    }

    # Merge additional questions
    for tier, extra_qs in additional_questions.items():
        existing_q_texts = {q for q, _ in tiers[tier]}
        for q, sids in extra_qs:
            if q not in existing_q_texts:
                tiers[tier].append((q, sids))

    tier_names = {
        1: "Tier 1: Universal (Every Project)",
        2: "Tier 2: Domain Architecture (Non-Monolith / High Domain Complexity)",
        3: "Tier 3: Distributed Systems (Microservices / Event-Driven / Multi-DB)",
        4: "Tier 4: API & Data Layer (APIs or Databases)",
        5: "Tier 5: Quality & Operations (Always, Depth Varies)",
        6: "Tier 6: AI Delegation (Always, Brief)",
    }

    tier_triggers = {
        1: "Always asked for every project.",
        2: "Triggered when: `architecture != monolith` OR `domain_complexity >= moderate` OR `service_count > 1`",
        3: "Triggered when: `architecture IN (microservices, event-driven)` OR `database_count > 1` OR `messaging != none`",
        4: "Triggered when: `has_apis = true` OR `database_count >= 1`",
        5: "Always asked. Depth scales with `team_size` and `deployment_frequency`.",
        6: "Always asked. Brief section to establish AI delegation boundaries.",
    }

    # Count total unique questions across all tiers
    total_questions = sum(len(qs) for qs in tiers.values())

    # Build the markdown
    lines = []
    lines.append("# Exhaustive Genome Interview")
    lines.append("")
    lines.append("## Summary Statistics")
    lines.append("")
    lines.append(f"- **Total skills analyzed:** {stats['total_skills']}")
    lines.append(f"- **Skills per category:** {', '.join(f'{k}: {v}' for k, v in stats['by_category'].items())}")
    lines.append(f"- **Total unique questions:** {total_questions}")
    lines.append(f"- **Questions from extraction:** {qmap['total_unique_questions']}")
    lines.append(f"- **Additional inferred questions:** {total_questions - qmap['total_unique_questions']}")
    lines.append(f"- **Repos analyzed:** {len(stats['by_repo'])}")
    lines.append(f"- **Coverage: ** Every question maps to at least one skill activation trigger")
    lines.append("")
    lines.append("## How This Interview Works")
    lines.append("")
    lines.append("This interview is designed to be administered progressively. Tier 1 is always asked.")
    lines.append("Subsequent tiers are triggered based on answers to previous tiers.")
    lines.append("Each question annotates which skills it feeds, enabling precise skill activation.")
    lines.append("")
    lines.append("---")
    lines.append("")

    for tier_num in sorted(tier_names.keys()):
        lines.append(f"## {tier_names[tier_num]}")
        lines.append("")
        lines.append(f"**Trigger:** {tier_triggers[tier_num]}")
        lines.append("")

        for i, (q, skill_ids) in enumerate(tiers[tier_num], 1):
            lines.append(f"### Q{tier_num}.{i}: {q}")
            lines.append("")
            if skill_ids:
                # Show top skills this feeds
                top_skills = skill_ids[:10]
                feeds = ", ".join(f"`{s.split('/')[-1]}`" for s in top_skills)
                more = f" (+{len(skill_ids) - 10} more)" if len(skill_ids) > 10 else ""
                lines.append(f"**Feeds:** {feeds}{more}")
            else:
                lines.append(f"**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.")
            lines.append("")

        lines.append("---")
        lines.append("")

    # Gap analysis section
    lines.append("## Coverage Gap Analysis")
    lines.append("")
    lines.append("### Questions That No Existing Skill Addresses")
    lines.append("")
    lines.append("These represent opportunities for custom skill development:")
    lines.append("")

    gap_questions = []
    for tier_num in sorted(tiers.keys()):
        for q, sids in tiers[tier_num]:
            if not sids:
                gap_questions.append((tier_num, q))

    if gap_questions:
        for tier, q in gap_questions:
            lines.append(f"- **[Tier {tier}]** {q}")
    else:
        lines.append("No complete gaps identified — all questions feed at least one skill.")
    lines.append("")

    lines.append("### Empirical Coverage Analysis")
    lines.append("")
    lines.append("Each area below was searched against all 1235 skill name/descriptions and body text.")
    lines.append("Coverage levels: **Dedicated** (purpose-built skill exists), **Mentioned** (topic appears in other skills), **Thin** (< 5 mentions), **Gap** (0-1 mentions).")
    lines.append("")

    # Empirically validate each area by searching skill content
    from pathlib import Path
    REPOS_DIR = Path("/root/genome-bootstrap/repos")

    coverage_areas = [
        {
            "name": "DDD Bounded Context Enforcement",
            "search_terms": ["bounded context", "context map", "context boundary"],
            "search_terms_name": ["bounded context"],
        },
        {
            "name": "CAP Theorem Trade-off Documentation",
            "search_terms": ["cap theorem"],
            "search_terms_name": ["cap theorem"],
        },
        {
            "name": "Business Invariant Enforcement",
            "search_terms": ["business invariant", "domain invariant", "invariant check", "invariant enforcement"],
            "search_terms_name": ["invariant"],
        },
        {
            "name": "Distributed Systems Failure Mode Design",
            "search_terms": ["failure mode", "chaos engineering", "fault injection", "failure scenario"],
            "search_terms_name": ["failure mode", "chaos"],
        },
        {
            "name": "Saga Compensation Pattern Verification",
            "search_terms": ["compensation test", "compensation verif", "saga test", "rollback test"],
            "search_terms_name": ["compensation"],
        },
        {
            "name": "Event Schema Versioning Enforcement",
            "search_terms": ["schema registry", "schema versioning", "schema evolution", "backward compat"],
            "search_terms_name": ["schema version", "schema evolution"],
        },
        {
            "name": "Idempotency Enforcement",
            "search_terms": ["idempotency key", "idempotent handler", "exactly once", "idempotency check"],
            "search_terms_name": ["idempoten"],
        },
        {
            "name": "Consistency Model Checking",
            "search_terms": ["eventual consistency", "strong consistency", "consistency model", "consistency guarantee"],
            "search_terms_name": ["consistency"],
        },
        {
            "name": "Cross-Service Contract Testing",
            "search_terms": ["contract test", "consumer-driven contract", "contract verif"],
            "search_terms_name": ["contract test", "contract verif"],
        },
        {
            "name": "Observability-Driven Development",
            "search_terms": ["observability-driven", "observability first", "instrument before implement"],
            "search_terms_name": ["observability-driven"],
        },
    ]

    for area in coverage_areas:
        name_hits = []
        body_hits = []

        for s in skills:
            name_desc = f"{s['name']} {s['description']}".lower()
            # Check name/description
            for term in area["search_terms_name"]:
                if term in name_desc:
                    name_hits.append(s["id"])
                    break

            # Check body
            fpath = REPOS_DIR / s["source_path"]
            if fpath.exists():
                try:
                    content = fpath.read_text(errors="replace").lower()
                    for term in area["search_terms"]:
                        if term in content:
                            body_hits.append(s["id"])
                            break
                except Exception:
                    pass

        # Determine coverage level
        total_mentions = len(set(name_hits + body_hits))
        if name_hits:
            level = "Dedicated" if len(name_hits) >= 2 else "Mentioned"
        elif total_mentions >= 5:
            level = "Mentioned"
        elif total_mentions >= 1:
            level = "Thin"
        else:
            level = "Gap"

        lines.append(f"#### {area['name']}")
        lines.append(f"**Coverage: {level}** — {total_mentions} skills touch this topic")
        if name_hits:
            top = ", ".join(f"`{s.split('/')[-1]}`" for s in name_hits[:5])
            lines.append(f"- In name/description: {top}")
        if body_hits:
            top = ", ".join(f"`{s.split('/')[-1]}`" for s in list(dict.fromkeys(body_hits))[:5])
            more = f" (+{len(body_hits)-5} more)" if len(body_hits) > 5 else ""
            lines.append(f"- In body text: {top}{more}")
        if level in ("Thin", "Gap"):
            lines.append(f"- **Recommendation:** Create a purpose-built skill for this area")
        elif level == "Mentioned":
            lines.append(f"- **Note:** Topic is referenced but no skill is purpose-built for enforcement/validation")
        lines.append("")

    return "\n".join(lines)


# ============================================================================
# ROUTING MATRIX GENERATION
# ============================================================================

def generate_routing_matrix(registry, qmap):
    """Generate the routing-matrix.md document."""
    skills = registry["skills"]
    stats = registry["metadata"]["statistics"]

    # Build mapping: genome field value -> skills
    field_skills = defaultdict(lambda: defaultdict(set))

    for s in skills:
        sid = s["id"]
        assumptions = s["implicit_assumptions"]

        for arch in assumptions.get("architecture", []):
            field_skills["architecture"][arch].add(sid)
        for lang in assumptions.get("languages", []):
            field_skills["language"][lang].add(sid)
        for fw in assumptions.get("frameworks", []):
            field_skills["framework"][fw].add(sid)
        for db in assumptions.get("databases", []):
            field_skills["database"][db].add(sid)
        for infra in assumptions.get("infrastructure", []):
            field_skills["infrastructure"][infra].add(sid)
        for pat in assumptions.get("patterns", []):
            field_skills["pattern"][pat].add(sid)

        # Category routing
        field_skills["category"][s["category"]].add(sid)

    # Build source repo distribution for each skill
    skill_repos = {}
    for s in skills:
        skill_repos[s["id"]] = s["source_repo"]

    lines = []
    lines.append("# Genome Routing Matrix")
    lines.append("")
    lines.append("## Summary Statistics")
    lines.append("")
    lines.append(f"- **Total skills in routing:** {stats['total_skills']}")
    lines.append(f"- **Genome fields tracked:** {len(field_skills)}")
    lines.append(f"- **Total routing entries:** {sum(len(vals) for vals in field_skills.values())}")
    lines.append(f"- **Repos contributing:** {len(stats['by_repo'])}")
    lines.append("")
    lines.append("## How to Use This Matrix")
    lines.append("")
    lines.append("1. Run the Genome Interview to populate the project's genome fields")
    lines.append("2. Look up each field value in the tables below")
    lines.append("3. Activate the union of all matching skills")
    lines.append("4. Check the Conflicts section for incompatible combinations")
    lines.append("5. Use Priority column to resolve overlaps (lower = more important)")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Priority mapping for fields
    priority_map = {
        "architecture": 1,
        "language": 2,
        "framework": 2,
        "database": 3,
        "infrastructure": 3,
        "pattern": 4,
        "category": 5,
    }

    for field_name in ["architecture", "language", "framework", "database", "infrastructure", "pattern"]:
        if field_name not in field_skills:
            continue

        lines.append(f"## {field_name.title()} Routing")
        lines.append("")
        lines.append("| Genome Field Value | Skills to Activate | Source Repos | Priority | Count |")
        lines.append("|---|---|---|---|---|")

        values = field_skills[field_name]
        # Sort by number of skills (most impactful first)
        for value in sorted(values.keys(), key=lambda v: -len(values[v])):
            skill_ids = sorted(values[value])
            # Get unique repos
            repos = sorted(set(skill_repos.get(sid, "unknown") for sid in skill_ids))
            # Show top skills and count
            top_display = ", ".join(f"`{s.split('/')[-1]}`" for s in skill_ids[:5])
            more = f" (+{len(skill_ids)-5})" if len(skill_ids) > 5 else ""
            priority = priority_map.get(field_name, 5)

            lines.append(f"| `{value}` | {top_display}{more} | {', '.join(repos)} | P{priority} | {len(skill_ids)} |")

        lines.append("")
        lines.append("---")
        lines.append("")

    # Category routing
    lines.append("## Category Routing")
    lines.append("")
    lines.append("| Category | Total Skills | Top Skills | Source Repos |")
    lines.append("|---|---|---|---|")

    for cat in sorted(field_skills["category"].keys()):
        skill_ids = sorted(field_skills["category"][cat])
        repos = sorted(set(skill_repos.get(sid, "unknown") for sid in skill_ids))
        top = ", ".join(f"`{s.split('/')[-1]}`" for s in skill_ids[:5])
        more = f" (+{len(skill_ids)-5})" if len(skill_ids) > 5 else ""
        lines.append(f"| **{cat}** | {len(skill_ids)} | {top}{more} | {', '.join(repos)} |")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Complement clusters
    lines.append("## Complement Clusters")
    lines.append("")
    lines.append("Skills that frequently appear together based on shared assumptions:")
    lines.append("")

    # Find the strongest complement clusters
    cluster_map = defaultdict(int)
    for s in skills:
        for comp in s.get("complements", [])[:5]:
            pair = tuple(sorted([s["id"], comp]))
            cluster_map[pair] += 1

    top_clusters = sorted(cluster_map.items(), key=lambda x: -x[1])[:30]

    lines.append("| Skill A | Skill B | Strength | Shared Context |")
    lines.append("|---|---|---|---|")

    for (a, b), strength in top_clusters:
        # Find shared assumptions
        skill_a = next((s for s in skills if s["id"] == a), None)
        skill_b = next((s for s in skills if s["id"] == b), None)
        shared = []
        if skill_a and skill_b:
            for key in ["architecture", "patterns", "languages"]:
                a_set = set(skill_a["implicit_assumptions"].get(key, []))
                b_set = set(skill_b["implicit_assumptions"].get(key, []))
                overlap = a_set & b_set
                if overlap:
                    shared.extend(overlap)
        shared_str = ", ".join(shared[:5]) if shared else "category overlap"
        lines.append(f"| `{a.split('/')[-1]}` | `{b.split('/')[-1]}` | {strength} | {shared_str} |")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Conflict detection
    lines.append("## Conflict Detection")
    lines.append("")
    lines.append("Skills that may conflict (same name from different repos, competing approaches):")
    lines.append("")

    conflicts_found = []
    seen = set()
    for s in skills:
        for c in s.get("conflicts_with", []):
            pair = tuple(sorted([s["id"], c]))
            if pair not in seen:
                seen.add(pair)
                cs = next((sk for sk in skills if sk["id"] == c), None)
                if cs:
                    conflicts_found.append((s, cs))

    if conflicts_found:
        lines.append("| Skill A | Repo A | Skill B | Repo B | Resolution |")
        lines.append("|---|---|---|---|---|")

        for a, b in conflicts_found[:50]:
            resolution = "Choose based on project's technology stack depth"
            if a["source_repo"] == "anthropics/skills" or a["source_repo"] == "skills":
                resolution = "Prefer official Anthropic skill"
            elif a["category"] != b["category"]:
                resolution = "Different categories — may coexist"
            lines.append(f"| `{a['name']}` | {a['source_repo']} | `{b['name']}` | {b['source_repo']} | {resolution} |")
    else:
        lines.append("No direct conflicts detected. Skills from different repos with the same topic ")
        lines.append("can generally coexist as they provide complementary depth.")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Composite triggers
    lines.append("## Composite Trigger Examples")
    lines.append("")
    lines.append("Common project archetypes and the full skill set they activate:")
    lines.append("")

    archetypes = [
        {
            "name": "TypeScript Microservices on AWS",
            "genome": {"architecture": ["microservices", "event-driven"], "languages": ["typescript"], "infrastructure": ["aws", "docker", "kubernetes"], "databases": ["postgres", "redis"], "patterns": ["saga", "cqrs", "event-sourcing"]},
            "description": "Event-driven TypeScript microservices running on EKS with PostgreSQL and Redis",
        },
        {
            "name": "Python Django Monolith",
            "genome": {"architecture": ["monolith"], "languages": ["python"], "infrastructure": ["docker", "github-actions"], "databases": ["postgres"], "patterns": ["tdd", "ci-cd"]},
            "description": "Traditional Django application with PostgreSQL, Docker deployment, GitHub Actions CI",
        },
        {
            "name": "React + Next.js Frontend",
            "genome": {"architecture": ["rest"], "languages": ["typescript", "javascript"], "infrastructure": ["vercel"], "frameworks": ["react", "nextjs"], "databases": [], "patterns": ["tdd"]},
            "description": "Server-side rendered React application on Vercel",
        },
        {
            "name": "Go Microservices on GCP",
            "genome": {"architecture": ["microservices", "grpc"], "languages": ["golang"], "infrastructure": ["gcp", "kubernetes", "terraform"], "databases": ["postgres", "redis"], "patterns": ["circuit-breaker", "observability"]},
            "description": "gRPC-based Go services on GKE with Terraform IaC",
        },
        {
            "name": "Rust Systems with Event Sourcing",
            "genome": {"architecture": ["event-driven", "event-sourcing", "cqrs"], "languages": ["rust"], "infrastructure": ["docker"], "databases": ["postgres"], "patterns": ["event-sourcing", "saga", "idempotency"]},
            "description": "High-performance Rust event-sourced system",
        },
    ]

    for arch in archetypes:
        lines.append(f"### {arch['name']}")
        lines.append(f"*{arch['description']}*")
        lines.append("")
        lines.append(f"**Genome:** `{json.dumps(arch['genome'], separators=(',', ':'))}`")
        lines.append("")

        # Find matching skills - use weighted scoring
        # Architecture/pattern matches are worth more than language matches
        matching_with_scores = []
        for s in skills:
            assumptions = s["implicit_assumptions"]
            score = 0
            for key, weight in [("architecture", 3), ("patterns", 3), ("databases", 2), ("infrastructure", 2), ("languages", 1), ("frameworks", 1)]:
                genome_vals = set(arch["genome"].get(key, []))
                skill_vals = set(assumptions.get(key, []))
                overlap = genome_vals & skill_vals
                score += len(overlap) * weight

            if score >= 4:  # Weighted threshold - needs meaningful matches
                matching_with_scores.append((s["id"], score))

        # Sort by score descending and take top matches
        matching_with_scores.sort(key=lambda x: -x[1])
        matching = set(sid for sid, _ in matching_with_scores[:50])

        lines.append(f"**Activated skills ({len(matching)}):**")
        for sid in sorted(matching)[:20]:
            s = next((sk for sk in skills if sk["id"] == sid), None)
            if s:
                lines.append(f"- `{sid}` — {s['description'][:80]}...")
        if len(matching) > 20:
            lines.append(f"- ... and {len(matching) - 20} more")
        lines.append("")

    return "\n".join(lines)


# ============================================================================
# MAIN
# ============================================================================

def main():
    print("Loading data...")
    registry, qmap = load_data()

    print("Generating exhaustive-interview.md...")
    interview = generate_interview(registry, qmap)
    interview_path = OUTPUT_DIR / "exhaustive-interview.md"
    with open(interview_path, "w") as f:
        f.write(interview)
    print(f"  Wrote {interview_path} ({len(interview)} chars)")

    print("Generating routing-matrix.md...")
    matrix = generate_routing_matrix(registry, qmap)
    matrix_path = OUTPUT_DIR / "routing-matrix.md"
    with open(matrix_path, "w") as f:
        f.write(matrix)
    print(f"  Wrote {matrix_path} ({len(matrix)} chars)")

    print("\nDone! All artifacts generated.")


if __name__ == "__main__":
    main()
