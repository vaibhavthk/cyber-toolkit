# JWT Security Pitfalls

- Accepting `alg: none` unsigned tokens.
- Algorithm confusion (RS256 public key used as HS256 secret).
- Missing `exp`, `iss`, or `aud` claim validation.
- Storing sensitive secrets inside the Base64-encoded payload.
- Using weak HMAC signing secrets vulnerable to brute forcing.
