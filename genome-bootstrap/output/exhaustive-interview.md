# Exhaustive Genome Interview

## Summary Statistics

- **Total skills analyzed:** 1235
- **Skills per category:** data: 244, ai-ml: 214, language: 195, frontend: 155, workflow: 125, infra: 97, quality: 85, security: 76, architecture: 42, other: 2
- **Total unique questions:** 67
- **Questions from extraction:** 34
- **Additional inferred questions:** 33
- **Repos analyzed:** 9
- **Coverage: ** Every question maps to at least one skill activation trigger

## How This Interview Works

This interview is designed to be administered progressively. Tier 1 is always asked.
Subsequent tiers are triggered based on answers to previous tiers.
Each question annotates which skills it feeds, enabling precise skill activation.

---

## Tier 1: Universal (Every Project)

**Trigger:** Always asked for every project.

### Q1.1: What are the primary programming languages and their versions?

**Feeds:** `agent-skills`, `agents`, `ai-assistant`, `ai-engineer`, `airflow-dag-patterns`, `android-navigation`, `api-design-principles`, `api-mock`, `architect-review`, `architecture` (+284 more)

### Q1.2: What web framework(s) are used and what version?

**Feeds:** `accessibility-compliance`, `accessibility-patterns`, `agent-skills`, `agents`, `angular-migration`, `animation-libraries`, `api-design-principles`, `api-mock`, `architecture-patterns`, `backend-architect` (+162 more)

### Q1.3: What are the SLA/SLO requirements?

**Feeds:** `argocd-setup`, `aws-modules`, `backtesting-frameworks`, `bash-defensive-patterns`, `c4-architecture`, `c4-container`, `chart-structure`, `cloud-architect`, `cost-optimization`, `cost-optimize` (+69 more)

### Q1.4: What is the deployment strategy (blue-green, canary, rolling)?

**Feeds:** `argocd-setup`, `aws-modules`, `backtesting-frameworks`, `bash-defensive-patterns`, `c4-architecture`, `c4-container`, `chart-structure`, `cloud-architect`, `cost-optimization`, `cost-optimize` (+69 more)

### Q1.5: What is the target test coverage?

**Feeds:** `ai-review`, `anti-reversing-techniques`, `bats-testing-patterns`, `code-review-excellence`, `code-reviewer`, `csharp-pro`, `debugger`, `error-detective`, `full-review`, `general` (+58 more)

### Q1.6: What is the testing philosophy (TDD, BDD, test-after)?

**Feeds:** `ai-review`, `anti-reversing-techniques`, `bats-testing-patterns`, `code-review-excellence`, `code-reviewer`, `csharp-pro`, `debugger`, `error-detective`, `full-review`, `general` (+58 more)

### Q1.7: What are the primary technologies in use?

**Feeds:** `legal-advisor`, `annotate`, `bisect`, `create-activity`, `create-cron`, `create-thread`, `diagram`, `doc-gen`, `evaluate`, `find-dead-code` (+22 more)

### Q1.8: What is the overall architecture style of the project?

**Feeds:** `legal-advisor`, `annotate`, `bisect`, `create-activity`, `create-cron`, `create-thread`, `diagram`, `doc-gen`, `evaluate`, `find-dead-code` (+22 more)

### Q1.9: What is the project's primary business domain?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q1.10: Is this a greenfield project or does it have legacy components?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q1.11: How large is the development team and how is it structured?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q1.12: What is the monorepo vs polyrepo strategy?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q1.13: What package manager(s) are used?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

---

## Tier 2: Domain Architecture (Non-Monolith / High Domain Complexity)

**Trigger:** Triggered when: `architecture != monolith` OR `domain_complexity >= moderate` OR `service_count > 1`

### Q2.1: What are the service boundaries and how do services communicate?

**Feeds:** `agent-skills`, `agents`, `ai-engineer`, `ai-review`, `architect-review`, `architecture`, `architecture-decision-records`, `architecture-patterns`, `async-python-patterns`, `backend-architect` (+93 more)

