# Tokio async rules

## SK042-R01 blocking call inside async context
Flag a line inside an async function or block (and outside `spawn_blocking`) that contains `std::thread::sleep`, `std::fs::` or `reqwest::blocking`. Message: `blocking call inside async context`.
- Replace `std::thread::sleep` with `tokio::time::sleep(...).await`.
- Replace synchronous `std::fs` with `tokio::fs` or `tokio::task::spawn_blocking`.
- Replace `reqwest::blocking` with the async `reqwest::Client`.

## SK042-R02 std::sync::MutexGuard held across .await
Inside an async context, a line with `.lock().unwrap()` or `.lock().expect(` starts a guard. A later line with `.await` (other than `.lock().await`, which is the tokio mutex) while the guard is still alive is a finding: `std::sync::MutexGuard held across .await`. The guard ends at a `drop(` call or when the enclosing block closes.
- Scope the lock in a `{ ... }` block that ends before any `.await`.
- Or call `drop(guard)` explicitly before `.await`.
- If the lock must be held across `.await`, use `tokio::sync::Mutex`.

## SK042-R04 unbounded channel
Flag any non-`use` line containing `unbounded_channel`: `unbounded_channel lacks backpressure`.
- Use `tokio::sync::mpsc::channel(capacity)`.
- Producers should handle backpressure with `.send(item).await`.

## Manual checks
- Cancellation safety: futures inside `select!` branches must not lose data when dropped.
- Shutdown: tasks respond to a cancellation token or channel close.
- Every `spawn` handle is awaited or its failure observed.
