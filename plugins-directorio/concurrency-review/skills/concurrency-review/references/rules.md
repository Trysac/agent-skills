# Concurrency rules

## Go
- [ ] SK013-R01 Goroutine exit: every `go func()` containing a `for` loop selects on `<-ctx.Done()` or a stop channel.
- [ ] SK013-R02 WaitGroup placement: `wg.Add(1)` is called in the parent before `go func()`. Pattern: a `.Add(` call inside a `go func(` body.
- [ ] SK013-R03 Defer Unlock: each `mu.Lock()`/`mu.RLock()` is paired with `defer mu.Unlock()`/`defer mu.RUnlock()`. Pattern: a Lock line with no defer Unlock within the next 15 lines.
- [ ] SK013-R04 No mutex copy: `sync.Mutex`, `sync.RWMutex`, `sync.WaitGroup` are passed by pointer.
- [ ] SK013-R05 Loop capture (Go < 1.22): loop variables passed as parameters to `go func(v T)(item)`.
- [ ] SK013-R06 Timer in loop: use `time.NewTimer`/`NewTicker`, not `time.After` per iteration.
- [ ] SK013-R07 Map synchronization: concurrent map writes protected by `sync.Mutex` or `sync.Map`.

## Java / JVM
- [ ] SK013-R08 Virtual thread pinning: `synchronized` blocks contain no blocking I/O (`http.send`, socket reads, JDBC, `Thread.sleep`); use `ReentrantLock` on Java 21+.
- [ ] SK013-R09 ExecutorService lifecycle: every `Executors.new*` pool is closed with try-with-resources or `shutdown()` in `finally`.
- [ ] SK013-R10 Lock ordering: multiple locks are always acquired in the same global order.

## C#
- [ ] SK013-R11 Avoid async void: async methods return `Task` or `Task<T>`, except UI event handlers. Pattern: `async void Name(` where the line has neither `EventArgs` nor `object sender`.
- [ ] SK013-R12 No sync-over-async: replace `.Result`, `.Wait()`, `.GetAwaiter().GetResult()` with `await`.
- [ ] SK013-R13 Observe tasks: every `Task.Run` or `*Async()` call is awaited or assigned so exceptions are observed.