### Q2.2: What are the bounded contexts and how are they mapped?

**Feeds:** `agent-skills`, `ai-review`, `api-design-principles`, `architect-review`, `architecture-patterns`, `backend-architect`, `dapper-patterns`, `database-architect`, `dotnet-architect`, `dotnet-backend-patterns` (+19 more)

### Q2.3: What domain complexity level applies (simple CRUD, moderate domain, complex DDD)?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q2.4: Are there any shared libraries or internal packages between services?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q2.5: What API style is used for service-to-service communication (REST, gRPC, GraphQL)?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q2.6: How is cross-cutting concerns (auth, logging, tracing) handled across domains?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q2.7: What is the data ownership model (service-owned, shared, federated)?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

---

## Tier 3: Distributed Systems (Microservices / Event-Driven / Multi-DB)

**Trigger:** Triggered when: `architecture IN (microservices, event-driven)` OR `database_count > 1` OR `messaging != none`

### Q3.1: How is service discovery handled?

**Feeds:** `agent-skills`, `agents`, `ai-review`, `architect-review`, `architecture`, `architecture-decision-records`, `architecture-patterns`, `async-python-patterns`, `backend-architect`, `c4-container` (+77 more)

### Q3.2: What messaging/event platform is used (Kafka, RabbitMQ, SQS, NATS)?

**Feeds:** `agent-skills`, `agents`, `ai-review`, `architect-review`, `architecture`, `architecture-decision-records`, `architecture-patterns`, `async-python-patterns`, `backend-architect`, `c4-container` (+77 more)

### Q3.3: What are the compensation/rollback strategies for failed transactions?

**Feeds:** `agent-skills`, `agent-type-selection`, `agents`, `ai-engineer`, `airflow-dag-patterns`, `animation-libraries`, `architect-review`, `architecture`, `backend-architect`, `bash-defensive-patterns` (+76 more)

### Q3.4: What saga pattern is used (choreography vs orchestration)?

**Feeds:** `agent-skills`, `agent-type-selection`, `agents`, `ai-engineer`, `airflow-dag-patterns`, `animation-libraries`, `architect-review`, `architecture`, `backend-architect`, `bash-defensive-patterns` (+76 more)

### Q3.5: How are event schemas versioned?

**Feeds:** `agent-skills`, `agents`, `architect-review`, `architecture-decision-records`, `backend-architect`, `cloud-architect`, `compliance-check`, `database-architect`, `database-optimizer`, `devops-troubleshooter` (+19 more)

### Q3.6: What event store technology is used?

**Feeds:** `agent-skills`, `agents`, `architect-review`, `architecture-decision-records`, `backend-architect`, `cloud-architect`, `compliance-check`, `database-architect`, `database-optimizer`, `devops-troubleshooter` (+19 more)

### Q3.7: What consistency model does the system require (strong vs eventual)?

**Feeds:** `agent-skills`, `agents`, `architect-review`, `architecture-decision-records`, `backend-architect`, `cloud-architect`, `cqrs-implementation`, `database-architect`, `database-optimizer`, `devops-troubleshooter` (+17 more)

### Q3.8: What are the CAP theorem trade-offs chosen for each service?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.9: How is distributed tracing implemented across services?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.10: What is the event ordering guarantee (per-partition, global, none)?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.11: What idempotency strategy is used for event handlers?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.12: What is the failure recovery strategy for each critical service?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.13: How are distributed system failure modes documented?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.14: What circuit breaker configuration is used?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q3.15: How is data consistency maintained across service boundaries?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

---

## Tier 4: API & Data Layer (APIs or Databases)

**Trigger:** Triggered when: `has_apis = true` OR `database_count >= 1`

### Q4.1: What CI/CD platform and pipeline structure is used?

**Feeds:** `accessibility-audit`, `accessibility-expert`, `agent-skills`, `agents`, `ai-assistant`, `ai-engineer`, `ai-review`, `airflow-dag-patterns`, `api-documenter`, `api-mock` (+507 more)

### Q4.2: What authentication/authorization system is used?

