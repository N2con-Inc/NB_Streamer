# NB_Streamer Project Roadmap

## Current Release: v0.5.1 ✅
**Release Date:** August 2025
**Status:** Released

### Features Delivered
- ✅ **Simplified Architecture**: Single-endpoint design with payload-based tenant identification
- ✅ **NetBird Bug Workaround**: Automatic Go map parsing for Meta field
- ✅ **Flexible Authentication**: Bearer, Basic, Header, or None authentication
- ✅ **Event Statistics**: Per-tenant metrics and success rates tracking
- ✅ **GELF Transformation**: Comprehensive field flattening and IP:port parsing
- ✅ **Container Support**: Production-ready Docker deployment
- ✅ **Health Monitoring**: Built-in health checks and statistics endpoints

### Recent Changes (v0.5.0 → v0.5.1)
- **Architectural Simplification**: Moved from complex multi-tenant URL routing to payload-based identification
- **Bug Workarounds**: Added Go map parser and HTML entity decoding for NetBird webhook issues
- **Configuration Streamlined**: Single authentication token instead of per-tenant credentials
- **Documentation Updated**: Comprehensive guides for simplified architecture

---

## Upcoming Release: v0.6.0 🚀
**Target Release:** Q1 2026
**Type:** Stability & Performance Release
**Status:** Planning Phase

### Primary Focus: Production Hardening

#### 🔧 Critical Fixes & Improvements

**1. Test Suite Overhaul** (CRITICAL)
- **Priority:** Highest
- **Status:** ⚠️ Currently ~5% coverage
- Rewrite all unit tests for v0.5.x architecture
- Add integration tests for event flow
- Implement E2E tests with mocked NetBird
- Target: >80% code coverage
- **Timeline:** 2 weeks

**2. Connection Pooling & Performance** (HIGH)
- **Priority:** High
- **Issue:** TCP connections created/destroyed per event
- Implement connection pooling for TCP mode
- Add async socket operations (replace blocking calls)
- Configure timeouts and retry logic
- **Expected Impact:** 10-50x throughput improvement
- **Timeline:** 2 weeks

**3. Security Enhancements** (HIGH)
- **Priority:** High
- Update all dependencies (FastAPI 0.119.1+)
- Implement rate limiting (per-tenant and global)
- Add request size limits
- Document TLS/HTTPS requirements
- Add security best practices guide
- **Timeline:** 2 weeks

**4. Remove NetBird Bug Workaround** (MEDIUM)
- **Priority:** Medium (depends on upstream fix)
- **Status:** Waiting for NetBird PR#3086 or similar
- Monitor NetBird releases for Meta field fix
- Remove `parse_go_map()` and `convert_go_timestamp_to_iso()`
- Simplify field processing logic
- Add tests for standard JSON Meta field
- **Timeline:** 1 week (when NetBird fixes issue)

#### 📊 Monitoring & Observability

**5. Enhanced Metrics** (MEDIUM)
- **Priority:** Medium
- Prometheus metrics endpoint (`/metrics`)
- Per-tenant success/failure rates
- Event processing latency tracking
- Connection pool statistics
- Memory usage monitoring
- **Timeline:** 2 weeks

**6. Structured Logging Improvements** (LOW)
- **Priority:** Low
- JSON structured logging throughout
- Request correlation IDs
- Configurable log levels per component
- Log sampling for high-volume scenarios
- **Timeline:** 1 week

### Secondary Features

#### 🛡️ Resilience Improvements

**7. Circuit Breaker Pattern** (MEDIUM)
- Implement circuit breaker for Graylog connections
- Automatic retry with exponential backoff
- Graceful degradation during outages
- **Timeline:** 1 week

**8. Event Queuing** (LOW)
- Optional Redis/RabbitMQ integration
- Buffer events during Graylog downtime
- Guaranteed delivery mode
- **Timeline:** 3 weeks

#### 📚 Documentation Cleanup

**9. Documentation Overhaul** (HIGH)
- **Priority:** High
- Remove obsolete v0.3.x documentation
- Create v0.3.x → v0.5.x migration guide
- Add troubleshooting guide with common issues
- Document NetBird webhook configuration patterns
- Add performance tuning guide
- **Timeline:** 1 week

**10. API Documentation** (MEDIUM)
- OpenAPI/Swagger UI for `/events`, `/health`, `/stats`
- Request/response examples
- Authentication documentation
- Error code reference
- **Timeline:** 1 week

---

## Future Releases

### v0.7.0 - Advanced Features (Q2 2026)

**Potential Features:**
- 🔄 **Hot Configuration Reload**: Update settings without restart
- 📊 **Advanced Analytics**: Detailed usage analytics per tenant
- 🎯 **Event Filtering**: Configurable rules for event processing
- 🔐 **JWT Support**: Native JWT token authentication
- 🌐 **Multi-Destination**: Forward to multiple backends (not just Graylog)
- 💾 **Persistent Statistics**: Redis-backed statistics for multi-instance deployments

### v0.8.0 - Scalability & Enterprise (Q3 2026)

**Focus Areas:**
- 🚀 **High Performance Mode**: Optimized for >10,000 events/sec
- 📦 **Message Batching**: Batch processing for efficiency
- 🔗 **Load Balancing**: Built-in support for horizontal scaling
- 🏃 **Clustering**: Multi-instance deployment with shared state
- 📊 **Distributed Tracing**: OpenTelemetry integration
- 🔒 **mTLS Support**: Mutual TLS for Graylog connections

### v1.0.0 - Production-Ready Milestone (Q4 2026)

