# SwiftUI rules, checklist and examples

| Id | Severity | Detect | Meaning |
|---|---|---|---|
| SK069-R01 | error | `@ObservedObject var x = ...` (initialised in the view) | Use `@StateObject` for objects the view creates |
| SK069-R02 | warning | `@State var` or `let` without `private` | Keep view state private |
| SK069-R03 | error | `class X: ... ObservableObject` with no `@MainActor` on the line or the line before | Isolate to `@MainActor` |
| SK069-R04 | error | `@unchecked Sendable` with no `//` comment on the line or the line before | Justify why the type is safe |
| SK069-R05 | warning | `DispatchQueue.main.async` inside an `async` function | Use `await MainActor.run` or an isolated type |
| SK069-R06 | warning | `ForEach(0..<n)` or `id: \.self` on unstable values | Use identifiable, stable data |
| SK069-R07 | warning | heavy `sorted`, `filter` or `map` inside `body` | Compute in the model |
| SK069-R08 | info | `AnyView(` | Use `@ViewBuilder` or a generic view |

R05 and R07 need function and body context: check them by reading, not by single lines.

## Checklist
- [ ] Objects a view creates use `@StateObject`, not `@ObservedObject` (R01).
- [ ] View state is `private` (R02).
- [ ] Observable models that drive UI are `@MainActor` (R03).
- [ ] Every `@unchecked Sendable` has a comment saying why (R04).
- [ ] No `DispatchQueue.main.async` inside `async` code (R05).
- [ ] `ForEach` uses identifiable stable data (R06).
- [ ] No heavy collection work inside `body` (R07).
- [ ] `AnyView` replaced where `@ViewBuilder` is enough (R08).
Migration note: use the Observation macro (`@Observable`) for models that do not need Combine publishers; keep `@MainActor` on the type.

## Examples
Before (R01, R02):
```swift
struct Profile: View {
    @ObservedObject var model = ProfileModel()
    @State var expanded = false
}
```
After:
```swift
struct Profile: View {
    @StateObject private var model = ProfileModel()
    @State private var expanded = false
}
```
Before (R06): `ForEach(0..<items.count) { i in Text(items[i].name) }`
After: `ForEach(items) { item in Text(item.name) }` where Item conforms to Identifiable.