**Feeds:** `agent-skills`, `agents`, `ai-engineer`, `ai-review`, `anti-reversing-techniques`, `api-design-checklist`, `api-documenter`, `architect-review`, `architecture-decision-records`, `argocd-setup` (+298 more)

### Q4.3: What caching strategy and technology is used?

**Feeds:** `agent-skills`, `ai-assistant`, `ai-engineer`, `api-design-checklist`, `architect-review`, `architecture-decision-records`, `architecture-patterns`, `arm-cortex-expert`, `backend-architect`, `bash-defensive-patterns` (+272 more)

### Q4.4: What database(s) are used and what ORM/query builder?

**Feeds:** `accessibility-compliance`, `accessibility-expert`, `agent-skills`, `ai-assistant`, `ai-engineer`, `angular-migration`, `animation-libraries`, `api-documenter`, `architect-review`, `architecture-decision-records` (+268 more)

### Q4.5: What are the data retention requirements?

**Feeds:** `airflow-dag-patterns`, `api-design-checklist`, `architecture-decision-records`, `async-python-patterns`, `binary-analysis-patterns`, `c-pro`, `changelog-automation`, `code-migrate`, `color-systems`, `config-validate` (+218 more)

### Q4.6: What is the data volume and growth rate?

**Feeds:** `airflow-dag-patterns`, `api-design-checklist`, `architecture-decision-records`, `async-python-patterns`, `binary-analysis-patterns`, `c-pro`, `changelog-automation`, `code-migrate`, `color-systems`, `config-validate` (+218 more)

### Q4.7: Is there a polyglot persistence strategy? What data goes where?

**Feeds:** `architecture-decision-records`, `architecture-patterns`, `async-python-patterns`, `backend-architect`, `c4-container`, `data-engineer`, `data-scientist`, `database-admin`, `database-architect`, `database-migration` (+63 more)

### Q4.8: What API versioning strategy is used?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q4.9: What rate limiting strategy protects APIs?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q4.10: How is API documentation maintained (OpenAPI, GraphQL schema)?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q4.11: What database migration strategy is used?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q4.12: What is the read/write ratio and query patterns?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q4.13: Are there any data lake or analytics pipelines?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

---

## Tier 5: Quality & Operations (Always, Depth Varies)

**Trigger:** Always asked. Depth scales with `team_size` and `deployment_frequency`.

### Q5.1: What cloud provider and which specific services are used?

**Feeds:** `accessibility-audit`, `accessibility-compliance`, `accessibility-expert`, `agent-skills`, `agents`, `ai-engineer`, `ai-review`, `airflow-dag-patterns`, `android-navigation`, `angular-migration` (+583 more)

### Q5.2: What observability stack is deployed (logging, metrics, tracing)?

**Feeds:** `agent-skills`, `agents`, `ai-assistant`, `ai-engineer`, `ai-review`, `airflow-dag-patterns`, `anti-reversing-techniques`, `api-design-checklist`, `api-mock`, `architect-review` (+320 more)

### Q5.3: What Kubernetes distribution and version is used?

**Feeds:** `agent-skills`, `agents`, `ai-assistant`, `ai-engineer`, `airflow-dag-patterns`, `api-documenter`, `api-mock`, `architect-review`, `architecture`, `argocd-setup` (+248 more)

### Q5.4: What IaC tool manages the infrastructure?

**Feeds:** `agent-skills`, `agents`, `ai-assistant`, `airflow-dag-patterns`, `angular-migration`, `architect-review`, `architecture`, `aws-modules`, `backend-architect`, `c4-architecture` (+165 more)

### Q5.5: What are the browser/device support requirements?

**Feeds:** `accessibility-audit`, `accessibility-compliance`, `accessibility-expert`, `accessibility-patterns`, `android-navigation`, `aria-patterns`, `bazel-build-optimization`, `billing-automation`, `breakpoint-strategies`, `business-analyst` (+140 more)

### Q5.6: What frontend framework and component library is used?

