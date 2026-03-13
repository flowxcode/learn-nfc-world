# Ephemeral Session Keys in ISO 7816-4 Secure Messaging

## New HTML Page Created

**File:** 2026-03-13_ephemeral-session-keys.html (35.8 KB)

### Key Sections Included

1. **Foundations** - What ephemeral session keys are and why they matter
2. **Secure Messaging Framework** - Master Key, KDF, Counter, Cipher Suite components
3. **Derivation Theory** - KDF-CMAC and KDF-ISO 18033 models with formulas
4. **Practical Workflow** - 8-step session establishment process
5. **Flow Diagram** - SVG visualization of key derivation pipeline
6. **Code Examples**:
   - Pseudocode algorithm (collapsible)
   - Complete Python implementation with HMAC-SHA256 and AES-CMAC
   - Example usage with real byte values
7. **Practical Example** - VERIFY PIN with encryption and MAC (step-by-step table)
8. **APDU Byte Visualization** - Using matching byte-row styling from existing pages
9. **Status Word Protection** - Why SW must be authenticated
10. **Security Analysis** - 4 known attacks with mitigations (replay, MAC forgery, weak KDF, desync)
11. **Best Practices** - Counter sync, key strength, timing attacks prevention

### Styling Features

✓ Matches existing APDU page styling exactly
✓ Catppuccin color palette (purples, blues, greens)
✓ Responsive mobile-friendly layout
✓ Code syntax highlighting
✓ Collapsible details sections
✓ Info and warning boxes
✓ Professional typography and spacing

### Technical Content

**Standards:** ISO 7816-4:2020, ISO 18033-2, NIST SP 800-108, EMV 4.3

**Formulas:**
- SK = CMAC_K(context || counter || label || length)
- SK = PRF_K(counter || label)

**Algorithms:** KDF-Counter, HMAC-SHA256, AES-CMAC, Constant-time comparison

**File Statistics:**
- Size: 35.8 KB
- Lines: ~930
- Code examples: 2 (Pseudocode + Python)
- Tables: 5
- Diagrams: 1 (SVG flow)
- Collapsible sections: 4 (pseudocode + 4 attacks)

Ready to use - open directly in any modern browser!
