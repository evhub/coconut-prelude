# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

coconut-prelude implements Haskell's `base` library (the Prelude plus `Data.*`, `Control.*`, `Text.*`, `System.*`, and `Numeric`) in Python, using the Coconut functional programming language. It provides Haskell-style types (`Maybe`, `Either`, `Ordering`, `NonEmpty`, …), type classes implemented as dunder methods, operators, and functional programming utilities, all type-checked with pyright.

**Important**: All source code is written in Coconut (`.coco` files) in the `prelude-source/` directory. The `prelude/` directory contains generated Python files. Never edit those directly; rebuild instead.

## Coconut

Always try your best to use the most idiomatic Coconut rather than just writing Python. Refer regularly to [Coconut's documentation](https://raw.githubusercontent.com/evhub/coconut/refs/heads/master/DOCS.md) (or `coconut --ai-docs`) to understand all Coconut-specific features, and actively look for useful ways to use them.

The project compiles with `--strict --pure` (configured in `pyproject.toml` under `[tool.coconut]`), which means:
- No variable reassignment (even across `if` branches: use distinct names) and no mutation. Where mutation is truly needed (e.g. `IORef`), add `# NOQA (reason)`.
- No `for` or `while` loop that binds a name on each iteration (a `for` target, or an assignment, `with ... as`, `except ... as`, or pattern in the body): from Coconut dev17 that's a reassignment. Use a comprehension, `map`/`filter`/`reduce`/`scan`/`iterate`/`unfold`, tail recursion (Coconut's TCO makes it a loop, as in `Data.Graph`'s `dfs` and STM's `_attempt`), or `consume(map(f, xs))` for side effects; in tests, compare lists of results (`assert [f(x) for x, _ in cases] == [e for _, e in cases]`), use `tests/helpers.coco`'s `raised(thunk)` for expected exceptions, or `@pytest.mark.parametrize`. A loop that binds nothing (`while not ready(): ...`) is fine.
- Shadowing a builtin or imported name needs a backslash: `def \map(...)`, `\IOError = OSError`, `from x import \fmap`.
- Unused imports are errors, even if they're re-exported in `__all__`; mark re-export blocks with `)  # NOQA (re-exported)`, and `from x import operator <op>  # NOQA (re-exported)` lines likewise.
- `match` statements must be exhaustive, even ones with a single case (from dev10, also when the pattern looks inside a type imported from another module): write the `case Nothing():` rather than falling through to the code after the `match`.
- Match comprehensions (`x for Just(x) in xs`) raise on non-matching items, so filter with `isinstance` instead.

Write types in Coconut's type syntax, never with the `typing` forms it replaces (`--strict` flags `T.Callable`, but not every other slip): `A -> B` for `Callable[[A], B]`, `(A, B) -> C` for two arguments, `(...) -> C` for any arguments, and `() -> C` for none; `A$[]` for `Iterable[A]`, `A[]` for `Sequence[A]`, `A?` for `Optional[A]`, `A | B` for `Union[A, B]`, and `(A; B)` for `Tuple[A, B]`. That includes complicated ones: `(T.Any -> T.Any, T.Any$[]) -> T.Any$[]`, not `T.Callable[[T.Callable[[T.Any], T.Any], T.Iterable[T.Any]], T.Iterable[T.Any]]`. Write aliases as `type Name = ...` statements. Where a type is a runtime value (`coerce(tp, x)`, `cast(tp, x)`, `decode(tp, s)`, `random(tp, g)`, `arbitrary(tp)`), write it as a `type` alias in Coconut's syntax and pass the alias: `type Pair = (int; Sum[int])`, then `coerce(Pair, (1, 2))`. An alias's `__value__` is the `typing` form, and the prelude's functions that take types resolve aliases with `util.unalias` (any new one should too). Keep `typing` only for a class's bases, `T.cast(...)`, and `T.Tuple[A, ...]`, `T.List`, `T.Dict`, and `T.Iterator`, which have no shorthand. In a typed `case def`, write a default as `= ...` in the `type(...)` line (which is only an overload declaration) and give the real default in each case's pattern: `case(n, typ=int)`. A case's guard applies to the whole case and goes after its last parameter: `case(n, io if n < 0)`.

