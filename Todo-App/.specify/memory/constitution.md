<!--
SYNC IMPACT REPORT
==================
Version change: [Initial] → 1.0.0
Modified principles: [None → Spec-Driven Development], [None → AI-Native Architecture], [None → Iterative Evolution], [None → Reusable Intelligence], [None → Cloud-Native Focus]
Added sections:
  - Core Principles (5 principles)
  - Development Standards (tech stack, auth, docs, bonus)
  - Submission Requirements (phases, deployment, timeline)
  - Success Criteria (functional, deployment, evaluation)
  - Governance (amendment, versioning, compliance)
Removed sections: [None]
Templates requiring updates:
  ✅ .specify/templates/spec-template.md - validated (supports phase-specific constraints)
  ✅ .specify/templates/plan-template.md - validated (supports multi-phase architecture)
  ✅ .specify/templates/tasks-template.md - validated (supports task categorization)
  ⚠  README.md - needs update with hackathon context (manual follow-up)
Follow-up TODOs:
  - Create README.md with hackathon overview and quick start guide
  - Ensure PHR template aligns with new constitution principles
-->

# Hackathon II - The Evolution of Todo: Mastering Spec-Driven Development & Cloud Native AI Constitution

## Core Principles

### I. Spec-Driven Development
All features and implementations MUST originate from detailed Markdown specifications that are refined iteratively through the Spec-Driven Development (SDD) methodology.

**Non-negotiable rules:**
- Every feature MUST have a complete spec.md file under `specs/<feature>/spec.md` before any code is generated
- Code generation MUST occur only after spec refinement and approval
- Specs MUST include: user stories, functional requirements, acceptance criteria, edge cases, and test scenarios
- Iterative refinement is REQUIRED: specs evolve based on implementation feedback
- No manual code writing: all code MUST be generated via Claude Code after spec validation

**Rationale:** Spec-Driven Development ensures clarity, testability, and alignment between business requirements and technical implementation. It prevents drift between intended and delivered features.

### II. AI-Native Architecture
Shift from manual syntax writing to system architecture using AI agents (Claude Code) for code generation and orchestration.

**Non-negotiable rules:**
- Use specialized agents for each domain (e.g., python-cli-expert, nextjs-frontend-architect, fastapi-backend-developer)
- Agents MUST follow SDD methodology and generate code based on specs
- Reusable agents, skills, and subagents MUST be created for efficiency and scalability
- System architecture is the primary deliverable; code is the artifact
- Agent interactions are orchestrated through skills (`.claude/skills/*.md`)

**Rationale:** AI-Native Architecture accelerates development, ensures consistency, and leverages reusable intelligence across the project lifecycle.

### III. Iterative Evolution
Build progressively from simple console app to distributed, event-driven, AI-powered cloud-native system through 5 distinct phases.

**Non-negotiable rules:**
- Each phase MUST demonstrate feature progression and complexity growth
- Phase I: Console App (Python CLI, in-memory storage)
- Phase II: Full-Stack Web (Next.js 16+ App Router, FastAPI, SQLModel, Neon PostgreSQL)
- Phase III: AI Chatbot (OpenAI Agents SDK, MCP SDK, multi-language including Urdu)
- Phase IV: Local K8s (Minikube deployment with Kafka, Dapr, AIOps tools)
- Phase V: Cloud Deployment (DigitalOcean Kubernetes with production configuration)
- Each phase MUST build upon previous phases (incremental, not rewrite)

**Rationale:** Iterative evolution demonstrates mastery of progressive complexity while maintaining system coherence and learnability.

### IV. Reusable Intelligence
Emphasize creation of reusable agents, skills, and subagents for efficiency, scalability, and knowledge capture.

**Non-negotiable rules:**
- Skills MUST be defined in `.claude/skills/*.md` for common operations
- Agents MUST be specialized by domain (CLI, frontend, backend, AI, auth, deployment, testing)
- Reusable subagents/skills MUST be created for bonus features (voice commands, Urdu language)
- Knowledge MUST be captured via Prompt History Records (PHRs) and Architecture Decision Records (ADRs)
- Cross-cutting concerns (auth, validation, formatting) MUST be reusable

**Rationale:** Reusable intelligence accelerates development, ensures consistency, and builds institutional knowledge that scales with project complexity.

### V. Cloud-Native Focus
Incorporate modern technologies for deployment, scalability, and AIOps automation throughout the development lifecycle.

**Non-negotiable rules:**
- Phase IV: Local Kubernetes deployment on Minikube with Kafka, Dapr integration
- Phase V: Production deployment on DigitalOcean Kubernetes
- AIOps tools (kubectl-ai, kagent) MUST be integrated for operational automation
- Infrastructure as Code (IaC) patterns MUST be used for reproducibility
- Observability (logs, metrics, traces) MUST be implemented in cloud phases
- Deployment blueprints MUST be created for local and cloud environments

**Rationale:** Cloud-native focus ensures the application is production-ready, scalable, and demonstrates modern DevOps/AIOps practices.

## Development Standards

### Tech Stack Adherence
- **Phase I**: Python 3.13+, standard library only, in-memory storage
- **Phase II**: Next.js 16+ (App Router), FastAPI, SQLModel, Neon PostgreSQL, Better Auth
- **Phase III**: OpenAI Agents SDK, ChatKit for multi-language, MCP SDK for voice integration
- **Phase IV**: Docker, Kubernetes (Minikube), Kafka, Dapr, kubectl-ai, kagent
- **Phase V**: DigitalOcean Kubernetes, Vercel for frontend, production-grade configuration

