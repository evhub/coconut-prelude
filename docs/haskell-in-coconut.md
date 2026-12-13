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
| `Data.Sequence.Seq` | a `data` type with a starred field, `data Seq(*items)`: the value is the tuple of its elements, so `len`, indexing, slicing, iteration, `fmap`, and the pattern `Seq(x, *rest)` all work without extra code | `Data.Sequence` |
| Stack-safe tree folds, preorder/postorder traversals, `levels` | `iterate` over an explicit stack (a cons list of pending subtrees) with `takewhile`, and `reduce` | `Data.Tree` |
| `accumArray`, `accum` | `collectby` then `reduce` per index | `Data.Array` |
| Record update syntax (`s { field = x }`) | `data` types are namedtuples, so `s._replace(field=x)` | `Data.List.Split`'s `Splitter` combinators |
| Scanning a list for successive non-overlapping matches | `iterate` from match to match, then `takewhile` | `Data.List.Split` |
| Free monads running long programs in constant stack | binds kept as `FreeBind` nodes and reassociated by a tail-recursive `resume`, whose pending continuations form a rope (a cons list whose elements can be cons lists), so each step is O(1) | `Control.Monad.Free` |
| `ContT` running long chains of binds in constant stack | tail call optimization, with continuations as small `data` objects whose `apply` method makes the tail call (TCO follows bound methods of TCO'd functions, but not closures or partials) | `Control.Monad.Trans.Cont` |
| Lens composition (`_2 . _1`) and `s & l .~ x` | lenses are functions `k => s => ...`, so Coconut's `..` composes them in Haskell's order; custom operators bind more loosely than `..` and more tightly than `\|>`, so `s \|> (_2 .. _1) .~ x` and `s ^. _2 .. _1` parse as in Haskell | `Control.Lens` |
| `view`, `over`, `toListOf` (choosing the functor) | the prelude's `Const` and `Identity` (`__fmap__`, `__ap__`), with `asTypeOf` resolving a traversal's `pure(s)` | `Control.Lens` |
| The `STM` monad | the same trampoline as `IO` and `State` (`drive`), with the transaction log threaded through as state; `retry` is an exception, and `empty`/`<\|>` are `retry`/`orElse` | `Control.Concurrent.STM` |
| QuickCheck's test loop and shrinking | `iterate` over the run's state, then `dropwhile`; shrinking walks a rose tree with lazy children (`::` chains the shrinks of each argument) by `iterate`, `takewhile`, and iterator slicing (`$[:maxShrinks]`) | `Test.QuickCheck` |
| `\_ _ -> x` | `const(x)`, which ignores any number of arguments | `Test.QuickCheck` |
| `Data.Text` | `str` itself: Text functions are `str` methods, slices, and joins, with `scan`, `unfold`, `zip_longest`, and `::` chaining (`Data.Text.split` builds its slice bounds as `(0,) :: (i + 1 for i in cuts)`) | `Data.Text` |
| `Data.Text.Read`'s `signed` | `case def` with string-prefix patterns (`case(reader, "-" + rest) = ...`) | `Data.Text.Read` |
| `decodeUtf8'` (an `Either` of a decoding error) | `safe_call(decodeUtf8, b)`, converted with `fromExpected` | `Data.Text.Encoding` |
| `IO ()` actions run only for their effect | `ident((), side_effect=_ => ...)` | `System.Directory`, `System.Process`, `System.Mem` |
| `CreateProcess` record updates (`(proc "ls" []) { cwd = Just "/" }`) | a `data` type with default fields, updated with `._replace` | `System.Process` |
| The `Logic` monad's lazy stream of answers | `iterate` over `(answer, rest of the search)` pairs, cut off with `takewhile`; the interpreter that finds each answer is a pair of mutually tail-recursive functions (TCO) over a `case data` of search nodes, with its pending frames in a cons list of tuples | `Control.Monad.Logic` |
| Sharing an infinite list between branches of a search (`[1, 3 ..]` used twice) | `reiterable`, which caches a one-shot iterator so that each branch iterates over it from the start | `Control.Monad.Logic`'s `Logic.of` |
| Base functors and `fmap` over one layer | `case data ListF`, `data NodeF` with `__fmap__`, so the built-in `fmap` maps over a layer's children | `Data.Functor.Foldable` |
| `foldr` over a list in constant stack (the `cata` fast path) | `reduce` over `reversed(xs)` | `Data.Functor.Foldable`, `Data.ByteString` |
| `Data.ByteString` | `bytes` itself: slicing, `split`, `find`, `join`, with `scan`, `unfold`, `iterate`/`takewhile` (`groupBy`), and `safe_call` (`isValidUtf8`) | `Data.ByteString` |
| Parsec's four continuations (consumed/empty × ok/error) | parsers are a `case data` that a pair of mutually tail-recursive functions interpret (TCO), with one small `case data` frame per combinator deciding what its child's reply means (a consumed error skips `<\|>`'s right side; `try_` turns it into an empty one); errors merge by position as in Parsec | `Text.Parsec` |
| `many`'s accumulator | a cons list of tuples built in reverse, unrolled at the end with `iterate(.[1], items) \|> takewhile$(bool) \|> map$(.[0])` | `Text.Parsec` |
| `randoms`, `randomRs` (infinite lists of random values) | `unfold(random$(tp), g)`: `random` already returns `(value, next generator)`, the shape `unfold` wants | `System.Random` |
| `getStdRandom f = atomicModifyIORef' theStdGen (swap . f)` | `func ..> swap` | `System.Random` |
| Wadler/Leijen layout (`best`, `fits`, `group`) | a pair of tail-recursive functions (TCO) over a cons-list stack of `(indent, flat?, doc)` items; `fits` tries a choice's flat alternative and then its broken one with a cons list of pending states, so nothing recurses on the document's depth | `Prettyprinter` |
| `vsep = concatWith (\x y -> x <> line <> y)` | a partial with two holes: `concatWith(_cat$(?, line, ?), docs)` | `Prettyprinter` |
| aeson's `Parser` monad and its error paths | `Either` with the path prepended to the message on the way out (`_at("." + key, ...)`) | `Data.Aeson` |
| `Data.Vector` (`generate`, `iterateN`, `unfoldrN`, `imap`, `izipWith`, `constructN`, scans) | tuples, built with `range \|> map`, `iterate(f, x)$[:n]`, `unfold(...)$[:n]`, `enumerate \|> starmap`, `map(f, count(), v1, v2)`, `iterate(v => v + (f(v),), ())$[n]`, and `scan` | `Data.Vector` |
| `accum` (combining several updates per index) | `collectby$(.[0], value_func=.[1])`, then `reduce` per index | `Data.Vector` |

## Features that work, with friction

- **Type classes.** Coconut has no type classes. Only Functor has a built-in protocol (`__fmap__`). Every other class is a dunder-method convention that the prelude invents (`__pure__`, `__bind__`, `__mappend__`, …), dispatched by hand with `hasattr`/`isinstance` chains. Instances for built-in types are hard-coded fallbacks, so users can't add instances for types they don't own. (`addpattern` would allow that, but it breaks pyright's view of the function.)
- **mtl's lifting instances.** mtl gives `MonadState s (ExceptT e m)` and so on by instance resolution. Here `get`, `ask`, `tell`, and `throwError` are placeholders that resolve against the transformer they meet, falling back to that transformer's `__lift__`; operations that take a computation (`local`, `listen`, `pass`, `catchError`) need a dunder on every transformer, written by hand.
- **Return-type polymorphism** (`pure`, `mempty`, `empty`, `fail`, `minBound`). Python dispatches on arguments only, so these return placeholder objects (`Pure(x)`, `Mempty()`, …). The placeholders resolve once they meet a concrete value (`asTypeOf`), which works but is invisible to pyright and needs care in every combinator.
- **do notation.** Coconut has no monadic syntax. `@do` runs a generator function, sending each `yield`ed action's result back in. Monads that call a continuation more than once (lists, `ReadP`) need the generator replayed from the start for each call. That's O(n²) work, requires the block body to be side-effect free, and can't be type-checked. Without `@do`, the alternative is nested statement lambdas: `m |> bind$(?, x => n |> bind$(?, y => ...))`.
- **Currying.** Python functions take all their arguments at once. Coconut's `$` partials cover most uses. Haskell-style application (`f x y` where `f` returns a function) needs the prelude's `curried`/`of`, and applicative style needs explicitly curried functions: `pure(curried((+))) <*> x <*> y`.
- **Laziness.** Evaluation is strict, so only iterators are lazy. `fix` passes a thunk (`fix(rec => ... rec() ...)`). Infinite data structures other than lists can't be written, and a recursive search (`nats(n) = pure(n) <|> nats(n + 1)`) has to wrap its recursive call in `delay` to keep it from unfolding forever. `Control.Parallel.Strategies` had to be reinterpreted as "how to map" rather than "how to evaluate an existing lazy structure".
- **deriving.** Coconut can't derive instances, and decorators can't be applied to `case data`. `deriving(Ord, Read)(T)` is a function applied after the class definition, and it adds methods with `setattr`.
- **Operators as library exports.** `__all__` needs mangled names (`_coconut_op_U3c_U3e`), and `# NOQA` doesn't work on `from x import operator <op>` lines. `(op).__name__` gives the mangled name only for operators defined with `def`, not for aliases like `(<>) = mappend`, and pyright can't read a computed `__all__`.
- **`--pure` mode with sum types.** Reusing a name in different `case` arms counts as reassignment, even in an or-pattern that has to bind the same names in each alternative (`case A(y) or B(y)`), so an interpreter over a `case data` needs a fresh name per arm. Match comprehensions raise on non-matching items instead of filtering them out. A function whose body is a match expression can't have a docstring, so documented functions use statement `match`es instead, and a match expression can't appear anywhere else (`x = match y: ...` doesn't parse), so it takes a helper function. A `case ... if` guard doesn't narrow types for pyright, since Coconut compiles it as a separate `if`.
- **Statement lambdas in calls.** `f(def ((a, b)) => g(a, b), xs)` silently passes one argument, a lambda returning a tuple (so does `f(def (x) => a if x else b, xs)`). Pattern-matching lambdas have to be statement lambdas, so this comes up constantly with pairs. The released Coconut gives no warning; develop does.
- **Typing starred `data` fields and method type parameters.** pyright sees `data Seq(*items: A)` as a tuple whose single element is `Tuple[A, ...]`, so `Data.Sequence` goes through `s.items` to stay type-correct. A method's own type parameters (`def __bind__[B](...)`) can't be used in its body, not even in a `T.cast`.
- **Constructors named after their type.** A `case data` type can't have a case with its own name, so Haskell's `data Free f a = Pure a | Free (f (Free f a))` becomes the type `FreeMonad` with constructors `Pure` and `Free`.
- **Re-exporting a whole module.** `from m import *` is flagged under `--strict`, and `__all__ += m.__all__` (the form pyright understands) is reassignment under `--pure`, so `Data.IntMap` and `Data.IntSet` list every name explicitly.
- **Built-in types across packages.** Every separately compiled package has its own `Expected`, `frozendict`, and so on, so the prelude recognizes users' `Expected` values by interface rather than with `isinstance`.
- **`where:` clauses and lambdas.** A `where:` block scopes over the function body, not over a lambda the body returns, so a function returning a closure (like `Data.Text.Read`'s readers) has to be a partial of a helper. Renaming `where:` variables also misses names inside f-strings (a `NameError` at runtime; `System.FilePath` uses string concatenation instead), and wrongly renames attributes, method calls, and keyword arguments with the same name (`x = obj.x` reads `obj._coconut_where_x_0`, and `items = d.items()` calls `d._coconut_where_items_0()`), so `where:` variables need names that differ from the fields and methods around them.
- **Operator characters.** Custom operators can't contain `:`, so aeson's `.:` and `.:?` are the functions `field` and `fieldMaybe`, and `.=` is already a Coconut operator (augmented assignment of attribute access), so it's `pair`. `$!!` and `.!=` work.
- **Dunder methods on a `case data`.** Each case gets a generated `__add__`, `__mul__`, `__eq__`, and `__hash__`, and inherits `tuple`'s sequence methods, all ahead of the `case data` body in the MRO, so a body that defines them is silently ignored. `Prettyprinter.Doc` can't support `+` for concatenation (it has `<>` and `__radd__`, so `"x" <> doc` works).
- **Operator fixity.** Every custom operator has the same precedence, so ones Haskell declares `infixr 0` (QuickCheck's `==>`) need parentheses: `(x > 0) ==> (x * 2 > x)`.
- **Type-directed generation needs annotations.** QuickCheck picks generators by type inference; here `quickCheck` reads parameter annotations, so property lambdas have to be statement lambdas: `def (xs: list[int]) => ...`.
- **Repeated `_` parameters.** `(_, _) => x` isn't allowed (`match def` and `case def` accept repeated `_`, but lambdas don't), so ignoring several arguments takes `const(x)` or named parameters.
- **The formatter and operators that start with `.`.** It can't respace lines using `.&.` or `.|.`, and it rewrites `l .~ x` as `l .~x`.
- **Importing several operators.** `from m import operator </>, operator <.>` doesn't parse, so each operator needs its own import line.
- **`data` types are tuples.** A `data` value is a namedtuple, so it passes `isinstance(x, tuple)` (a Haskell tuple has to be recognized with `type(x) is tuple`), and it iterates over its fields: a `__iter__` defined on a `case data` base class is shadowed by `tuple.__iter__`, so `Logic` offers `results` and `__toList__` instead of being iterable.
- **Methods on a `case data`.** To pyright the type's name is the union of its cases, so a static method on it (`Logic.of(xs)`) is invisible (`Control.Monad.Logic` has a module-level `choose` instead), and `self` in its methods has a private base type that has to be cast back to the union before being returned or passed on.
- **Defining a function named after a builtin.** `def \zip(...)` or `def \any(...)` rebinds the name for the whole module, so the module's other functions (and the function itself) need `_builtins.zip` to reach the builtin; a call that's missed recurses forever (`Data.Text`, `Data.ByteString`).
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
| `Data.Graph`'s depth-first search (Haskell uses the `ST` monad with a mutable array) | no persistent set: `frozenset` and `frozendict` updates copy, so threading a visited set through a pure loop is quadratic | a local mutable `set` and an explicit stack (marked `# NOQA`) |
| `Data.Sequence`'s O(1) ends and O(log n) splits | no persistent sequence (finger tree or RRB vector) | tuples, so updates copy |
| `Data.Vector.Mutable` (`MVector` in ST) | no mutable array construct (by design) | a Python list behind an `MVector` class (marked `# NOQA`), whose operations are `IO` actions |
| `System.FilePath` | no path type or path functions | `os.path` (`splitPath` uses `re`) |
| `System.Directory` | no file-system functions | `os`, `shutil`, `tempfile` |
| `System.Process` | no process functions | `subprocess`, whose pipes are already Handles (Python file objects) |
| `Data.Text.Read` (`decimal`, `rational`, …) | no number-prefix parsing; `ReadP` would work, but a regex is shorter | `re` |
| STM's blocking `retry` | no locks, condition variables, or transactional memory | one global `threading.Condition`: transactions run one at a time, and `retry` waits for the next commit |
| QuickCheck's `Arbitrary` instances | no type-directed dispatch, and no random-number built-ins | `typing.get_type_hints`/`get_origin` to choose a generator from an annotation, and `random.Random` |
| aeson's `ToJSON`/`FromJSON` with Generic deriving | no type-directed dispatch or JSON support | the `json` module, plus `typing.get_type_hints`/`get_origin`/`get_args` to choose a decoder from the target type, which is passed explicitly (`decode(T.List[Person], s)`) |
| `System.Random`'s `Random` class (`random :: g -> (a, g)`) | no return-type dispatch, and no random-number built-ins | the type to generate is the first argument (`random(int, g)`, like `random @Int g`), and SplitMix64 is written out with Python ints masked to 64 bits |
| `makeLenses` | no anonymous records | `types.SimpleNamespace` of field lenses |
| Recursion schemes in constant stack (Haskell relies on laziness and a deep stack) | no mutable array or `ST`-style local mutation construct | `Data.Functor.Foldable` unrolls the structure into a Python list that a `for` loop appends to as it iterates (a breadth-first queue), and folds it back up by filling in a list from the end (both marked `# NOQA`) |
| `Read` | no parser combinators | a hand-written lexer and parser (and `Text.ParserCombinators.ReadP`) |

The Coconut bugs and feature requests these turned up are filed separately, each with a minimal reproduction.