**Goals:**
- 🏆 **Production Proven**: Battle-tested in enterprise environments
- 📋 **Compliance Ready**: Security audit, penetration testing completed
- 🛠️ **Management UI**: Optional web-based configuration interface
- 📖 **Complete Documentation**: Enterprise deployment guides
- 🎓 **Training Materials**: Video tutorials, best practices
- 💼 **Enterprise Support**: SLA, dedicated support channels

---

## Removed/Deprecated Features

### Why We Abandoned Per-Tenant Authentication (v0.4.0)

**Original Plan (v0.4.0):**
- Per-tenant authentication with separate tokens
- Complex configuration management
- Multi-tenant URL routing (`/tenant/{id}/events`)

**Why We Changed Direction:**
- **Complexity**: Overkill for most use cases
- **Maintenance**: Hard to configure and troubleshoot
- **NetBird Limitation**: NetBird webhooks can't easily use dynamic URLs
- **Better Solution**: Payload-based tenant identification is simpler and more flexible

**v0.5.0 Solution:**
- Single `/events` endpoint
- `NB_Tenant` field in JSON payload
- Simple, maintainable, scalable

---

## Version History

### v0.5.1 (August 2025) ✅
- NetBird webhook bug workarounds
- Go map parsing and HTML entity decoding
- Timestamp conversion fixes
- Comprehensive documentation

### v0.5.0 (August 2025) ✅
- Major architectural simplification
- Payload-based tenant identification
- Single-endpoint design
- Consolidated authentication

### v0.3.1 (August 2024) ✅
- Multi-tenancy architecture (deprecated in v0.5.0)
- Container registry integration
- CI/CD pipeline setup

### v0.3.0 (July 2024) ✅
- Initial multi-tenancy attempt
- Per-tenant endpoints (deprecated in v0.5.0)

### v0.2.x Series (2024) ✅
- Core event streaming
- Basic authentication
- Docker containerization

---

## Contributing to the Roadmap

### Feedback Welcome!
We value community input on priorities and features:

1. **GitHub Issues**: Create feature requests with use cases
2. **GitHub Discussions**: Participate in architecture discussions
3. **Pull Requests**: Contribute code for roadmap items

### Priority Factors
Feature prioritization based on:

1. **Stability**: Bug fixes and reliability improvements first
2. **Security**: CVEs and security issues highest priority
3. **User Demand**: Community-requested features
4. **Performance**: Scalability and throughput improvements
5. **Technical Debt**: Code quality and maintainability

### Current Priority Order
1. ⚠️ **CRITICAL**: Test suite rewrite, security updates
2. 🔥 **HIGH**: Connection pooling, documentation cleanup
3. 📊 **MEDIUM**: Metrics, monitoring, NetBird bug removal
4. 📝 **LOW**: Nice-to-have features, optimizations

---

## Technical Specifications

### Current Capabilities (v0.5.1)
- **Tenants**: Unlimited (payload-based)
- **Events/sec**: ~100-500 (single instance, no optimization)
- **Memory**: ~100MB baseline + ~1MB per active tenant (statistics)
- **Latency**: <50ms per event (UDP), <200ms (TCP without pooling)

### Target Capabilities (v0.6.0)
- **Tenants**: Unlimited with optimized statistics storage
- **Events/sec**: ~5,000-10,000 (with connection pooling)
- **Memory**: <500MB for 1000 tenants
- **Latency**: <10ms per event (optimized)

### Long-term Targets (v1.0.0)
- **Tenants**: Support for 10,000+ tenants
- **Events/sec**: >100,000 with clustering
- **Memory**: <1GB per instance
- **Latency**: <5ms per event

### System Requirements
- **Python**: 3.10+ (3.8 EOL October 2024)
- **Dependencies**: FastAPI, Pydantic, Uvicorn (see requirements.txt)
- **Container**: Docker 20.10+
- **Memory**: 512MB minimum, 2GB recommended
- **CPU**: 1 core minimum, 4+ recommended for high volume

---

## Release Philosophy

### Semantic Versioning
We follow [Semantic Versioning](https://semver.org/):

- **Major (X.0.0)**: Breaking changes or major architectural shifts
- **Minor (0.X.0)**: New features, backward compatible
- **Patch (0.0.X)**: Bug fixes and minor improvements

### Backward Compatibility
- **Major releases** may include breaking changes with 3-month migration period
- **Minor releases** are always backward compatible
- **Patch releases** never include breaking changes

### Release Cycle
- **Major releases**: ~6-12 months
- **Minor releases**: ~2-4 months
- **Patch releases**: As needed for critical bugs

### Long-term Support
- **Current version (v0.5.x)**: Full support and updates
- **Previous minor (v0.4.x)**: Never released
- **Previous major (v0.3.x)**: Security updates for 12 months (until August 2026)
- **Older versions**: Community support only

---

## Roadmap Changes

This roadmap was significantly updated in October 2025 to reflect reality:

- **v0.4.0 was never released** - Per-tenant auth approach abandoned
- **v0.5.0 represented architectural shift** - Simplification instead of complexity
- **Current focus shifted to stability** - Production hardening before new features

Previous roadmap focused on adding features. Current roadmap focuses on:
1. Fixing technical debt (tests, documentation)
2. Performance optimization (connection pooling)
3. Production hardening (monitoring, security)

---

*Last Updated: October 23, 2025*
*Next Review: January 2026*

## Quick Links

- **Current Issues**: [GitHub Issues](https://github.com/N2con-Inc/NB_Streamer/issues)
- **Security**: [Dependabot Alerts](https://github.com/N2con-Inc/NB_Streamer/security/dependabot)
- **Documentation**: [docs/](./docs/)
- **Contributing**: [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Changelog**: [CHANGELOG.md](./CHANGELOG.md)
