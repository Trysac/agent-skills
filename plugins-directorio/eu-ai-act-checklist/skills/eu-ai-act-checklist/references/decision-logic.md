# Decision logic (apply in this order)

Inputs are the answers from [questions.md](questions.md). Use only obligations from [obligations-table.md](obligations-table.md); titles and dates come from its row detail.

1. **Prohibited.** If any Art. 5 point is reported (`a` to `h`, `ba`, `bb`): category Prohibited, list one obligation `art5` ("Art. 5(1)(a)-(h)", prohibited practice) with the earliest applicable date among the points (2025-02-02 for a to h; 2026-12-02 for ba and bb). Stop; no notes.
2. **Annex I.** `annex_i` = the user said the system is, or is a safety component of, an Annex I product.
3. **Annex III.** `annex_iii` is true when an Annex III area was given, unless the Art. 6(3) exception is claimed and there is no profiling. If the exception is claimed and profiling is true, the system stays Annex III and add the note: "Art. 6(3): an Annex III system that performs profiling of natural persons is always high-risk".
4. **High risk** = `annex_i` or `annex_iii`. **Only Annex I** = `annex_i` and not `annex_iii`: then the high-risk dates are the Annex I-only dates (2028-08-02) instead of 2027-12-02.
5. **Always** list `art4` (AI literacy, 2025-02-02).
6. **Exception, provider only.** If an Annex III area was given, the exception is claimed and there is no profiling, and the role is provider: add `art6_4` (2027-12-02) and `art49_2` (2026-08-02).
7. **High-risk obligations.**
   - Provider: art9, art10, art11, art12, art13, art14, art15, art17, art43, art72, art73, plus art49 when `annex_iii` is true.
   - Deployer: art26, art27.
8. **Transparency and GPAI.**
   - Provider: `interacts_with_persons` adds art50_1; `generates_synthetic_content` adds art50_2 and the note "Art. 111(4): a generative system placed on the market before 2 August 2026 must comply with Art. 50(2) by 2 December 2026"; `gpai` adds art53 and the note "Art. 111(3): a general-purpose AI model placed on the market before 2 August 2025 must comply by 2 August 2027".
   - Deployer: `emotion_or_biometric_categorisation` adds art50_3; `deepfake` adds art50_4.
9. **Category.** High Risk if high risk; otherwise Limited if any Art. 50 item was added; otherwise Minimal.
10. Sort by article number, sub-paragraph, then id.

Always add the date note about Arts 43, 49, 72 and 73 from the obligations table when those appear, and recommend counsel confirm the Art. 6(3) exception and Art. 27 applicability.
