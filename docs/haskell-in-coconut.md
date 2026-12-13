# Haskell in Coconut: what maps cleanly, what's awkward, and what's missing

coconut-prelude reimplements Haskell's `base` in Coconut. One goal is to find out which Haskell features Coconut's built-in constructs can express directly, so the library uses a Coconut construct wherever one fits. Plain Python appears only where none does. This page records the results.

## Features that map directly onto Coconut

| Haskell | Coconut construct | Where |
| --- | --- | --- |
| Algebraic data types, exhaustive `case` | `case data` (pyright checks exhaustiveness), `match` | `Maybe`, `Either`, `Ordering`, `Sum`, … in `base/types.coco` |
| Pattern-matching function definitions | `case def` | `fmap`, `bind`, `compare`, … |
| Records / newtypes | `data` with fields, `makedata` | `base/newtype.coco`, `rebuild` |
| `where` clauses, guards | `where:`, `case ... if ...` | throughout |
| Type variables | `def f[A, B](...)`, `->` types | throughout |
| `id`, `const`, `flip`, `($)`, `(.)`, `(&)` | `ident`, `const`, `flip`, `call`, `..`/`..>`, `\|>` | `base/types.coco`, `Data.Function` |
| Operator sections, partial application | `(.+1)`, `f$(x)`, `f$(?, y)` | throughout |
| Custom operators | `operator <$>` + operator functions | `base/operators.coco` |
| `liftA2` for functions, `(&&&)`, `(***)` | `lift`, `lift((,))`, `lift_apart((,))` | `Control.Arrow` |
| `Functor` | Coconut's `fmap` and its `__fmap__` protocol (the prelude falls back to the built-in `fmap`) | `base/classes.coco` |
| Lazy lists, `(:)`, `(++)` | `::` lazy chaining, lazy lists `(\| \|)`, iterator slicing `$[...]` | `Data.List` |
| `iterate`, `cycle`, `repeat`, `scanl`, `unfoldr`, `concat`, `takeWhile`, `transpose`, `[x..]`, `[x, y ..]` | `iterate`, `cycle`, `cycle((x,))`, `scan`, `unfold`, `flatten`, `takewhile`, `zip_longest`, `count` | `Data.List`, `base/enum.coco` |
| Tail recursion; stack-safe `IO`/`State`/transformer binds | Tail call optimization (the trampolines rely on it) | `base/trampoline.coco`, `Control/Monad/Trans` |
| `Either SomeException a`, `try`, `catch` | `Expected`, `safe_call`, `.expect_error`, `.handle` | `Control.Exception`, `Data.Either.fromExpected`/`toExpected` |
| `Data.Map` (immutable, hashable) | `frozendict` (`fd{...}` comprehensions, `\|` to update) | `Data.Map` |
| `Data.Map.fromListWith`, `groupAllWith` | `collectby` | `Data.Map`, `Data.List.NonEmpty` |
| `Data.Set`, set products, `Data.Ix.range` | `frozenset` (`fs{}`), `cartesian_product` | `Data.Set`, `Data.Ix` |
| `mapConcurrently`, `concurrently`, `race`, `timeout`, the `Concurrently` applicative | `thread_map` (results stream in completion order with `ordered=False, stream=True`) | `Control.Concurrent.Async`, `System.Timeout` |
| `parMap`, `using`, strategies | `thread_map`, `process_map`; Coconut's `map` objects keep `.func`/`.iters`, which `using` takes apart | `Control.Parallel.Strategies` |
| `Debug.Trace.trace` | `ident(x, side_effect=...)` | `Debug.Trace` |

## Features that work, with friction

