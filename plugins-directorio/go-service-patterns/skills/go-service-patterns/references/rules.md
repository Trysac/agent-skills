# Production Go service rules (SK033)

| Rule | Severity | Check | Fix |
|---|---|---|---|
| SK033-R01 | High | `http.ListenAndServe`/`ListenAndServeTLS` used bare, or an `&http.Server{...}` literal without `ReadHeaderTimeout` (or `ReadTimeout`) and `IdleTimeout` | `&http.Server{ReadHeaderTimeout: 5 * time.Second, IdleTimeout: 60 * time.Second}` |
| SK033-R02 | Med | `http.DefaultClient`, `http.Get/Post/PostForm/Head(` or `&http.Client{}` with no `Timeout` | `&http.Client{Timeout: 10 * time.Second}` and `http.NewRequestWithContext` |
| SK033-R03 | High | A `go func(` in a file that has no `sync.WaitGroup`, `.Add(`, `.Done(`, `.Wait(` or errgroup: fire-and-forget goroutine | `g, ctx := errgroup.WithContext(ctx)` and `g.Go(...)` |
| SK033-R04 | High | A server is started but the file lacks `signal.NotifyContext`/`signal.Notify` or a `.Shutdown(` call | `signal.NotifyContext` on `os.Interrupt` and `syscall.SIGTERM`, then `srv.Shutdown(shutdownCtx)` |
| SK033-R05 | Med | `context.Background()` or `context.TODO()` inside a function taking `http.ResponseWriter` and `*http.Request` | use `r.Context()` |
| SK033-R06 | Low | `log.Print*`, `log.Fatal*`, `log.Panic*` or `fmt.Print*` | `slog.InfoContext(ctx, "msg", "key", val)` |
| SK033-R07 | Med | `var g errgroup.Group` or `&errgroup.Group{}` with no `errgroup.WithContext` in the file | `g, ctx := errgroup.WithContext(ctx)` |