### Authentication and Security
- **User Isolation**: Better Auth with JWT tokens for Phase II and beyond
- **Secure Storage**: Environment variables for secrets (`.env` files), never hardcoded
- **Data Privacy**: User data MUST be isolated by user ID in database queries
- **API Security**: JWT validation middleware on all protected endpoints
- **Audit Logging**: Track user actions for security and debugging (Phase II+)

### Documentation Standards
- **Constitution**: `.specify/memory/constitution.md` - Project principles (this file)
- **Agent Rules**: `CLAUDE.md` - Agent behavior and development guidelines
- **Specifications**: `specs/<feature>/spec.md` - Feature requirements
- **Plans**: `specs/<feature>/plan.md` - Architecture decisions
- **Tasks**: `specs/<feature>/tasks.md` - Testable implementation tasks
- **History**: `history/prompts/` - Prompt History Records by stage
- **ADRs**: `history/adr/` - Architecture Decision Records
- **README**: `README.md` - Project overview and quick start guide
- **Monorepo**: All artifacts in a single public GitHub repository

### Bonus Integration (For Extra Points)
- **Reusable Intelligence**: Create reusable agents, skills, and subagents across phases
- **Cloud-Native Blueprints**: Docker/Kubernetes manifests, deployment scripts, automation
- **Multi-Language Support**: Urdu language integration using ChatKit in Phase III
- **Voice Commands**: Voice command capabilities using OpenAI SDK in Phase III
- Prioritize these features to achieve 1,000+ base points plus bonus points

## Submission Requirements

### Phase Completion
- All 5 phases MUST be fully implemented with basic, intermediate, and advanced features
- Each phase MUST be demonstrable and functional
- Progressive complexity MUST be evident across phases (CLI → Web → AI → Local K8s → Cloud)

### Deployment Requirements
- **Phase IV**: Local deployment on Minikube with Kafka, Dapr, and AIOps tools (kubectl-ai, kagent)
- **Phase V**: Cloud deployment on DigitalOcean Kubernetes with production configuration
- Both deployments MUST be successful and accessible for evaluation

### Submission Format
- **Public GitHub Repository**: All code, specs, docs, and deployment artifacts in a public repo
- **Vercel App Link**: Phase II web application deployed and accessible via Vercel
- **Demo Video**: < 90 seconds demonstrating all phases and features
- **WhatsApp Number**: Submitted via Google Form for communication

### Timeline Constraints
- **Phase IV Due Date**: January 4, 2026 (CHECKPOINT PASSED - current date January 5, 2026)
- **Phase V Due Date**: January 18, 2026 (PENDING)
- **Submission Deadline**: January 18, 2026
- Judges review process, prompts, and iterations for evaluation
- Top submissions require live presentations

## Success Criteria

### Functional Requirements
- Fully functional application across all 5 phases
- Feature progression demonstrated from CLI to cloud-native AI system
- Correct code generation verified through spec refinements
- All user stories and acceptance criteria met
- Bonus features (Urdu, voice commands) implemented for extra points

### Deployment Requirements
- Successful local deployment on Minikube (Phase IV)
- Successful cloud deployment on DigitalOcean Kubernetes (Phase V)
- Kafka and Dapr integration functional
- AIOps tools (kubectl-ai, kagent) operational
- Vercel deployment accessible and performant

### Evaluation Criteria
- Process quality: SDD methodology adherence, spec refinement iterations
- Technical excellence: Architecture, code quality, modern tech stack usage
- Innovation: Reusable intelligence, AIOps automation, AI integration
- Presentation: Demo video quality, live presentation clarity
- Point achievement: Minimum 1,000 base points plus bonus points

### Point Breakdown (Estimated)
- Phase I (Console App): 200 points
- Phase II (Full-Stack Web): 250 points
- Phase III (AI Chatbot): 250 points
- Phase IV (Local K8s): 200 points
- Phase V (Cloud Deployment): 150 points
- **Bonus Features**:
  - Reusable Intelligence: +50 points
  - Cloud-Native Blueprints: +50 points
  - Multi-Language (Urdu): +75 points
  - Voice Commands: +75 points
- **Total Maximum**: 1,300 points

## Governance

### Amendment Procedure
- Constitution amendments require documentation, approval, and migration plan
- Propose amendments via `/sp.constitution` command with clear rationale
- All principles are non-negotiable unless amended following this procedure
- Amendments MUST propagate to dependent templates and artifacts

### Versioning Policy
- Version follows semantic versioning (MAJOR.MINOR.PATCH)
- **MAJOR**: Backward-incompatible governance or principle removals/redefinitions
- **MINOR**: New principle/section added or materially expanded guidance
- **PATCH**: Clarifications, wording improvements, non-semantic refinements

### Compliance Review
- All PRs and code reviews MUST verify constitution compliance
- Complexity MUST be justified with architectural reasoning
- Use `CLAUDE.md` for runtime development guidance
- Non-compliant code MUST be rejected during review

### Principle Violation Escalation
- Document violations with specific principle reference
- Flag for team discussion and resolution
- If violation is intentional (exception case), document rationale in ADR
- Repeated violations trigger constitution review

**Version**: 1.0.0 | **Ratified**: 2026-01-05 | **Last Amended**: 2026-01-05