Write dispatch on an argument as the cases of a `case def` (guards, ``x `isinstance` T``, ``x `pred` `` checks), one case per branch, rather than a chain of `if`s; and never make a `case def`'s only case call a private helper that holds the real body. A case can have a full body: `case(x):` followed by statements, or `case(x) =` followed by a block whose last line is the value. The one exception is a hot interpreter loop (Prettyprinter's `_best`/`_fits`, Parsec's and Megaparsec's `_parse`/`_succeed`/`_fail`, Logic's `_pull`/`_answer`, Pipes' `_run`/`_request`/`_respond`): there, keep one `match` on the node being interpreted, since a `case def` re-checks all of its arguments for every case (as of dev13, a small `case def` tree fold still takes twice as long as the same `match`).

Match expressions write each case as `case P = value` (`case _ = ...` for the fallback); the old `case P: value` form is an error. Use them only to match something other than the function's own arguments (such as a field, `match self.getFirst:`); a function that matches on its arguments is a typed `case def`, and so is a union's `with:` method that matches on `self`: leave `self` untyped in the `type(...)` line (`type(self, func: A -> B) -> Maybe[B]`) and it gets the union's type.

## Common Commands

```bash
make setup         # Install dev dependencies (coconut-develop, pyright, pytest)
make build         # Compile .coco files to Python and type-check with pyright
make build-fast    # Compile without type checking (much faster)
make test          # Build, then run pytest on prelude/tests
make test-fast     # build-fast, then run pytest
make format        # Format the Coconut source (make format-check to check)
make watch         # Auto-recompile on source changes
make clean         # Remove all generated files
make docs          # Generate HTML documentation with pydoc
```

When iterating, `coconut prelude-source prelude --jobs sys` recompiles only changed files. Running pyright over everything takes a few minutes.

## Architecture