- **Type classes.** Coconut has no type classes. Only Functor has a built-in protocol (`__fmap__`). Every other class is a dunder-method convention that the prelude invents (`__pure__`, `__bind__`, `__mappend__`, …), dispatched by hand with `hasattr`/`isinstance` chains. Instances for built-in types are hard-coded fallbacks, so users can't add instances for types they don't own. (`addpattern` would allow that, but it breaks pyright's view of the function.)
- **Return-type polymorphism** (`pure`, `mempty`, `empty`, `fail`, `minBound`). Python dispatches on arguments only, so these return placeholder objects (`Pure(x)`, `Mempty()`, …). The placeholders resolve once they meet a concrete value (`asTypeOf`), which works but is invisible to pyright and needs care in every combinator.
- **do notation.** Coconut has no monadic syntax. `@do` runs a generator function, sending each `yield`ed action's result back in. Monads that call a continuation more than once (lists, `ReadP`) need the generator replayed from the start for each call. That's O(n²) work, requires the block body to be side-effect free, and can't be type-checked. Without `@do`, the alternative is nested statement lambdas: `m |> bind$(?, x => n |> bind$(?, y => ...))`.
- **Currying.** Python functions take all their arguments at once. Coconut's `$` partials cover most uses. Haskell-style application (`f x y` where `f` returns a function) needs the prelude's `curried`/`of`, and applicative style needs explicitly curried functions: `pure(curried((+))) <*> x <*> y`.
- **Laziness.** Evaluation is strict, so only iterators are lazy. `fix` passes a thunk (`fix(rec => ... rec() ...)`). Infinite data structures other than lists can't be written. `Control.Parallel.Strategies` had to be reinterpreted as "how to map" rather than "how to evaluate an existing lazy structure".
- **deriving.** Coconut can't derive instances, and decorators can't be applied to `case data`. `deriving(Ord, Read)(T)` is a function applied after the class definition, and it adds methods with `setattr`.
- **Operators as library exports.** `__all__` needs mangled names (`_coconut_op_U3c_U3e`), and `# NOQA` doesn't work on `from x import operator <op>` lines. `(op).__name__` gives the mangled name only for operators defined with `def`, not for aliases like `(<>) = mappend`, and pyright can't read a computed `__all__`.
- **`--pure` mode with sum types.** Reusing a name in different `case` arms counts as reassignment. A single guarded `case` triggers the totality check. Match comprehensions raise on non-matching items instead of filtering them out.
- **Built-in types across packages.** Every separately compiled package has its own `Expected`, `frozendict`, and so on, so the prelude recognizes users' `Expected` values by interface rather than with `isinstance`.
- **Name clashes with Coconut built-ins.** Haskell's `lift` (monad transformers) clashes with Coconut's `lift` (the S' combinator), and the prelude's `fmap` shadows Coconut's (it has to treat `dict`s as maps over values, and `str`s with non-`str` results as lists).

## Features with no Coconut construct (plain Python)

| Haskell | Why there's no Coconut construct | What the prelude uses |
| --- | --- | --- |
| `forkIO`, `ThreadId` | Coconut's parallelism is map-shaped (`thread_map`, `process_map`), with no way to start a task and come back for its result later (no spawn or future) | `threading.Thread` |
| `async`/`wait` (async package) | Same. `thread_map` objects don't start until iterated, so they can't stand in for a future | not provided |
| Cancellation (`race`'s loser, `timeout`, `killThread`) | No cancellation anywhere, and `thread_map` takes no timeout | the loser keeps running in the background |
| `MVar`, `Chan`, `atomicModifyIORef` | No synchronization primitives, channels, or atomic references | `threading.Condition`, `queue.Queue`, `threading.Lock` |
| `Data.Map` ordered queries (`lookupLT`, `split`, `elemAt`) and fast `insert` | `frozendict` is insertion-ordered, not a sorted or persistent tree, so updates copy | `bisect` over sorted keys |
| `sortBy` with a comparator | no comparator-sorting built-in | `functools.cmp_to_key` |
| Type-directed `catch` (`catch action (\(e :: IOException) -> ...)`) | no type-directed dispatch | reads the handler's parameter annotation with `typing.get_type_hints` |
| `subsequences`-style combinations, `Data.Set.powerSet` | no `combinations` built-in | `itertools.combinations` |
| `Read` | no parser combinators | a hand-written lexer and parser (and `Text.ParserCombinators.ReadP`) |

The Coconut bugs and feature requests these turned up are filed separately, each with a minimal reproduction.
