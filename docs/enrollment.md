# Enrollment Guide (Demo & Production Notes)

## Demo Enrollment
- Run  to create demo hashed templates (no real biometric data).
- Demo stores template_hash in .

## Production Enrollment (recommendations)
1. Use fingerprint sensor's secure enrollment API or an external secure enrollment station.
2. Do NOT export raw fingerprint images.
3. Store templates encrypted (AES-256) with keys stored in an HSM or secure keystore.
4. Protect enrollment channel physically; limit who can enroll.
5. Retain enrollment audit logs; require admin approval for template deletion.