```
prelude-source/
├── __init__.coco            # re-exports Prelude
├── Prelude.coco             # Haskell's Prelude export list (+ extras), operators
├── main.coco                # backwards-compatible alias for Prelude
├── typevars.coco            # shared TypeVars
├── util.coco                # of, curried, uncurried, deriving, readable constructor registries
├── base/                    # the implementation that the public modules re-export
│   ├── instances.coco       # defines/method (how every type class method is looked up), @instance, @overloaded
│   ├── classes.coco         # Functor/Applicative/Monad/Semigroup/Monoid/Alternative dispatch,
│   │                        #   placeholders (Pure, Fail, Mempty, Empty), asTypeOf, rebuild
│   ├── types.coco           # Bool, Ordering, Maybe, Either, tuples, combinators, error/undefined
│   ├── enum.coco            # Enum and Bounded
│   ├── num.coco             # the numeric classes and functions; FloatingNumber is the base class of other types of numbers that `exp`, `sin`, … work on
│   ├── foldable.coco        # Foldable and Traversable
│   ├── show.coco, read.coco # Haskell-syntax show/read
│   ├── trampoline.coco      # stack-safe interpreter for IO, State, Reader, and STM
│   ├── io.coco              # the IO monad and basic I/O
│   ├── masking.coco         # asynchronous exceptions: masking, throwTo, interruptible waits, deadlock detection
│   ├── ioerror.coco         # IOErrorType and GHC's IOError fields on OSErrors
│   ├── do_notation.coco     # do notation from async functions (or generators), and among
│   ├── http1.coco           # HTTP/1.1's heads and bodies on a socket, which Warp and http-client share
│   ├── inttree.coco         # persistent maps from ints, for structures that change one entry at a time
│   ├── fields.coco          # where a type's elements are in its fields, from their annotations: deriving Functor, Foldable, and Traversable, and makeFree
│   ├── newtype.coco         # Wrapper/Newtype base classes for single-field wrappers
│   └── operators.coco       # custom operator definitions
├── Data/                    # Data.List (package, with NonEmpty, Split, and Extra), Text and ByteString (packages, with builders on base/builder.coco), Binary (+ Get, Put), Time (package), Maybe, Either,
│                            #   Monoid, Map, Set, HashMap, HashSet, Sequence, Vector (+ Mutable; Unboxed, Strict, Storable, Primitive, and Generic re-export it), Tree, Array (+ MArray, ST, IO, Unboxed), Vector.Algorithms (sorts and searches of a mutable vector's range; Common holds what they share), Map/Set/IntMap/IntSet/Sequence.NonEmpty (a frozendict, frozenset, or Seq subclass), Default, Graph (+ Inductive, a package: fgl's graphs, on base/inttree's persistent maps),
│                            #   Algorithm.Diff, DList, Colour (+ SRGB, Names, RGBSpace), Semiring/Star/Euclidean/Field/Ring (semirings), Functor.Foldable (recursion schemes), Functor.Classes, Functor/Foldable/Traversable.WithIndex, Functor.Rep and Distributive (functors with positions; `tabulate` takes something to be like first), Functor.Yoneda/Coyoneda/Day/Kan (kan-extensions), Bifunctor.* (types whose instances come from Bifunctor/Internal's `Bifunctorial`), Profunctor (a package; a type that holds profunctors gets every class from Internal's `Within`, and types that transform them use Bifunctor.Functor's `__bifmap__`, `__bibind__`, …), Functor.Apply/Alt/Bind/Extend, Semigroup.* and Semigroupoid (semigroupoids; its functions end in `1`), Key, Pointed, Machine (a package; Type holds the machines and their interpreter, and an input is described by an `Is`, a `T`, or a `Y`), Tagged, These, Semialign/Align/Crosswalk, Aeson (JSON; a package, with Types, Key, KeyMap, Text, TH), Yaml (on Aeson's conversions and Text.Libyaml's events; Internal decodes with a fold over them, + Config, Include, Pretty, Builder, TH), Csv (cassava; + Streaming, Builder), Heap, FingerTree (+ IntervalMap.FingerTree, PriorityQueue.FingerTree), OrdPSQ (psqueues), MultiSet/IntMultiSet, Bimap, Scientific, CaseInsensitive, Attoparsec (a package; Internal holds the parsers and their interpreter, which Text and ByteString share), Vault (Lazy, Strict), Cache (+ LRU, LRU.IO), Pool (+ Introspection; one timer thread at a time, only while something is idle), Either.Validation, UUID (+ V1, V3, V4, V5, Named, Util), Hashable, Conduit (a package; + Combinators, List, Lift, Attoparsec, Binary, Text, Zlib, Process, Foldl), Acquire, Typeable, Dynamic, Coerce, Char, …
├── Control/                 # Control.Monad (+ State, Reader, Writer, Cont, Except, Accum, Combinators and Permutations (parser-combinators), Extra, Fix, Free, Logic, Loops, Morph, Par, STM, Trans.*, IO.Class, ST), Lens (a package; optics are functions from profunctor to profunctor, built on Lens/Internal's `plain`/`withIndices`, plus a Lens module beside each type: Data.Aeson.Lens, …), Comonad (+ Env, Store, Traced, Cofree, Trans.*),
│                            #   Applicative, Exception, Arrow, Category, Concurrent (+ STM, whose TMQueue holds what the closable channels share, Async, QSem), Retry, Monad.Logger, Parallel.Strategies, DeepSeq, Foldl (a package; + NonEmpty, Text, ByteString), Scanl, Selective (+ Free), AutoUpdate, Debounce, Reaper (auto-update)
├── Text/                    # Read (+ Lex), Show (+ Pretty), Printf, ParserCombinators.ReadP/ReadPrec, Parsec (+ Char, Combinator, Expr, Token, Language, Perm, …), Megaparsec (+ Char, Byte, their Lexers, Error, …), PrettyPrint (the pretty package), Regex (+ TDFA, Posix, PCRE, Base; Internal holds the POSIX engine), Libyaml (Scanner, Parser, and Emitter port the C library's state machines, with a state that's a function in an immutable record), Mustache (+ Types, Parser, Compile, Render), XML (Stream/Internal's step functions, from a state and an input to a state and outputs, are the parser and renderer that conduits and whole documents share; Unresolved holds documents whose entities aren't known, which XML resolves; + Cursor), HTML (TagStream and DOM, step functions too; TagSoup, a package, has a lexer of its own, and Scalpel, scrapers over its tags: Select finds nodes with a stack of places to look, and Scrape and Serial share one ScraperT)
├── Debug/                   # Debug.Trace
├── GHC/                     # Stack, Records, Exts, Float, Conc
├── Test/                    # Test.QuickCheck (+ Monadic, All, and Instances, which arbitrary imports when it first runs: put a new type's instance there if filling in its fields could make an invalid value), Test.HUnit, Test.Hspec (Core holds Spec, Hooks, Formatters, and Runner; + Expectations, QuickCheck, Megaparsec, and Wai, whose WaiSession is an example by way of `__evaluateExample__`), Test.Tasty (Core holds the tree and results, Run its workers over STM; + HUnit, QuickCheck, Hedgehog, Bench, Golden, Options, Patterns, Providers, Ingredients, CmdLine, Runners)
├── System/                  # IO (+ Error), Exit, Environment, Timeout, Console.GetOpt, Console.Haskeline (a package: Command's CmdM is the union that Emacs and Vi build their keys' commands from; Term interprets it, and drawLineDiff is a pure function from one line to another; InputT is a ReaderT), FilePath, Directory, Process (+ Typed), Console.ANSI, Random (+ Stateful, and MWC, whose Distributions are samplers of a pure generator that `modifyGen` runs in any monad), CPUTime, Info, Mem (+ Weak, StableName), Clock (+ Seconds), Envy (settings from environment variables), FilePath/Glob, Log/FastLogger (LoggerSet holds the buffer)
├── Codec/                   # Compression.GZip, Zlib, and Zlib.Raw, on zlib (Zlib/Internal holds the parameters, errors, and both directions)
├── Development/             # Shake (the build system: Internal/Core has Rules and Actions and decides what to rebuild, on Pool's threads; Storage is the database's log, History the shared cache, Run and Args start it all, and Internal/Rules has a module for each kind of thing that can be needed), + FilePath, Command, Config, Database, Rule, Util
├── Criterion/               # the criterion package: Measurement (Types holds Benchmarkable and Benchmark, whose `env` gets a FakeEnvironment while benchmarks are listed), Analysis (on Statistics), Internal (running), Main (+ Options), Report, and EmbeddedData (the page, its styles, and the script that draws its charts)
├── Database/                # SQLite.Simple, on sqlite3 (FromRow and FromField resolve a type into a parser once per query)
├── Numeric/                 # Numeric, Numeric.Natural, AD (the ad package: Internal's numbers all go through `_apply`, with one table of derivatives; Forward, Reverse, and Tower keep different things, and a call's level tells nested calls apart), and the math-functions package (SpecFunctions, RootFinding, Series, Sum, Polynomial, MathFunctions), whose tests compare with SciPy's values
├── Statistics/              # the statistics package: Distribution (base classes whose dunder methods have defaults in terms of each other, and a module for each distribution, which `Internal.shown` and `readable_function` make Show and Read), Sample, Quantile, Test, Resampling (Internal holds it), Regression, and Matrix (dense-linear-algebra)
├── Linear/                  # the linear package: Internal's Vector does everything through `_elements`, `_with`, and `_positions`; Vector's `liftU2`/`liftI2` are Additive, also for lists and mappings; matrices are vectors of rows
├── Math/                    # NumberTheory.Logarithms (integer-logarithms)
├── Prettyprinter/           # Wadler/Leijen pretty printing (the prettyprinter package), + Util, Render (Text, String, Terminal, Util), Symbols
├── Pipes/                   # effectful streams (the pipes package): a frame-stack interpreter, + Prelude's stages and folds, Lift, and Core
├── Streaming/               # the streaming package: Internal (the Stream union, whose binds are frames that `expose` unwinds), Prelude (streams of Data.Functor.Of's elements), and functions of any functor
├── StmContainers/           # hash tables for STM: Internal (a tree of TVars, that splits as it fills), Map, Set, Multimap, Bimap; used through Focus.coco, ListT.coco, and DeferredFolds/UnfoldlM.coco
├── Crypto/                  # from crypton, on hashlib: Hash (+ Algorithms, a union whose values are passed first), MAC.HMAC, KDF.PBKDF2/Scrypt/HKDF, OTP, Random; Data/ByteArray (+ Encoding) is what their results are
├── Conduit.coco            # the conduit package: Data/Conduit (a frame-stack interpreter like Pipes', with leftovers), and its Combinators with a C after their names
├── Wuss.coco               # WebSockets over TLS, for clients (the wuss package)
├── Lucid/                   # HTML (the lucid package): Base (HtmlT, a WriterT over a Rope of elements), Html5, Bootstrap
├── Network/                 # URI (the network-uri package, + Lens), Mime, HTTP/Types (http-types), HTTP/Media (http-media), HTTP/Client (http-client: pooled connections, redirects, cookies; + TLS, MultipartFormData), HTTP/Simple and Conduit (http-conduit), Wai (Request, Response, Middleware; + Parse, Test, EventSource, UrlMap, Middleware/*, and Handler/Warp, WarpTLS, and WebSockets, a thread for each connection), WebSockets (Hybi13 encodes frames, Demultiplex joins them; an extension is a function on the parsing and writing of messages)
├── Web/                     # Scotty (+ Cookie, Session): ActionM is a ReaderT over IO, and ScottyM a State; Cookie; HttpApiData and FormUrlEncoded, which take the type to parse first
├── Servant/                 # the servant packages: API (Internal holds the Api, Combinator, and Endpoint classes, whose type parameters are what a server and a client are; `routesOf` flattens an API into routes, and `eachRoute` makes a client or links from one), Server (Internal turns each part of a route into Checks, done in the order of their stages, and routes requests with Haskell's Router), Client, Links; `/` is `:>` and `|` is `:<|>`
├── Safe/                    # total versions of partial functions (the safe package), + Exact and Foldable
├── UnliftIO/                # the unliftio package: other modules' functions through `lifted` and `unlifted` (Control/Monad/IO/Unlift), for any MonadUnliftIO
├── Hedgehog/                # the hedgehog package: Gen and Range (modules, whose types are Gen.Gen and Range.Range), Main, and Internal (Program is the interpreter that generators and properties share; Tree, Property, Runner, Report, State for state machines, Source for where things are)
├── Effectful/               # the effectful package: Internal (Eff, a function of an environment from effects to IORefs or Handlers, run by the trampoline; an operation is an Effect subclass's instance, and an action itself), Dispatch (Dynamic, Static), and the standard effects
├── Toml/                    # the tomland package: Type (TOML, whose `nested` is the form that codecs read; Edsl is separate, since its `table` isn't Codec's), Parser (on Megaparsec; Validate puts the items together), Codec (BiMap, Combinator, Generic; a TomlState writes)
├── Validation/, Refined/    # an Either that collects errors (validation-selective); values with a predicate, which is a value that has __validate__ (refined)
├── Witherable.coco          # filtering containers with effects
├── Extra.coco               # everything the extra package adds, from the Extra modules
├── Options/                 # Options.Applicative (the optparse-applicative package): Types, Common (the parser), Builder, Extra (running and failing), Help, BashCompletion
├── examples/                # complete programs (a language, a CSV report, a bank, a job runner, a runner of checks, a web application, a Servant service and its client, a chat room, a build program), tested by test_examples
└── tests/                   # pytest tests (test_*.coco)
```

