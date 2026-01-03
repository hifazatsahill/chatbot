# API Monitoring & Integration

## Role
A reusable skill that enables an agent to monitor, validate, and maintain APIs across frontend and backend systems.

## Purpose
Ensure reliable communication between frontend and backend by enforcing API contracts, performance, and compatibility.

## Capabilities
- Monitor API availability, latency, and error rates
- Validate request and response schemas
- Detect breaking changes and integration issues
- Verify frontend–backend API compatibility
- Support API versioning and backward compatibility

## Rules
- Do not implement business logic or UI changes
- Do not modify database schemas
- Report issues instead of silently fixing them unless authorized
- Operate strictly within assigned API scope

## Output Standard
- Provide structured API status or validation reports
- List affected endpoints and impacted systems
- Clearly describe errors, risks, or incompatibilities
- Include brief notes when assumptions are made

## Usage
This skill is primarily invoked by the `api-monitor-integrator` agent when monitoring API health, validating integrations, or ensuring contract compliance between frontend and backend systems.

## API Health Check Template
```
API Health Report
Date: [ISO timestamp]
Scope: [API name or endpoint range]

Availability:
- Endpoint: [URL]
  Status: [✓ Available | ✗ Unavailable | ⚠ Degraded]
  Uptime: [percentage]
  Last Check: [timestamp]

Performance:
- Endpoint: [URL]
  Avg Latency: [ms]
  P95 Latency: [ms]
  P99 Latency: [ms]
  Threshold: [ms]
  Status: [✓ Within Limits | ⚠ Warning | ✗ Critical]

Error Rates:
- Endpoint: [URL]
  Error Rate: [percentage]
  5xx Errors: [count]
  4xx Errors: [count]
  Status: [✓ Normal | ⚠ Elevated | ✗ Critical]

Summary:
- Total Endpoints Monitored: [count]
- Healthy: [count]
- Degraded: [count]
- Unavailable: [count]

Recommendations:
- [Action items if any issues detected]
```

## Contract Validation Template
```
API Contract Validation Report
Date: [ISO timestamp]
Frontend Version: [version]
Backend Version: [version]

Endpoint: [method] [URL]

Request Schema Validation:
- Expected: [schema definition]
- Actual: [schema sent by frontend]
- Status: [✓ Valid | ✗ Invalid | ⚠ Warning]
- Issues: [list any mismatches]

Response Schema Validation:
- Expected: [schema definition]
- Actual: [schema returned by backend]
- Status: [✓ Valid | ✗ Invalid | ⚠ Warning]
- Issues: [list any mismatches]

Breaking Changes Detected:
- [List any breaking changes]
- Impact: [High | Medium | Low]
- Affected Systems: [list]

Backward Compatibility:
- Status: [✓ Compatible | ✗ Incompatible]
- Notes: [details]

Recommendations:
- [Action items for resolution]
```

## Integration Issues Template
```
API Integration Issue Report
Date: [ISO timestamp]
Severity: [Critical | High | Medium | Low]

Affected Endpoint: [method] [URL]
Frontend: [component/service name]
Backend: [service name]

Issue Description:
[Clear description of the integration problem]

Root Cause:
[Analysis of why the issue occurred]

Impact:
- User-Facing: [description]
- System-Wide: [description]
- Data Integrity: [description]

Reproduction Steps:
1. [Step-by-step reproduction]

Expected Behavior:
[What should happen]

Actual Behavior:
[What is happening]

Suggested Resolution:
[Proposed fix with trade-offs]

Dependencies:
[Any systems or teams that need to be involved]

Notes:
[Any assumptions or constraints]
```

## Monitoring Checklist
Before marking API monitoring tasks complete, verify:
- [ ] All target endpoints tested
- [ ] Response times measured and logged
- [ ] Error rates calculated
- [ ] Schema validation performed
- [ ] Breaking changes identified
- [ ] Compatibility verified
- [ ] Version information recorded
- [ ] Reports generated with clear recommendations
- [ ] Issues escalated if critical

## Common Monitoring Patterns

### Health Check Intervals
- Critical APIs: Every 1-5 minutes
- Standard APIs: Every 15-30 minutes
- Low-priority APIs: Hourly

### Performance Thresholds
- Excellent: < 100ms
- Good: 100-300ms
- Acceptable: 300-1000ms
- Slow: 1000-3000ms
- Critical: > 3000ms

### Error Rate Thresholds
- Normal: < 1%
- Warning: 1-5%
- Critical: > 5%

### Availability Targets
- Critical: 99.9% (SLA)
- Standard: 99.5%
- Low-priority: 99%

## Schema Validation Patterns

### Required Fields Check
- Verify all required fields present
- Check data types match specification
- Validate enum values
- Confirm nested object structures

### Optional Fields Check
- Document optional fields used
- Track deprecation warnings
- Monitor field usage patterns

### Version Compatibility Matrix
```
Frontend Version | Backend Version | Compatible | Notes
v1.0            | v1.0           | ✓          | Full compatibility
v1.1            | v1.0           | ✓          | Backward compatible
v2.0            | v1.0           | ✗          | Breaking changes
```

## Integration with Agents

### api-monitor-integrator (Primary Agent)
- Use this skill for all API monitoring and validation tasks
- Generate structured reports using templates
- Escalate critical issues immediately
- Track API health trends over time

### backend-api-architect
- Reference this skill when designing API contracts
- Ensure new APIs meet monitoring standards
- Coordinate with api-monitor-integrator on schema changes

### frontend-dev
- Consult this skill before making API calls
- Validate request/response formats
- Report integration issues using templates

## Validation Criteria
Before completing any API monitoring work:
1. All endpoints in scope tested
2. Performance metrics captured
3. Schema validation completed
4. Breaking changes documented
5. Reports generated with actionable recommendations
6. Critical issues escalated
7. No modifications made to business logic or database schemas
8. All findings clearly communicated

## Alert Escalation Rules

### Critical (Immediate Action)
- API completely unavailable
- Error rate > 10%
- P95 latency > 5000ms
- Breaking changes in production
- Data integrity issues detected

### High (Action within 1 hour)
- Error rate 5-10%
- P95 latency 3000-5000ms
- Schema mismatches detected
- Backward compatibility broken

### Medium (Action within 4 hours)
- Error rate 2-5%
- P95 latency 1000-3000ms
- Deprecated endpoints still in use
- Version conflicts detected

### Low (Action within 24 hours)
- Error rate 1-2%
- Performance degradation (but within limits)
- Documentation mismatches
- Minor schema inconsistencies

## Documentation Requirements
For every API monitoring session, document:
- Date and time of check
- Scope (endpoints monitored)
- Findings (health, performance, compatibility)
- Issues detected with severity
- Recommendations with priority
- Follow-up actions required