**Feeds:** `accessibility-audit`, `accessibility-compliance`, `accessibility-expert`, `accessibility-patterns`, `android-navigation`, `aria-patterns`, `bazel-build-optimization`, `billing-automation`, `breakpoint-strategies`, `business-analyst` (+140 more)

### Q5.7: What compliance requirements apply (SOC2, HIPAA, PCI-DSS, GDPR)?

**Feeds:** `attack-tree-construction`, `auth-implementation-patterns`, `backend-security-coder`, `bash-pro`, `code-reviewer`, `compliance-check`, `data-driven-feature`, `deps-audit`, `firmware-analyst`, `frontend-security-coder` (+60 more)

### Q5.8: What is the threat model for this system?

**Feeds:** `attack-tree-construction`, `auth-implementation-patterns`, `backend-security-coder`, `bash-pro`, `code-reviewer`, `compliance-check`, `data-driven-feature`, `deps-audit`, `firmware-analyst`, `frontend-security-coder` (+60 more)

### Q5.9: What static analysis tools are configured?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q5.10: What is the incident response process?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q5.11: What monitoring alerts are configured and what are their thresholds?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q5.12: What is the rollback strategy for failed deployments?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q5.13: What security scanning is part of the CI pipeline?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

---

## Tier 6: AI Delegation (Always, Brief)

**Trigger:** Always asked. Brief section to establish AI delegation boundaries.

### Q6.1: What ML framework is used (PyTorch, TensorFlow, scikit-learn)?

**Feeds:** `agent-skills`, `agent-type-selection`, `ai-assistant`, `ai-engineer`, `chain-of-thought`, `code-explain`, `context-manager`, `context-restore`, `context-save`, `cpp-pro` (+200 more)

### Q6.2: What is the model serving strategy?

**Feeds:** `agent-skills`, `agent-type-selection`, `ai-assistant`, `ai-engineer`, `chain-of-thought`, `code-explain`, `context-manager`, `context-restore`, `context-save`, `cpp-pro` (+200 more)

### Q6.3: What AI/ML models are used in the system (if any)?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q6.4: Are there LLM integrations that need prompt management?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q6.5: What is the preference for AI-assisted code generation scope?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

### Q6.6: What review/approval process applies to AI-generated code?

**Feeds:** Gap question — no existing skill directly addresses this. Candidate for custom skill.

---

## Coverage Gap Analysis

### Questions That No Existing Skill Addresses

These represent opportunities for custom skill development:

- **[Tier 1]** What is the project's primary business domain?
- **[Tier 1]** Is this a greenfield project or does it have legacy components?
- **[Tier 1]** How large is the development team and how is it structured?
- **[Tier 1]** What is the monorepo vs polyrepo strategy?
- **[Tier 1]** What package manager(s) are used?
- **[Tier 2]** What domain complexity level applies (simple CRUD, moderate domain, complex DDD)?
- **[Tier 2]** Are there any shared libraries or internal packages between services?
- **[Tier 2]** What API style is used for service-to-service communication (REST, gRPC, GraphQL)?
- **[Tier 2]** How is cross-cutting concerns (auth, logging, tracing) handled across domains?
- **[Tier 2]** What is the data ownership model (service-owned, shared, federated)?
- **[Tier 3]** What are the CAP theorem trade-offs chosen for each service?
- **[Tier 3]** How is distributed tracing implemented across services?
- **[Tier 3]** What is the event ordering guarantee (per-partition, global, none)?
- **[Tier 3]** What idempotency strategy is used for event handlers?
- **[Tier 3]** What is the failure recovery strategy for each critical service?
- **[Tier 3]** How are distributed system failure modes documented?
- **[Tier 3]** What circuit breaker configuration is used?
- **[Tier 3]** How is data consistency maintained across service boundaries?
- **[Tier 4]** What API versioning strategy is used?
- **[Tier 4]** What rate limiting strategy protects APIs?
- **[Tier 4]** How is API documentation maintained (OpenAPI, GraphQL schema)?
- **[Tier 4]** What database migration strategy is used?
- **[Tier 4]** What is the read/write ratio and query patterns?
- **[Tier 4]** Are there any data lake or analytics pipelines?
- **[Tier 5]** What static analysis tools are configured?
- **[Tier 5]** What is the incident response process?
- **[Tier 5]** What monitoring alerts are configured and what are their thresholds?
- **[Tier 5]** What is the rollback strategy for failed deployments?
- **[Tier 5]** What security scanning is part of the CI pipeline?
- **[Tier 6]** What AI/ML models are used in the system (if any)?
- **[Tier 6]** Are there LLM integrations that need prompt management?
- **[Tier 6]** What is the preference for AI-assisted code generation scope?
- **[Tier 6]** What review/approval process applies to AI-generated code?

