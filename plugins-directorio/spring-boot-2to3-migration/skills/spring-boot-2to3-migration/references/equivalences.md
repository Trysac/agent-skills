# Equivalences

## Import rules
- SK036-R01 (migrate): import (or static import) of `javax.persistence`, `javax.servlet`, `javax.validation`, `javax.annotation`, `javax.transaction.<Name>` (not `xa`), `javax.inject`, `javax.ws.rs`, `javax.mail`, `javax.jms`, `javax.xml.bind`, `javax.websocket`. Message: `Replace migratable javax.* import with jakarta.*`.
- SK036-R06 (keep): import of `javax.crypto`, `javax.sql`, `javax.naming`, `javax.net`, `javax.security.auth`, `javax.xml.crypto`, `javax.management`, `javax.imageio`, `javax.swing`, `javax.tools`, `javax.transaction.xa`. Message: `JDK javax.* import must NOT be migrated to jakarta.*`.

| Legacy | Action | Target |
|---|---|---|
| javax.persistence, servlet, validation, annotation, inject, mail, jms | migrate | jakarta.* same suffix |
| javax.transaction (excluding xa) | migrate | jakarta.transaction |
| javax.xml.bind | migrate | jakarta.xml.bind |
| javax.crypto, sql, naming, net, transaction.xa | keep (JDK) | unchanged |

## SK036-R02 Spring Security 6 (flag any non-comment line containing these)
| Spring Security 5 | Spring Security 6 |
|---|---|
| `extends WebSecurityConfigurerAdapter` | `@Bean SecurityFilterChain filterChain(HttpSecurity http)` |
| `@EnableGlobalMethodSecurity(prePostEnabled = true)` | `@EnableMethodSecurity` |
| `http.authorizeRequests()` | `http.authorizeHttpRequests(auth -> ...)` |
| `.antMatchers("/api/**")` | `.requestMatchers("/api/**")` |
| `.mvcMatchers("/admin/**")` | `.requestMatchers("/admin/**")` |
| `.regexMatchers(".*")` | `.requestMatchers(RegexRequestMatcher.regexMatcher(".*"))` |
