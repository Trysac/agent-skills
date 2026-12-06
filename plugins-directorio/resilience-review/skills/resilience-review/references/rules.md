# Resilience rules, budget formulas and policies

## File-level patterns
- SK044-R01: a file that creates a client (`new HttpClient(`, `AddHttpClient(`, `new RestTemplate(`, `WebClient.create(`, `WebClient.builder()`, `http.Client{`, `http.Get(`, `http.Post(`) but never mentions a timeout (`timeout`, `Duration.of`, `TimeSpan.From`). Report at the first client line.
- SK044-R02: a file with a retry policy (`.Retry(`, `.RetryAsync(`, `WaitAndRetry`, `RetryConfig.custom()`) or a loop that sleeps (`Thread.sleep`, `Task.Delay`, `time.Sleep` within 8 lines of a `for`) and no jitter (`jitter`, `ExponentialRandomBackoff`, `rand.Int`, `Random`). Report at the retry or loop line.
- SK044-R03: retried `POST` without an `Idempotency-Key` header (manual).
- SK044-R04: retries at more than one layer (manual).

## Formulas (show each step)

- Attempts per layer: 1 initial + R retries.
- Retry amplification = product of attempts across layers. Example: 3 layers each with 3 attempts means 3 x 3 x 3 = 27 calls hit the dependency for one failing user request.
- Worst-case latency of one layer = attempts x per-attempt timeout + sum of backoff delays.
- Backoff delay before retry n = base x multiplier^(n-1) with jitter (for example base 200 ms, multiplier 2, jitter of plus or minus 50%): nominal 200 ms, 400 ms.
- The outer timeout must exceed the inner worst case. Example: 3 attempts x 2000 ms + (200 + 400) ms = 6600 ms, so an outer timeout of 5000 ms would cut the retries off.

## Recommended defaults

| Control | .NET (Polly v8, HttpClient) | Java (Resilience4j, Spring) | Go (net/http, gobreaker) |
|---|---|---|---|
| Per-attempt timeout (R01) | `TimeoutStrategyOptions { Timeout = TimeSpan.FromSeconds(2) }` | `TimeLimiterConfig.custom().timeoutDuration(Duration.ofSeconds(2))` | `context.WithTimeout(ctx, 2*time.Second)` |
| Overall client timeout (R01) | `httpClient.Timeout = TimeSpan.FromSeconds(10)` | `connectTimeout(Duration.ofSeconds(2))`, `readTimeout(Duration.ofSeconds(10))` | `&http.Client{Timeout: 10 * time.Second}` |
| Retry with backoff and jitter (R02) | `DelayBackoffType.Exponential`, `UseJitter = true`, `MaxRetryAttempts = 3`, base 200 ms | `IntervalFunction.ofExponentialRandomBackoff(200ms, 2.0, 0.5)`, `maxAttempts(3)` | exponential delay with random jitter, at most 3 attempts |
| Idempotency (R03) | `Idempotency-Key` header on retried POST | same | `req.Header.Set("Idempotency-Key", key)` |
| Layer budget (R04) | retry only at the innermost client | one `@Retry` at the outbound adapter | retry only in the leaf client wrapper |

## Checklist
- [ ] Every HTTP client defines an explicit timeout.
- [ ] Every retry policy uses exponential backoff with random jitter and caps at 3 attempts.
- [ ] Non-idempotent POST requests are never retried without an Idempotency-Key.