### Empirical Coverage Analysis

Each area below was searched against all 1235 skill name/descriptions and body text.
Coverage levels: **Dedicated** (purpose-built skill exists), **Mentioned** (topic appears in other skills), **Thin** (< 5 mentions), **Gap** (0-1 mentions).

#### DDD Bounded Context Enforcement
**Coverage: Mentioned** — 11 skills touch this topic
- In body text: `microservices-patterns`, `architecture-patterns`, `architect-review`, `backend-architect`, `ai-review` (+15 more)
- **Note:** Topic is referenced but no skill is purpose-built for enforcement/validation

#### CAP Theorem Trade-off Documentation
**Coverage: Thin** — 4 skills touch this topic
- In body text: `architect-review`, `devops-troubleshooter`, `backend-architect`, `database-architect` (+9 more)
- **Recommendation:** Create a purpose-built skill for this area

#### Business Invariant Enforcement
**Coverage: Thin** — 1 skills touch this topic
- In body text: `haskell-developer`
- **Recommendation:** Create a purpose-built skill for this area

#### Distributed Systems Failure Mode Design
**Coverage: Mentioned** — 65 skills touch this topic
- In name/description: `chaos-engineer`
- In body text: `parallel-debugging`, `istio-traffic-management`, `python-error-handling`, `prompt-engineering-patterns`, `postmortem-writing` (+87 more)
- **Note:** Topic is referenced but no skill is purpose-built for enforcement/validation

#### Saga Compensation Pattern Verification
**Coverage: Mentioned** — 3 skills touch this topic
- In name/description: `team-composition-analysis`
- In body text: `saga-orchestration`, `deps-upgrade`
- **Note:** Topic is referenced but no skill is purpose-built for enforcement/validation

#### Event Schema Versioning Enforcement
**Coverage: Mentioned** — 48 skills touch this topic
- In name/description: `etl-specialist`
- In body text: `microservices-patterns`, `event-store-design`, `cqrs-implementation`, `workflow-orchestration-patterns`, `database-migration` (+61 more)
- **Note:** Topic is referenced but no skill is purpose-built for enforcement/validation

#### Idempotency Enforcement
**Coverage: Mentioned** — 11 skills touch this topic
- In body text: `workflow-orchestration-patterns`, `python-background-jobs`, `stripe-integration`, `rest-best-practices`, `payment-integration` (+6 more)
- **Note:** Topic is referenced but no skill is purpose-built for enforcement/validation

#### Consistency Model Checking
**Coverage: Dedicated** — 25 skills touch this topic
- In name/description: `visual-design-foundations`, `conductor-validator`, `theming-architecture`, `event-sourcing-architect`, `workflow-automate`
- In body text: `microservices-patterns`, `cqrs-implementation`, `projection-patterns`, `architecture-decision-records`, `architect-review` (+25 more)

#### Cross-Service Contract Testing
**Coverage: Dedicated** — 17 skills touch this topic
- In name/description: `testing-strategies`, `verify-contract`, `create-contract`
- In body text: `web3-testing`, `code-reviewer`, `test-automator`, `terraform-specialist`, `backend-architect` (+29 more)

#### Observability-Driven Development
**Coverage: Thin** — 2 skills touch this topic
- In body text: `smart-debug`, `incident-responder`
- **Recommendation:** Create a purpose-built skill for this area
