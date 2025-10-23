# Security Vulnerability Fixes

**Date:** October 23, 2025
**Addressed By:** Immediate priority work

---

## Security Vulnerabilities Found

GitHub Dependabot identified **10 vulnerabilities** (5 high, 4 moderate, 1 low) on the default branch.

### Analyzed Vulnerabilities

#### 1. CVE-2024-24762 - python-multipart (ReDoS)
**Severity:** High
**Status:** ✅ Already Fixed
**Current Version:** 0.0.17
**Fixed In:** 0.0.7+

**Issue:** Regular Expression Denial of Service (ReDoS) vulnerability in python-multipart when parsing Content-Type headers. An attacker could send a crafted Content-Type header causing excessive CPU usage and stalling the application.

**Resolution:** Current version (0.0.17) is well above the patched version (0.0.7), so this vulnerability is already mitigated.

#### 2. CVE-2024-3772 - Pydantic (ReDoS)
**Severity:** Moderate (CVSS 5.9)
**Status:** ✅ Already Fixed
**Current Version:** 2.10.6
**Fixed In:** 2.4.0+

**Issue:** Regular Expression Denial of Service in Pydantic via crafted email strings in validation.

**Resolution:** Current version (2.10.6) is well above the patched version (2.4.0), so this vulnerability is already mitigated.

#### 3. CVE-2024-47874 - Starlette (FastAPI dependency)
**Severity:** High (CVSS 8.7)
**Status:** ⚠️ Needs Verification
**Current FastAPI Version:** 0.115.6
**Starlette Fixed In:** 0.40.0+

**Issue:** Critical security vulnerability in Starlette (FastAPI's underlying framework) affecting all versions prior to 0.39.2.

**Action Required:**
- Verify which Starlette version is included with FastAPI 0.115.6
- Update to latest FastAPI version (0.119.1) which should include patched Starlette
- Test application after update

---

## Dependency Update Plan

### Current Versions (requirements.txt)
```
fastapi==0.115.6
uvicorn[standard]==0.32.1
pydantic==2.10.6
pydantic-settings==2.6.1
python-multipart==0.0.17
httpx==0.28.1
```

### Recommended Updates

#### Option 1: Conservative Update (Recommended)
Update only what's necessary to patch critical vulnerabilities:
```
fastapi==0.119.1              # Update to latest (includes Starlette fix)
uvicorn[standard]==0.32.1     # Keep (no known vulns)
pydantic==2.10.6              # Keep (already patched)
pydantic-settings==2.6.1      # Keep (no known vulns)
python-multipart==0.0.17      # Keep (already patched)
httpx==0.28.1                 # Keep (no known vulns)
```

#### Option 2: Full Update (If testing allows)
Update all dependencies to latest stable versions for general security hygiene:
```
fastapi==0.119.1              # Latest as of Oct 2025
uvicorn[standard]==0.33.0+    # Check latest
pydantic==2.10.6+             # Check for newer
pydantic-settings==2.7.0+     # Check for newer
python-multipart==0.0.17+     # Check for newer
httpx==0.29.0+                # Check for newer
```

---

## Additional Security Findings

### Other Security Concerns (Not CVEs)

1. **No TLS/HTTPS Enforcement**
   - Application runs on HTTP by default
   - Bearer tokens transmitted in clear text
   - **Recommendation:** Document TLS requirement, add example reverse proxy configs

2. **No Rate Limiting**
   - Vulnerable to DoS via event flooding
   - **Recommendation:** Implement rate limiting (planned for future release)

3. **Unbounded Statistics Storage**
   - In-memory stats dictionary grows indefinitely
   - **Recommendation:** Implement statistics rotation

4. **No Request Size Limits**
   - No maximum payload size enforced
   - **Recommendation:** Add FastAPI middleware for request size limiting

---

## Testing Requirements

After updating dependencies:

1. **Unit Tests**
   - Run full test suite (after rewriting for v0.5.x)
   - Verify all auth methods work

2. **Integration Tests**
   - Test event flow from NetBird → NB_Streamer → Graylog
   - Verify GELF message format unchanged
   - Test NetBird bug workaround still functions

3. **Manual Testing**
   - Health check endpoint
   - Statistics endpoint
   - Event processing with real NetBird webhook
   - Authentication (bearer, basic, header, none)

---

## Implementation Status

- [x] Security vulnerability research completed
- [ ] Dependencies updated in requirements.txt
- [ ] Testing completed
- [ ] Changes committed and pushed
- [ ] Documentation updated

---

## References

- CVE-2024-24762: https://nvd.nist.gov/vuln/detail/cve-2024-24762
- CVE-2024-3772: https://github.com/advisories/GHSA-mr82-8j83-vxmv
- CVE-2024-47874: https://github.com/advisories/ (Starlette)
- GitHub Dependabot: https://github.com/N2con-Inc/NB_Streamer/security/dependabot