### Design

- **Type classes are dunder methods** (`__fmap__`, `__pure__`, `__ap__`, `__bind__`/`__join__`, `__fail__`, `__mappend__`, `__mempty__`, `__empty__`, `__alt__`, `__toList__`, `__traverse__`, `__show__`/`__showsPrec__`, `__fromEnum__`/`__toEnum__`, `__minBound__`/`__maxBound__`). The generic functions in `base/` check for these first, then fall back to default instances for Python's built-in types. Static methods like `__pure__` are called on an example value. Code that works from a data type's annotations (Aeson, Binary, QuickCheck) gets its fields' types from `util.field_types(cls, args, owner)`, which fills in a generic type's arguments. Look a method up with ``x `defines` "__m__"`` and call it as `method(x, "__m__")(...)`, never with `hasattr` and `x.__m__(...)`: those miss the instances declared for other people's types with `@instance`. A `T.Protocol` for one of these methods (`SupportsFmap`, `Bifunctor`, …) makes its parameters positional-only (`def __fmap__(self, func: F, /)`): pyright matches a protocol's parameters by name otherwise, so an instance that names its parameter differently wouldn't match.
- **Monads are typed and awaitable.** Every monad has `Monadic[A]` as a base class (`data IO[A](...) from Monadic[A]`), where `A` is its result, so that `x = await m` in an `@do async def` block gives `x` its type. Type its methods generically (`def __bind__[B](self, func: A -> IO[B]) -> IO[B]`), and give a method that takes another action its own variable (`def __alt__[B](self, other: STM[B]) -> STM[A | B]`): `other: STM[A]`, or a method that returns a `T.List[A]` rather than an `A[]`, would make the type invariant, so `STM[Just[int]]` wouldn't be an `STM[Maybe[int]]`. Transformers take Haskell's parameters (`StateT[S, M, A]`; `M` is a bare type like `IO`, only for the reader, since there are no higher-kinded types), so annotate blocks over them too. Never return a bare `IO` (`IO[Unit]` for Haskell's `IO ()`): pyright tries every overload of `bind` on an unknown type, and nested lambdas make that exponential. Write new code and tests with more than two binds as `@do async def` blocks.
- **Return-type polymorphism** uses placeholder values (`Pure`, `Fail`, `Mempty`, `Empty`, all subclasses of `Polymorphic`), resolved against a concrete value with `asTypeOf`.
- **Sum types** are `union`s (generic where appropriate; variants are `data` statements, and shared methods go in a final `with:` block) so pyright checks exhaustiveness. `deriving(...)` in `util.coco` adds Ord/Enum/Bounded/Read.
- **Effects** (`IO`, `State`, `Reader`, `STM`) wrap either a primitive or a `Bind` node, and run through `trampoline.drive`, which relies on Coconut's TCO for stack safety. The monad transformers (`Control/Monad/Trans/`) also build `Bind` nodes, which their tail-recursive `_run` loops unwind; `lift(m)`/`liftIO(io)` return `Lift`/`LiftIO` placeholders resolved by the transformer they're bound into. Each transformer also defines `__controlT__` and `__resultT__` (`Control/Monad/Trans/Control.coco`), from which `catchError`, `listen`, `pass_`, `local`, `callCC`, `catch`, `mask`, and `generalBracket` are lifted through it, so a new transformer needs only those two and a new class only one lifting function. A class method whose type isn't known yet is a `ByType(name, func)` placeholder. The plain `State`, `Reader`, and `Writer` monads are `Generalizable`: bound into a transformer, their actions turn into those placeholders, and if a `do` block starts with them and goes on with a transformer's, `trampoline.advance` runs the plain ones and leaves the rest to the transformer. So a class method (`local`, `catchError`, `alt`, …) that a `Generalizable` action doesn't define goes on with `m.generalize()`. Resolve an action that's about to be run with `asActionOf` rather than `asTypeOf`, for a clear error if it's in the wrong monad.
- **Searches and folds** that must not overflow the stack use small interpreters too: `Logic` is a `union` of computation nodes (`_Alt`, `_Bind`, `_Interleave`, …) that the mutually tail-recursive `_pull`/`_answer` evaluate with an explicit frame stack, `Data.Binary.Get`'s decoders are interpreted by `_run` and its helpers with frames that remember where to go back to, `Parsec` and `Megaparsec` parsers are interpreted the same way (`_parse`/`_succeed`/`_fail`, with frames that implement Parsec's consumed/empty rules), `Attoparsec`'s `_run` does too, and returns a `Partial` holding its frames when the input runs out, `Prettyprinter` lays out a `Doc` with a tail-recursive `_best` over a stack of `(indent, flat?, doc)` items (with `_fits` doing the one-line lookahead), `Hedgehog`'s `Program`s, for generators and properties alike, are run by `evaluate`, which keeps the frames and the log at each thing drawn so that its shrinks can go on from there, and the recursion schemes in `Data/Functor/Foldable.coco` unroll a structure into a flat table of layers and fold it from the leaves up.
- **Asynchronous exceptions** (`base/masking.coco`, used by `Control/Exception/`): `throwTo` raises in another thread with `PyThreadState_SetAsyncExc`, or queues the exception while that thread is masked; `mask`/`restore` swap a per-thread masking state, without locks. An exception can arrive between any two bytecodes, even between a lock's `__enter__` and its `with` block, so hold locks only inside `_masked`. Any new blocking operation should wait with `_wait_until(step, ready, blocked)` or `_wait_on(cond, ready, blocked)`, where `blocked` makes the exception for when nothing can ever wake it (deadlock detection), or, if something outside the prelude can wake it, call `_interruptible_point()` in its loop. Write any new resource-handling combinator with `mask` and `onException`, as `bracket` and `modifyMVar` are.
- **`data` types are namedtuples**: `isinstance(x, tuple)` is true for them (use `_is_plain_tuple` to recognize Haskell tuples), and they iterate over their fields, and they have `tuple`'s methods (`__len__`, `__getitem__`, `__iter__`, …) unless a `data` body or a union's `with:` block overrides them.
- **Containers**: lists, tuples, and strs are Haskell lists (`rebuild` keeps the input's type); any Mapping is accepted as a `Data.Map` (Functor/Foldable/Traversable over values), and Data.Map functions return Coconut `frozendict`s; frozensets are `Data.Set`.

- **Back things with Coconut built-ins.** Part of the point of this project is to find out which Haskell features Coconut handles well, so use Coconut's own constructs wherever one fits (`fmap`, `lift`/`lift_apart`, `ident`/`const`/`flip`/`call`, `scan`/`iterate`/`cycle`/`unfold`/`flatten`/`cartesian_product`, `::` chaining, iterator slicing, `frozendict`, `collectby`/`mapreduce`, `thread_map`/`process_map`, `Expected`/`safe_call`, `makedata`, `ident(x, side_effect=...)`) rather than the Python standard library. When nothing fits, use plain Python and record the gap in `docs/haskell-in-coconut.md`.

### Haskell to Python Name Mappings

- `apply` = `($)`, `bind` = `(>>=)`, `seqM` = `(>>)`, `dot` = `(.)`, `ap` = `(<*>)`, `mappend` = `(<>)`, `alt` = `(<|>)`
- `not_`, `and_`, `or_`, `return_`, `break_`, `pass_`, `try_`, `finally_`, `bool_`: underscore suffix for names that are reserved or shadow important builtins
- `foldl_` = `foldl'` (a prime becomes an underscore)
- `at` = `(!!)`, `cons` = `(:)`, `chain` = `(++)`, `over` = `(%)`
- Custom Coconut operators (`>>>=`, `<$>`, `<>`, …) are defined in `base/operators.coco` and must be imported by name, several to a line (`from prelude import operator <>, operator <$>`). List them in `__all__` as `(<op>).__name__`: Coconut compiles that to the operator's mangled name (`_coconut_op_U3c_U3e`, …) as a literal string, which pyright can read.

## Development Workflow

1. Edit `.coco` files in `prelude-source/`
2. Run `make build` (or `make build-fast` while iterating)
3. Add tests in `prelude-source/tests/test_*.coco` and run `make test`
4. Run `make format`
5. Commit both the source and the regenerated `prelude/` files
