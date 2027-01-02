# coconut-prelude

An implementation of [Haskell's `base` library](https://hackage.haskell.org/package/base): the [Prelude](https://hackage.haskell.org/package/base/docs/Prelude.html) plus the most useful `Data.*`, `Control.*`, `Text.*`, `System.*`, and `Numeric` modules. It's written in [Coconut](http://coconut-lang.org) for Python 3.9+ and fully type-checked with [pyright](https://github.com/microsoft/pyright).

It's built to fit with Coconut (and Python) rather than fight it:

- **Sum types are `union`s**, so `Maybe`, `Either`, `Ordering`, and friends work with Coconut pattern-matching (`match Just(x) in m:`), and pyright checks that matches are exhaustive.
- **Type classes are dunder methods.** Write `__fmap__`, `__bind__`, `__mappend__`, … on your own types and every generic function (`fmap`, `bind`, `traverse`, `mconcat`, `show`, …) works on them.
- **Python's built-in types already have Haskell instances.** Lists and other sequences are Functors, Monads, Foldables, Traversables, and Monoids; functions are Reader monads; tuples and dicts are Monoids; and `show`/`read` use Haskell syntax for all of them.
- **Return-type polymorphism works.** `pure(x)`, `fail(msg)`, `mempty`, and `empty` are placeholders that take the right type from whatever they're combined with, so `Just(1) >>>= (x => pure(x + 1)) == Just(2)`.
- **Effects are stack-safe.** `IO`, `State`, and `Reader` run on a trampoline, so `mapM_` over a million actions or `forever` won't overflow the stack.
- **`do` notation is an `async def`.** `x = await m` is Haskell's `x <- m`, for every monad (lists included), and pyright knows the type of each `x` and checks the whole block. Generators work too, with `yield`.
- **Monads are typed.** `getLine` is an `IO[str]`, `newIORef(0)` is an `IO[IORef[int]]`, and `many1(digit)` is a `Parsec[List[str]]`.
- **You can declare instances for other people's types,** with `@instance(TheirType)`, and define type classes of your own, with `@overloaded`.

## Installation

```
pip install coconut-prelude
```

## Usage

```coconut
from prelude import *                  # Haskell's Prelude
from prelude import operator >>>=      # custom operators (Coconut only)
from prelude.Data.Map import ...       # other modules use their Haskell names
```

From Python, `from prelude import *` works the same way. Operators are available under their function names (e.g. `bind` for `>>=`).

### A taste

```coconut
from prelude import *
from prelude import operator >>>=
from prelude import operator <$>
from prelude.Control.Monad.State import State, get, put, evalState
from prelude.Text.Printf import printf
from prelude.Control.Monad import guard

# Maybe and Either are unions
safe_div = (x, y) => nothing if y == 0 else Just(x / y)
assert Just(10) >>>= safe_div$(?, 2) == Just(5.0)
assert (.+1) <$> Right(1) == Right(2)
assert traverse(x => safe_div(1, x), [1, 2, 0]) == nothing

match Just(x) in safe_div(1, 4):
    assert x == 0.25

# show and read speak Haskell
assert show(Just([Left(-1), Right("a")])) == 'Just [Left (-1),Right "a"]'
assert read("Just (-1)") == Just(-1)

# do notation, for any monad: await is <-, and the block ends in an action
@do
async def fresh_name(prefix: str) -> State[int, str]:
    n = await get
    await put(n + 1)
    return pure(prefix + show(n))
assert evalState(mapM(fresh_name, "xyz"), 0) == ["x0", "y1", "z2"]

def half(n: int) -> Maybe[int] = Just(n // 2) if n % 2 == 0 else nothing

@do
async def sum_of_halves(x: int, y: int) -> Maybe[int] = Just(await half(x) + await half(y))
assert sum_of_halves(2, 4) == Just(3)
assert sum_of_halves(2, 3) == nothing

# (Python's own types can't be awaited, so the list monad uses among)
@do
async def pythagorean(n):
    a = await among(range(1, n))
    b = await among(range(a, n))
    c = await among(range(b, n))
    await guard(a**2 + b**2 == c**2)
    return [(a, b, c)]
assert pythagorean(14) == [(3, 4, 5), (5, 12, 13), (6, 8, 10)]

# instances for types you don't own, and type classes of your own
from decimal import Decimal

@instance(Decimal)
class DecimalMonoid(Decimal):
    @staticmethod
    def __mempty__() = Decimal(0)

    def __mappend__(self, other) = self + other
assert mconcat([Decimal("1.5"), Decimal("2.5")]) == Decimal(4)

@overloaded
def describe(x) = "a " + type(x).__name__  # the default implementation

@instance(int, float)
class DescribeNumber:
    def __describe__(self) = "the number " + show(self)
assert [describe(x) for x in (1, 2.5, "s")] == ["the number 1", "the number 2.5", "a str"]

# IO actions are values; unIO runs them
main = mapM_(i => printf("%d squared is %3d\n", i, i * i), range(1, 4))
unIO(main)
```

For whole programs, see [`prelude-source/examples`](prelude-source/examples): a functional language with its parser, evaluator, and prompt, a language server for it that editors can use, a to-do list whose server and client come from one Servant API, a command that turns a CSV file into a page of HTML, a job runner over `ReaderT` and `UnliftIO`, a runner of checks that logs, retries, and keeps a database, a bank whose accounts many threads use at once, a link shortener, which is a web application with a database, a chat room over WebSockets, a compose file from a description in Dhall, a queue of tasks in PostgreSQL, a build program that makes a website out of notes in Markdown, a site of essays with topics and a feed, a board of tasks for the terminal, drawings of trees and snowflakes, balls that bounce in an animated GIF, a solver of sudokus, a café's fairest rota, guards who see all of an art gallery, a translator of simple Python to JavaScript, and a drawing of what a package's modules import.

## Modules

| Module | Contents |
| --- | --- |
| `prelude` / `prelude.Prelude` | Everything in Haskell's Prelude (plus a few extras like `do`, `among`, `of`, `curried`, `@deriving(Ord, Read)`, `instance`, `overloaded`) |
| `prelude.Data.List` | All of Data.List: `sortOn`, `groupBy`, `permutations`, `subsequences`, `transpose`, `isInfixOf`, `nub`, `zipWith3`, … |
| `prelude.Data.Maybe`, `.Either`, `.Tuple`, `.Bool`, `.Function`, `.Ord` | `fromMaybe`, `catMaybes`, `partitionEithers`, `on`, `fix`, `comparing`, `Down`, `clamp`, `bool_`, … |
| `prelude.Data.Monoid`, `.Semigroup` | `Sum`, `Product`, `Min`, `Max`, `Any`, `All`, `First`, `Last`, `Endo`, `Dual`, `Ap`, `Alt` |
| `prelude.Data.Monoid.Factorial`, `.Null`, `.Textual`, `.GCD`, `.LCM`, `.Monus`, `prelude.Data.Semigroup.Cancellative`, `prelude.Data.Monoid.Instances.Positioned`, … | The monoid-subclasses package: functions that work on text, lists, sets, mappings, numbers, and pairs of them alike. `stripPrefix("ab", "abc") == Just("c")`, `commonPrefix("prelude", "prefix") == "pre"`, `factors(Product(12)) == [Product(2), Product(2), Product(3)]` |
| `prelude.Data.Group` | Monoids whose values have inverses (the groups package): `invert`, `~~`, `pow`, and `generated`, the powers of a cyclic group's generator |
| `prelude.Data.Monoid.Action`, `.Inf`, `.Cut`, `.Split`, `.Deletable`, `.Recommend`, `.SemiDirectProduct`, `.Coproduct`, `.Endomorphism` | More monoids, and monoids that act on other types (the monoid-extras package) |
| `prelude.Data.Semiring` (`.Tropical`, `.Directed`), `prelude.Data.Star`, `.Euclidean`, `.Field`, `.Ring.Ordered` | Semirings, rings, and fields (the semirings package): `plus`, `times`, `zero`, `one`, `power`, `Tropical` for shortest paths, `star`, `gcdExt`, … |
| `prelude.Data.Functor` (`.Identity`, `.Const`, `.Compose`, `.Product`, `.Sum`) | Functor utilities and the standard functors |
| `prelude.Data.Functor.Contravariant` | `contramap`, `>$<`, `Predicate`, `Comparison`, `Equivalence`, `Op` |
| `prelude.Data.Functor.Contravariant.Divisible`, `.Compose` | Consumers made of the ones for their parts (the contravariant package): `divide(user, Predicate(str.isalpha), Predicate((.>=18)))`, `conquer`, `choose`, `lose` |
| `prelude.Data.Bifunctor`, `.Bifoldable`, `.Bitraversable` | `bimap`, `first`, `second`, `bifoldMap`, `bitraverse`, … over `Either`, tuples, and `Const` |
| `prelude.Data.Bifunctor.*`, `prelude.Data.Biapplicative` | The bifunctors package: `Biff`, `Clown`, `Joker`, `Fix`, `Flip`, `Join`, `Product`, `Sum`, `Tannen`, `Biap`; and `bipure`, `biliftA2`, `<<*>>`, `traverseBia` |
| `prelude.Data.Foldable`, `.Traversable` | The Foldable and Traversable classes |
| `prelude.Data.Char`, `.String` | Character classification (with Haskell's semantics), `GeneralCategory`, `digitToInt`, … |
| `prelude.Data.CaseInsensitive` | Strings that compare and hash regardless of case: `mk`, `original`, `foldedCase` |
| `prelude.Data.Int`, `.Word` | Fixed-width integers (`Int8`…`Int64`, `Word`, `Word8`…`Word64`) that wrap on overflow |
| `prelude.Data.Ratio`, `.Complex`, `.Bits` | `approxRational`, `mkPolar`, `.&.`, `.\|.`, `popCount`, `rotate`, … |
| `prelude.Data.Decimal` | Decimal numbers that know how many places they have, as for money (the Decimal package): `Decimal(2, 1999)`, `roundTo`, and `divide` and `allocate`, whose parts always add up |
| `prelude.Data.Scientific` | Exact decimal numbers as a coefficient and an exponent (the scientific package), safe with huge exponents such as `1e1000000000`: `toBoundedInteger`, `floatingOrInteger`, `formatScientific`, … |
| `prelude.Data.IORef`, `.Void`, `.Unique`, `.Proxy` | Mutable references in IO; the uninhabited type; unique identifiers; proxies |
| `prelude.Data.Ix` | `range_`, `index`, `inRange`, `rangeSize` (including tuple indices) |
| `prelude.Data.Map.NonEmpty`, and for `.Set`, `.IntMap`, `.IntSet`, `.Sequence` | Maps, sets, and sequences that can't be empty (the nonempty-containers package): `NEMap`, `NESet`, `NESeq`, `insertMap`, `nonEmptyMap` |
| `prelude.Data.Map.Monoidal`, `.IntMap.Monoidal`, `.HashMap.Monoidal` | Maps whose `<>` combines the values of keys that they share (the monoidal-containers package): `foldMap(w => MonoidalMap({w: Sum(1)}), words)` counts words |
| `prelude.Data.MemoTrie` | `memo`, `memo2`, `memo3`, `memoFix`, and `mup` (the MemoTrie package) |
| `prelude.Data.MemoCombinators` | Ways to remember a function's results, put together from smaller ones (the data-memocombinators package): `integral`, `list(char)`, `memo2`, `pair`, `switch`, `arrayRange`, `chunks`; for arguments that can't be hashed, and for choosing what to keep |
| `prelude.Data.Default` | `def_(tp)`, a type's default value (the data-default package): `def_(Options)._replace(width=80)` |
| `prelude.Data.Map`, `.Set`, `.IntMap`, `.IntSet` | Immutable, hashable maps and sets: Coconut `frozendict`s and `frozenset`s; `Data.Map.Merge.Strict` (and `.Lazy`, and `Data.IntMap.Merge`) (and `Data.Map.Merge.Set`, `Data.Set.Merge`) for merging with tactics (`merge`, `mergeA`, `preserveMissing`, `zipWithMatched`, `traverseMissing`, …) |
| `prelude.Data.HashMap.Strict` (`.Lazy`), `prelude.Data.HashSet` | The unordered-containers API (`lookupDefault`, `alterF`, `compose`, `toMap`, …) on the same `frozendict`s and `frozenset`s |
| `prelude.Data.MultiSet`, `.IntMultiSet`, `prelude.Data.Bimap` | Immutable sets that count how often each element is in them (the multiset package): `occur`, `insertMany`, `foldOccur`, …; maps that can be looked up in both directions (the bimap package): `lookupR`, `twist`, `tryInsert`, … |
| `.Strict` and `.Lazy` modules | `Data.Map.Strict`, `Data.IntMap.Strict`, `Control.Monad.State.Strict`, `Control.Monad.Trans.Writer.Strict`, `Data.Text.Lazy`, `Data.ByteString.Lazy`, … (and the `.Lazy` ones) re-export their base modules, since Python is strict |
| `prelude.Data.Sequence` | `Seq`, a data type with a starred field (`Seq(x, *rest)` matches it), with `viewl`/`viewr`, `index`, `adjust`, `insertAt`, `chunksOf`, … |
| `prelude.Data.Tree` | Rose trees (`Node`) with Functor/Foldable/Traversable/Monad instances, `foldTree`, `unfoldTree`, `levels`, `drawTree` (all stack-safe) |
| `prelude.Data.Tree.DUAL` | Trees with monoidal annotations that go up, and ones that go down (the dual-tree package) |
| `prelude.Data.UnionFind` (`.IO`, `.ST`, `.IntMap`) | Which things are the same as which (the union-find package): `fresh(x)`, `union(p, q)`, `equivalent(p, q)` |
| `prelude.Data.Array` (`.IArray`) | Immutable arrays indexed by any `Ix` type: `listArray`, `accumArray`, `index` (`!`), `update` (`//`), `ixmap`, `genArray`, `foldlArray`, … |
| `prelude.Data.Array.MArray`, `.ST`, `.IO`, `.Unboxed` | Mutable arrays in `ST` or `IO` (`newArray`, `readArray`, `writeArray`, `freeze`, `thaw`, `runSTArray`); `UArray` |
| `prelude.Data.Massiv.Array` (`.Numeric.Integral`, `.Unsafe`), `.Data.Massiv.Vector` | Arrays of any number of dimensions (the massiv package; import it qualified): `A.makeArray(A.Par, (9, 9), def ((i, j)) => i * j)` only calculates what's needed, so that maps and slices make no arrays in between, and `A.computeAs(A.P, arr)` does all of it, with several threads if it says so; `arr !> 2`, `a !><! b`, folds of rows or columns, `extract_`, `concat_`, `transpose`, `upsample`, …; stencils (`A.mapStencil(A.Edge(), A.avgStencil((3, 3)), image)`), convolution, integrals, mutable arrays, and streams of elements |
| `prelude.Data.Vector` (`.Mutable`) | The vector package on tuples (import it qualified): `generate`, `index`/`!?`, `update` (`//`), `slice`, `imap`, `ifoldl`, `izipWith`, `backpermute`, `accum`, `uniq`, `prescanl`/`postscanl`, …; mutable vectors in ST/IO (`read`, `write`, `swap`, `nextPermutation`, slices that share storage) with `create`, `modify`, `thaw`, and `freeze`; the monadic, indexed, and right-to-left variants (`generateM`, `ifoldM`, `iscanr`, …), and `.Unboxed`, `.Strict`, `.Storable`, and `.Generic` under their own names |
| `prelude.Data.Vector.Algorithms` (`.Intro`, `.Merge`, `.Tim`, `.Insertion`, `.Heap`, `.Radix`, `.Optimal`, `.Search`) | Sorting, selecting from, and searching mutable vectors in place (the vector-algorithms package): `V.modify(Intro.sort, v)`, `partialSort`, `binarySearchL`, and `nub` |
| `prelude.Data.Graph` | `buildG`, `graphFromEdges`, `dfs`, `topSort`, `scc`, `stronglyConnComp`, `reachable`, … |
| `prelude.Data.Graph.AStar` | The shortest path by A* (the astar package): `aStar(neighbors, distance, guess, isGoal, start)`, and `aStarM` |
| `prelude.Data.Graph.Inductive` (`.Graph`, `.Basic`, `.Query`, `.NodeMap`, `.Example`, …) | The fgl package: graphs with labeled nodes and edges that are taken apart node by node, with `match(v, g)` and `context & g`, so graph algorithms can be written as recursions (changing a graph takes time in proportion to a node's edges, not to the graph); depth-first and breadth-first searches, `topsort`, `scc`, `components`, `sp` (shortest paths), `msTree`, `maxFlow`, `dom`, `bcc`, `ap`, `gvdOut`, `indep`, `trc`, …, and `NodeMap` to make graphs from labels |
| `prelude.Data.Typeable`, `.Dynamic` | `typeOf`/`typeRep` built from values and annotations (`typeOf(Just([1]))` shows as `Maybe [Integer]`, functions as `Integer -> Integer`), `cast`, `eqT`, `funResultTy`; `toDyn`, `fromDynamic`, `fromDyn`, `dynApply`, `dynApp` |
| `prelude.Data.Functor.Classes` | `liftEq`, `liftCompare`, `liftShowsPrec`, `eq1`, `compare1`, `showsPrec1`, their `2` versions for Bifunctors, `showsUnaryWith`: work for any Functor, the way derived instances do |
| `prelude.Data.Data`, `.Generics` | Generic programming (syb): `gmapT`, `gmapQ`, `toConstr`, `dataTypeOf`, and `everywhere`, `everything`, `mkT`, `mkQ`, … over any `data` type |
| `prelude.Data.Generics.Uniplate` (`.Data`, `.Operations`, `.Zipper`) | Traversals of any type, without writing anything for it (the uniplate package): `universe(e)`, `transform(simplify, e)`, and `rewrite`, or `transformBi(Expr, simplify, program)` for every `Expr` inside of something else |
| `prelude.Data.Generics.Product`, `.Sum`, `.Labels`, `.Wrapped` | Optics for any data type, namedtuple, or dataclass, without making them first (the generic-lens package): `field("name")`, `position(1)`, `typed(int)`, `types(str)`, `super_(Animal)` for the part of a record that's another record, and prisms for constructors by name (`_Ctor`), by what they hold (`_Typed`), or for a union that's part of another (`_Sub`) |
| `prelude.Data.Type.Equality`, `.Coercion` | `Refl`, `castWith`, `testEquality`; `Coercion`, `coerceWith` |
| `prelude.Data.Containers.ListUtils` | `nubOrd`, `nubOrdOn`, `nubInt`, `nubIntOn` |
| `prelude.Data.Coerce` | `coerce(tp, x)`: wrap and unwrap newtypes anywhere inside tuples, lists, Maybes, Eithers, Map values, and functions (`coerce(T.List[Sum[int]], [1, 2])`, or in Coconut's syntax, `coerce(type Sum[int][], [1, 2])`) |
| `prelude.Data.Foldable1` | Folds over non-empty structures: `foldMap1`, `fold1`, `foldrMap1`, `foldlMap1`, `intercalate1`, `head`, `last`, `toNonEmpty`, … |
| `prelude.Data.Time` (`.Calendar` with `.OrdinalDate`, `.WeekDate`, `.Month`, `.Quarter`, `.Julian`, and `.Easter`, `.Clock` with `.POSIX`, `.System`, and `.TAI`, `.LocalTime`, `.Format` with `.ISO8601`) | The time package: `Day` with no year limits (`fromGregorian`, `addGregorianMonthsClip`, `dayOfWeek`, week dates), `UTCTime`, picosecond `DiffTime`/`NominalDiffTime` that act as numbers, `getCurrentTime`, `TimeOfDay`, `LocalTime`, `TimeZone`, `ZonedTime` with the system zone, `formatTime`/`parseTimeM` with strftime specifiers and padding modifiers, calendar differences (`diffGregorianDurationClip`), periods of days, and ISO 8601 `Format`s that both show and parse (`iso8601Show`/`iso8601ParseM`, `intervalFormat`, `durationTimeFormat`, …) |
| `prelude.Data.Time.Zones` (`.All`) | The offsets that places have had (the tz package): `loadTZFromDB("Europe/Paris")`, `utcToLocalTimeTZ`, and `localTimeToUTCFull`, which says if a time of day is skipped or there twice |
| `prelude.Data.These` (`.Combinators`), `prelude.Data.Semialign`, `.Align`, `.Crosswalk` | The these and semialign packages: `This`/`That`/`These` (a Semigroup, Bifunctor, and Monad that collects its "here" values), `these`, `mergeThese`, `partitionThese`, `catHere`, `assocThese`, …; `align`/`alignWith` (`align([1, 2, 3], "ab") == [These(1, "a"), These(2, "b"), This(3)]`) for lists, lazy iterables, Maybe, Maps, NonEmpty, Seq, Tree, and functions, `salign`, `padZip`, `unalign`, `nil`, and `crosswalk`/`sequenceL` |
| `prelude.Data.Version` | `Version`, `showVersion`, and `parseVersion` (a `ReadP` parser) |
| `prelude.Data.Versions` | The version numbers of software, of whatever kind (the versions package): `versioningQ("1.2.3-rc1") < versioningQ("1.2.3")`, `semver`, `pvp`, `over(patch, (. + 1), "1.2.3") == "1.2.4"` |
| `prelude.Data.List.NonEmpty` | Non-empty lists |
| `prelude.Data.Text` (`.IO`, `.IO.Utf8`, `.Read`, `.Encoding`, `.Encoding.Error`, `.Lazy.Builder`) | The text package's API on `str` (import it qualified): `splitOn`, `breakOn`, `strip`, `justifyLeft`, `toCaseFold`, `commonPrefixes`, …; `decimal`/`signed`/`rational` readers; `encodeUtf8`/`decodeUtf8_`, `decodeUtf8With` (`lenientDecode`, `ignore`, …), and `streamDecodeUtf8` for input in pieces; a `Builder` with a constant-time `<>` (with `.Int` and `.RealFloat`) |
| `prelude.Data.Text.Normalize` | Unicode's normal forms (the unicode-transforms package): `normalize(NFKC(), text)` |
| `prelude.Data.Map.Ordered`, `prelude.Data.Set.Ordered`, `prelude.Data.SortedList` | Maps and sets that keep the order of insertion (ordered-containers): `menu >\| ("tea", 1)`, `m1 \|<> m2`, …; and lists that are always sorted, and can be infinite (sorted-list) |
| `prelude.Data.BloomFilter` (`.Easy`, `.Mutable`, `.Hash`) | Sets in very little memory that are sometimes wrong about what's in them (the bloomfilter package): `easyList(0.01, words)` |
| `prelude.Text.EditDistance` | How many edits there are between two strings, with a cost for each kind (the edit-distance package) |
| `prelude.Data.Vector.Distance` | The fewest changes that make one list another, with costs of your own (the edit-distance-vector package) |
| `prelude.Text.Fuzzy`, `prelude.Text.Numeral.Roman`, `prelude.Data.Duration` | Searches as an editor's for files, `simpleFilter("vm", names)` (the fuzzy package); Roman numerals, `toRoman(1999) == "MCMXCIX"` (roman-numerals); and lengths of time as people say them, `humanReadableDuration(4 * hour + 2 * minute) == "4 hours 2 min"` (human-readable-duration) |
| `prelude.Data.Text.Metrics` | How different two texts are (the text-metrics package): `levenshtein`, `damerauLevenshtein`, `hamming`, `jaro`, `jaroWinkler`, `overlap`, `jaccard` |
| `prelude.Data.FuzzySet` (`.Simple`) | Finding what a misspelled text was meant to be (the fuzzyset package): `find("jamica", fromList(countries))`, `closestMatch`, `findOneMin`, and actions with a set in the `FuzzySearch` monad |
| `prelude.Text.PhoneticCode.Soundex`, `.Phonix` | Codes that are the same for names that sound alike (the phonetic-code package): `soundexNARA("Robert") == "R163"`, `phonix("Knight") == phonix("night")` |
| `prelude.Witch` (`.Encoding`) | Converting between types (the witch package): `into(int, Int8(3))`, `tryInto(Word8, 300)`, which says why it can't, `unsafeInto`, `over`, `via`, encodings (`into(UTF_8, "é")`), and your own conversions with `@From` and `@TryFrom` |
| `prelude.Algorithms.NaturalSort` | Sorting text with the numbers in it by their size, so that `file9` is before `file10` (the natural-sort package): `sorted(files, key=sortKey)` |
| `prelude.Data.Discrimination` | Grouping, sorting, and joining by how values are made rather than by comparing every pair (the discrimination package): `group`, `sort`, `nub`, `toMap`, `inner`/`outer`/`leftOuter`/`rightOuter` joins, and orders of your own from `contramap`, `divide`, `choose`, and `desc` |
| `prelude.Data.ByteString` (`.Char8`, `.Lazy`, `.Short`, `.Builder`) | The bytestring API on `bytes` (import it qualified): Word8 elements as ints, or as one-character strs in `Char8` (`pack`/`unpack`, `split`, `breakSubstring`, `spanEnd`, `unfoldrN`, `readInt`, `words`/`lines`, binary file and handle I/O, …); `Builder` puts a long ByteString together in linear time, with encodings for every size of number (`word16BE`, `doubleLE`, `intDec`, `wordHex`, …) |
| `prelude.Data.Hashable` | `hash`, `hashWithSalt`, and `Hashed`: hashes that are the same every time a program runs |
| `prelude.Data.UUID` (`.V1`, `.V3`, `.V4`, `.V5`, `.Util`) | The uuid package: `UUID`, `nextRandom`, `generateNamed`, `fromString`, `toByteString`, `version`, …; `UUID`s are `Read`, `Random`, `Binary`, and JSON values and keys |
| `prelude.Data.ByteString.Base16`, `prelude.Data.ByteString.Base32` (`.Hex`), `prelude.Data.ByteString.Base64` (`.URL`) | `encode`, `decode` (which says what's wrong), `decodeLenient`, `encodeUnpadded`, … |
| `prelude.Crypto.Hash` (`.Algorithms`), `prelude.Crypto.MAC.HMAC`, `prelude.Crypto.KDF.PBKDF2` (`.Scrypt`, `.HKDF`), `prelude.Crypto.OTP`, `prelude.Crypto.Random` | Hashes, message authentication, keys from passwords, and one-time passwords (from the crypton package, on Python's `hashlib`): `hashWith(SHA256(), b"hello")`, `hmac(SHA256(), key, message)` |
| `prelude.Crypto.PubKey.RSA` (`.PKCS15`, `.PSS`, `.OAEP`), `prelude.Data.X509.Memory` | RSA keys, signatures, and encryption (crypton), and reading keys of any kind from PEM files (crypton-x509-store) |
| `prelude.Crypto.PubKey.ECC` (`.Types`, `.Prim`, `.ECDSA`, `.DH`, `.Generate`), `prelude.Crypto.PubKey.Ed25519`, `.Ed448`, `.Curve25519`, `.Curve448`, `prelude.Crypto.Error` | Elliptic curves (crypton): signatures and shared secrets, with the SEC's 33 curves or the newer ones: `Ed25519.sign(key, public, message)`, `Curve25519.dh(theirs, mine)` |
| `prelude.Crypto.Cipher.AES`, `.ChaCha`, `.ChaChaPoly1305`, `.Types`, `prelude.Crypto.MAC.CMAC`, `.Poly1305`, `prelude.Crypto.Data.Padding` | Encryption (crypton): AES in any mode, and ChaCha20, alone or with a tag that tells whether the message was changed: `aeadSimpleEncrypt(aead, header, message, 16)` |
| `prelude.Crypto.Skein` | The Skein hash functions, and codes from them (the skein package) |
| `prelude.Crypto.JWT`, `prelude.Crypto.JOSE` (`.JWK`, `.JWS`, …) | JSON web tokens, keys, and signatures (the jose package), with any kind of key: `verifyClaims(settings, keys, token)` checks who a token is from, who it's for, and when it's valid |
| `prelude.Data.Password` (`.Scrypt`, `.PBKDF2`, `.Validate`) | Passwords, kept as hashes that are slow to guess, and policies for new ones (the password package) |
| `prelude.Web.JWT` | JSON web tokens, signed with a secret or an RSA key (the jwt package, which is smaller than `Crypto.JWT`): `encodeSigned`, `decodeAndVerifySignature` |
| `prelude.Web.Sqids` | Short IDs for numbers, and the numbers again (the sqids package): `sqids(encode([1, 2, 3])) == Right("86Rf07")`, with an alphabet, a length, and words to leave out |
| `prelude.Web.Hashids` | The older form of Sqids, with a salt (the hashids package): `encodeList(hashidsSimple(b"this is my salt"), [1, 2, 3]) == b"laHquq"` |
| `prelude.Data.ByteArray` (`.Encoding`) | Functions of anything made of bytes (the memory package): `convert`, `constEq`, `xor`, `ScrubbedBytes`, `convertToBase(Base64URLUnpadded(), b)` |
| `prelude.Data.Binary` (`.Get`, `.Put`, `.Builder`) | Binary serialization (the binary package), in the same format as Haskell's: `encode(x)` and `decode(tp, bs)` with conversions chosen by type, down to a data type's `Word8` fields; the `Get` monad (`getWord16be`, `isolate`, `lookAhead`, `label`, `runGetIncremental` for input that arrives in pieces; stack-safe) and the `Put` monad |
| `prelude.Data.Aeson` | JSON (the aeson package): the `Value` sum type, `encode`/`decode`/`eitherDecode` with conversions chosen by type (`decode(T.List[Person], s)`), Generic-style encodings of `data` types and unions, aeson's error messages with paths (`Error in $[0].age: …`), `withObject`, `field` (`.:`), `fieldMaybe` (`.:?`), and `.!=`; `Options` for how a type converts (`deriveJSON`, `genericToJSON`, `fieldLabelModifier`, `sumEncoding`, …), instances for `Data.Time` and the prelude's containers, and `.Types`, `.Key`, `.KeyMap`, `.Text`, and `.TH` |
| `prelude.Data.Aeson.Diff` (`prelude.Data.Aeson.Patch`, `prelude.Data.Aeson.Pointer`) | What changes between two JSON documents, as a JSON patch, and applying patches (the aeson-diff package) |
| `prelude.Data.Aeson.Encode.Pretty` | JSON with indentation, an order of keys, and a format of numbers (the aeson-pretty package) |
| `prelude.Data.Yaml` (`.Config`, `.Include`, `.Pretty`, `.Builder`, `.TH`) | YAML (the yaml package), with Aeson's conversions: `encode(x)`, `decodeThrow(Config, text)`, `decodeFileEither(Config, path)`, anchors and merge keys, errors with lines and columns; `loadYamlSettings(Settings, paths, defaults, useEnv)` merges files and environment variables |
| `prelude.Toml` (`.Codec`, `.Parser`, `.Type`, `.Type.Edsl`) | TOML (the tomland package), with codecs that read and write: `decode(genericCodec(Config), text)`, `encode(codec, config)`, or by hand with `text`, `int`, `table`, `arrayOf`, …; every error is reported, not only the first |
| `prelude.Dhall` (`.Core`, `.Parser`, `.TypeCheck`, `.Import`, `.Format`, `.Lint`, `.Freeze`, `.Diff`, `.Marshal.Decode`, `.Marshal.Encode`) | Dhall, a language for configuration with types, functions, and imports (the dhall package): `input_(Config, text)` and `inputFile(Config, path)` check a program against a `data` type's fields before they make one, functions included (`input_(type int -> int, ...)`), and `inject(Config).embed(x)` writes one |
| `prelude.Dhall.JSON`, `.JSONToDhall`, `.Yaml` | JSON and YAML from Dhall, and Dhall from JSON and YAML (the dhall-json and dhall-yaml packages) |
| `prelude.Codec.CBOR` (`.Term`, `.Encoding`) | CBOR's values and their encodings (the cborg package): `encodeTerm`, `decodeTerm`, `encodeListLen(2) <> encodeInt(1) <> encodeString("a")` |
| `prelude.Data.BEncode` (`.Reader`) | BitTorrent's format of data (the bencode package): `bPack`, `bRead`, and readers of the values in it |
| `prelude.Codec.Serialise` | Any value as bytes, the same ones as Haskell's (the serialise package): `serialise(x)`, `deserialise(Config, data)`, `writeFileSerialise`, `readFileDeserialise` |
| `prelude.Data.SafeCopy` | Bytes that can still be read after their type has changed (the safecopy package): `@deriveSafeCopy(1, extension(Old, migrate))` above the new type, `safePut(x)`, `safeGet(Config)` |
| `prelude.Data.Avro` (`.Schema`, `.JSON`, `.Codec`, `.Deriving`) | Apache Avro: values in few bytes, with schemas that are made from types, and that can change between writing and reading (the avro package) |
| `prelude.Proto3.Suite` (`.JSONPB`, `.DotProto`, `.DotProto.Generate`), `prelude.Proto3.Wire.Encode`, `.Decode` | Protocol Buffers from data types, their JSON, and reading, writing, and compiling `.proto` files (the proto3-suite and proto3-wire packages) |
| `prelude.Data.MessagePack` (`.Object`, `.Get`, `.Put`) | Any value as MessagePack, and back (the msgpack packages) |
| `prelude.Text.Libyaml` | YAML as a conduit of events (the libyaml package), for tags, anchors, styles, and marks: `decode(text) .\| encode` |
| `prelude.Prettyprinter` | Wadler/Leijen pretty printing (the prettyprinter package): `group`, `nest`, `align`, `hang`, `sep`/`vsep`/`fillSep`, `list`/`tupled`, `fill`, `<+>`, annotations, and `layoutPretty` with page and ribbon widths (stack-safe), `layoutSmart`, renderers for HTML-like trees and ANSI terminals (`.Render.Util.SimpleDocTree`, `.Render.Util.StackMachine`, `.Render.Terminal`), `.Util`'s `reflow`, and Unicode symbols (`.Symbols.Unicode`) |
| `prelude.Text.Pretty.Simple`, `prelude.Debug.Pretty.Simple` | `pPrint`, `pShow`, and `pTraceShow`, which indent any value over several lines, in color on a terminal (the pretty-simple package) |
| `prelude.Text.Show.Pretty` | `pPrint` and `ppShow`, which lay out what `show` gives for any value over several lines (the pretty-show package); `reify` reads it into a tree |
| `prelude.Text.PrettyPrint` (`.HughesPJ`, `.HughesPJClass`) | The pretty package: `<>`, `<+>`, `$$`, `$+$`, `sep`/`cat`/`fsep`/`fcat`, `nest`, `hang`, `punctuate`, `render`, styles and `fullRender`, and `prettyShow` for types that define `__pPrintPrec__` |
| `prelude.Options.Applicative` | Command-line parsing (the optparse-applicative package): `option`, `strOption`, `flag`, `switch`, `argument`, readers (`auto`, `str_`, `eitherReader`, `maybeReader`), modifiers (`long`, `short`, `metavar`, `help`, `value`, `showDefault`, `hidden`), parsers combined with `<*>`, `<\|>`, `many`, `some`, and `optional`, subcommands (`subparser`/`hsubparser` with `command`), `helper`, `execParser`/`execParserPure`, and optparse's usage lines, wrapped `--help` text (with `Doc`s, styles, and `parserOptionGroup`/`commandGroup` titles), `Missing:` errors, "Did you mean this?" suggestions, preferences (`disambiguate`, `columns`, `helpShowGlobals`, `subparserInline`, …), and bash, zsh, and fish completion (`completeWith`, `action`, `completer`) |
| `prelude.Options.Generic` | A command line from a type (the optparse-generic package): `await getRecord(Greet, "Greets someone")`, where a `T.Annotated[str, Help("Who to greet"), Short("n")]` says more about a field, and a union's constructors are commands |
| `prelude.Data.Profunctor` | Profunctors (the profunctors package): `dimap`, `lmap`, `rmap`, Strong (`first_`, `second_`, `strong`), Choice (`left_`, `right_`), Closed (`closed`, `curry_`), Mapping (`map_`), Traversing (`wander` over Control.Lens traversals, `traverseP`), Costrong (`unfirst`), and Cochoice (`unleft`), for functions, every `Arrow`, and the `Star`, `Costar`, and `Forget` profunctors |
| `prelude.Data.Profunctor.*` | The rest of the profunctors package: `Procompose` and `Rift`, `Ran`, `Cayley`, `Yoneda`, `sieve` and `tabulate`, and each class's free and cofree profunctors (`Tambara`, `Pastro`, `Closure`, …) |
| `prelude.Data.Functor.Rep`, `prelude.Data.Distributive` | Functors with a fixed set of positions (the adjunctions and distributive packages): `index`, `tabulate`, `distribute`, `cotraverse`, for functions, `complex`, `Compose`, …, and a `data` type with `@deriving(Representable)` |
| `prelude.Control.Comonad.Representable.Store` | `Store` on a table rather than a function, so `extend` works out each position once |
| `prelude.Data.Functor.Yoneda`, `.Coyoneda`, `.Day`, `.Kan.Ran`, `.Kan.Lan`, `prelude.Control.Monad.Codensity`, `prelude.Control.Comonad.Density` | The kan-extensions package: `liftCoyoneda` makes an instruction without a `Functor` instance work in a `Free` monad, and `Codensity(withFile(path, ReadMode))` opens a file for the rest of a `do` block |
| `prelude.Data.Functor.Apply`, `.Alt`, `.Bind`, `.Extend`, `prelude.Data.Semigroup.Traversable`, `.Foldable`, `prelude.Data.Semigroupoid`, … | The semigroupoids package: classes without an identity, for mappings and what isn't empty. `liftF2((+), {"a": 1, "b": 2}, {"b": 3}) == {"b": 5}`, `alt1` (`<!>`), `bind1` (`>>-`), `traverse1`, `intercalateMap1` |
| `prelude.Data.Key`, `prelude.Data.Pointed`, `.Copointed` | Any structure by its keys (the keys and pointed packages): `lookup((1, 0), tree)`, `adjust`, `zipWithKey`, `foldMapWithKey`, `traverseWithKey`; `point(frozenset, 1)` |
| `prelude.Data.Functor.Foldable` | Recursion schemes (the recursion-schemes package): `Fix`, `ListF`, `TreeF`, `project`/`embed`, `cata`, `para`, `histo` (with `Cofree`), `ana`, `apo`, `hylo`, `refix`, `hoist`, all in constant stack space |
| `prelude.Data.List.Split` | The split package: `splitOn`, `splitWhen`, `chunksOf`, `wordsBy`, `linesBy`, `splitPlaces`, `divvy`, and its `Splitter` combinators (`oneOf`, `dropDelims`, `keepDelimsL`, `condense`, `dropBlanks`, …) |
| `prelude.Data.Sequences`, `.Data.MonoTraversable`, `.Data.NonNull`, `.Data.Containers` | Data.List's functions for any kind of sequence, whose results are of the same kind: `takeWhile`, `splitElem`, `groupAllOn`, `stripSuffix`, … of a `bytes` are `bytes`. Folds and maps of whatever has elements, containers that aren't empty, whose `head` and `maximum` always have an answer, and functions that take any map, also a list of pairs (the mono-traversable package) |
| `prelude.Data.Algorithm.Diff` (`.DiffOutput`, `.DiffContext`) | The shortest list of changes between two sequences (the Diff package): `getDiff`, `getGroupedDiff`, and `ppDiff` and `prettyContextDiff`, in the formats of `diff` and `diff -u` |
| `prelude.Extra` (`Data.List.Extra`, `Control.Monad.Extra`, `Control.Concurrent.Extra`, `Control.Exception.Extra`, `System.Directory.Extra`, `System.IO.Extra`, `System.Time.Extra`, …) | The extra package: `breakOn`, `groupSort`, `nubOrdOn`, `replace`, `whenJustM`, `loopM`, `anyM`, `once`, `Lock`, `Barrier`, `retry`, `listFilesRecursive`, `withTempDir`, `captureOutput`, `showDuration`, … (each module includes the one it extends) |
| `prelude.Safe` (`.Exact`, `.Foldable`) | Partial functions made safe (the safe package): `headMay`, `headDef`, `headNote`, `tailSafe`, `atMay`, `lookupJustNote`, `minimumMay`, `succSafe`, `takeExactMay`, `zipExact`, … |
| `prelude.Data.Serialize` (`.Get`, `.Put`, `.IEEE754`) | The cereal package, which is like `Data.Binary` but for `decode` giving an `Either` and its format for floats, with combinators for containers: `putListOf(putWord16be)`, `getMapOf`, `getNested`, … |
| `prelude.Data.Csv` (`.Streaming`, `.Incremental`, `.Builder`) | CSV files (the cassava package), decoded by type: `decode(Row, NoHeader(), s)`, `decodeByName(Person, s)`, `encodeDefaultOrderedByName`, custom columns with `deriveCSV`, and errors that say which record and field they're about; from the lines of a file with `.Streaming`, or data that arrives in pieces with `.Incremental` |
| `prelude.Data.Heap`, `prelude.Data.OrdPSQ` (`.IntPSQ`, `.HashPSQ`) | Immutable priority queues (the heaps package), and ones that are also maps, so that priorities can change (psqueues) |
| `prelude.Data.FingerTree`, `.IntervalMap.FingerTree`, `.PriorityQueue.FingerTree` | Sequences that split and join in logarithmic time by any measure of their elements, and on top of those, maps from intervals and fair priority queues (the fingertree package) |
| `prelude.Control.Monad.Fix`, `.Fail`, `prelude.Control.Category` | `mfix` for Maybe, Either, lists, functions, IO (`fixIO`), State, Reader, and newtypes, passing a thunk that raises `NonTermination` if forced too early; `fail`; `andThen` (`>>>`) |
| `prelude.Control.Comonad` (`.Store`, `.Env`, `.Traced`) | Comonads (the comonad package): `extract`, `duplicate`, `extend` (`=>>`, `<<<=`), co-Kleisli composition (`=>=`, `=<=`), with instances for `NonEmpty`, `Tree`, `Identity`, and the store, environment, and traced comonads (`peeks`, `seek`, `experiment`, …); the transformers `EnvT`, `StoreT`, and `TracedT` (`.Trans`), whose functions find theirs in a stack of them; `.Cofree`, `CofreeT`, and `CoiterT` |
| `prelude.Control.Monad.Zip` | `mzip`, `mzipWith`, `munzip` |
| `prelude.Control.Monad` | `when`, `unless`, `forever`, `replicateM`, `filterM`, `foldM`, `zipWithM`, `mfilter`, `liftM3`, … |
| `prelude.Control.Monad.State`, `.Reader`, `.Writer`, `.RWS` | The standard effect monads (State, Reader, and RWS are stack-safe) |
| `prelude.Control.Monad.Trans.State`, `.Reader`, `.Writer`, `.RWS`, `.Maybe`, `.Except`, `.Cont`, `.Identity` | Stack-safe monad transformers (`StateT`, `ReaderT`, `WriterT`, `RWST`, `MaybeT`, `ExceptT`, `ContT`, `IdentityT`) with `lift` and `liftIO` (`Control.Monad.Trans`, `Control.Monad.IO.Class`) |
| `prelude.Control.Monad.Cont` | The continuation monad: `callCC` for early exits (in `ContT` or any transformer over it), `label` for loops, `reset`/`shift` for delimited continuations |
| `prelude.Control.Monad.State.Class`, `.Reader.Class`, `.Writer.Class` | mtl's `MonadState`, `MonadReader`, `MonadWriter`: `get`, `put`, `modify`, `ask`, `local`, `tell`, `listen`, `censor`, … that work in any monad stack with that effect (lifted through the other transformers automatically) |
| `prelude.Control.Monad.Free` | Free monads (the free package): `liftF`, `foldFree`, `iterM`, `iter`, `retract`, `hoistFree`, `resume` (stack-safe); free applicatives (`prelude.Control.Applicative.Free`), `FreeT` (`prelude.Control.Monad.Trans.Free`), and the partiality monad `IterT` (`prelude.Control.Monad.Trans.Iter`); `makeFree(Union)` (`.TH`) for the functions of its instructions; `.Ap`, for batching them, and `.Church`; `prelude.Control.Alternative.Free` |
| `prelude.Bound` (`.Name`) | Languages with variable binding (the bound package): `@makeBound` makes a type of terms a monad whose bind is substitution, and `abstract1`, `instantiate1`, and `Scope` keep a bound variable's name from ever being mixed up with another |
| `prelude.Control.Monad.Bayes` (`.Enumerator`, `.Sampler`, `.Population`, `.Traced`, `.Inference.MCMC`, `.Inference.SMC`, …) | Bayesian inference (the monad-bayes package): a model is a `do` block that draws (`await normal(0, 1)`) and weighs what happened (`await condition(wet)`), and `enumerator`, `mcmc`, `smc`, … find out what it means |
| `prelude.Control.Monad.Random` (`.Class`), `prelude.Control.Monad.Trans.Random` | Random numbers in any monad (the MonadRandom package): `getRandomR((1, 6))`, `uniform`, `weighted`, and `evalRand(m, mkStdGen(1))` without `IO` |
| `prelude.Control.Monad.Logic` | Fair backtracking search (the logict package): `Logic` with `interleave`, `>>-` (fair bind), `ifte`, `once`, `lnot`, `msplit`, `observe`/`observeMany`/`observeAll`, and `delay` for recursive searches (stack-safe); `LogicT` over another monad (`observeT`, `observeAllT`, …) |
| `prelude.Control.Unification` (`.IntVar`, `.STVar`) | Unification of terms of any structure (the unification-fd package), such as for inferring types: `unify`, `freshen`, `subsumes`, `applyBindings`, over a monad that knows what variables stand for |
| `prelude.Language.Copilot` (`prelude.Copilot.Language`, `.Library.*`, `.Compile.C99`, `.Theorem`, …) | Monitors for hardware and other programs, as streams of values (the copilot packages): `nats = [Word32(0)] ++ (() => nats + 1)`, `trigger("heaton", temperature < 18.0, [arg(temperature)])`. `interpret` tries one out, `\compile` writes it as C99 that needs no memory but what it starts with, and `prove` proves its properties with Ersatz's solvers, or finds a counterexample |
| `prelude.Ersatz` (`.Relation`, `.Counting`, `.BitChar`, …) | Puzzles and other problems, solved from a description of what's true of their solutions (the ersatz package): `exists(Bit8)`, `assert_(x * y === 143)`, `solveWith(cdcl, …)`, with a SAT solver of its own, or programs such as `minisat` and `depqbf` |
| `prelude.Data.SBV` (`.Control`, `.Char`, `.List`, `.Set`, `.RegExp`, `.Core.Floating`, `.Tools.*`) | Proving and solving with an SMT solver (the sbv package): `prove(def (x: SWord8) => x * 2 == x << 1)`, `sat`, `allSat`, `optimize`, and `query` for a conversation with the solver; words, whole and real numbers, data types, arrays, unknown functions, and quantifiers, with a solver that's part of the prelude, or any other program for SMT-LIB's language; with Z3, also strings, lists, sets, regular expressions, and floating point numbers; bounded model checking, induction, overflow checks, and polynomials |
| `prelude.Control.Monad.Accum`, `prelude.Control.Monad.Trans.Accum`, `.Select` | `AccumT`, a writer that can `look` at what's been written so far (with mtl's `MonadAccum`), and `SelectT`, the selection monad: `select` picks each value by how the rest of the block will score it |
| `prelude.Data.Machine` (`.Mealy`, `.Moore`, `.Tee`, `.Wye`, …) | Networks of stream processors (the machines package): `run(source(xs) ~> filtered(even) ~> taking(3))`, plans to write your own with in a `do` block (`await_`, `yield_`, `stop`), machines with two inputs, and `auto` for state machines |
| `prelude.Pipes`, `.Prelude`, `.Lift`, `.Core` | Composable effectful streams (the pipes package): `Producer`/`Pipe`/`Consumer`, `yield_`/`await_`, `each`, `>->`, `for_`/`~>`, `>~`, bidirectional `request`/`respond`, `ListT`, and `Pipes.Prelude`'s ready-made stages and folds, all in constant memory, stages with their own state, environment, or errors (`Pipes.Lift`'s `evalStateP`, `runReaderP`, `runExceptP`, …), and the five categories of `Pipes.Core` |
| `prelude.Pipes.Parse`, `.Group` | Parsers that read a part of a producer and can put back what they don't need, and groups of its values that never have to be in memory as a whole (the pipes-parse and pipes-group packages): `zoom(splitAt(3), foldAll(…))`, `over(groups, takes_$(3), p)`, `folds((+), 0, ident, view(chunksOf(2), p))` |
| `prelude.Pipes.Safe` (`.Prelude`), `.Concurrent` | Pipelines with files and other resources, which are let go of however it all ends (the pipes-safe package), and pipelines in several threads, joined by mailboxes that are `unbounded`, `bounded(n)`, or hold only the `latest` value (the pipes-concurrency package) |
| `prelude.Pipes.Text` (`.IO`, `.Encoding`), `.ByteString`, `.Attoparsec`, `.Extras` | Text and bytes that come in pieces, where it doesn't matter where the pieces end: `over(Text.lines, takes_$(2), Text.stdin)` (the pipes-text, pipes-bytestring, pipes-attoparsec, and pipes-extras packages) |
| `prelude.Streaming`, `.Prelude` | Streams that are functors and monads (the streaming package): `S.each([1, 2, 3]) \|> S.map$(f) \|> S.toList_`, folds that keep a stream's result, and streams of streams, so that `chunksOf$(100) ..> mapped$(S.sum)` adds up each hundred in constant memory |
| `prelude.System.IO.Streams` (`.Concurrent`, `.Attoparsec`, `.Debug`, …) | Input and output as streams that are read and written in `IO` (the io-streams package): files, sockets, processes, `gzip`/`gunzip`, `lines`, `map`, `connect`, and `fromGenerator` for making one from a `do` block |
| `prelude.Conduit`, `prelude.Data.Conduit` (`.Combinators`, `.List`, `.Lift`) | Streams that can put input back and that return results (the conduit package): `runConduitRes(sourceFile(path) .\| decodeUtf8C .\| linesUnboundedC .\| lengthC)`, with files and other resources freed when a stream stops early (`bracketP`), sources that can be run in part and resumed (`$$+`), and `ZipSink` to run several sinks on one stream |
| `prelude.Data.Conduit.Attoparsec`, `.Binary`, `.Text`, `.Zlib`, `.Process`, `.Foldl` | The conduit-extra package: parsing a stream (`sinkParser`, and `conduitParser` with positions), encodings, `gzip`/`ungzip`, the output of other programs, and `Control.Foldl`'s folds as sinks |
| `prelude.Control.Monad.Trans.Resource`, `prelude.Data.Acquire` | Resources that are freed at the end of a block, or earlier with `release` (the resourcet package): `runResourceT`, `allocate`, `register`, and `Acquire`, which packs a resource together with how to free it |
| `prelude.Control.Monad.Morph` | Changing the monad inside a transformer (the mmorph package): `hoist`, `generalize`, `embed`, `squash` |
| `prelude.Control.Monad.Loops` | Loops as functions (the monad-loops package): `whileM`, `untilM`, `iterateUntilM`, `unfoldM`, `whileJust`, … |
| `prelude.Control.Monad.Par` | Parallel computations that always give the same result (the monad-par package): `spawn`, `get`, `parMap`, `runPar` |
| `prelude.Control.Monad.Except` | mtl's `MonadError`: `throwError`, `catchError`, `tryError`, `liftEither`, … for `Either`, `Maybe`, `IO`, `Expected`, `ExceptT`, and the transformers over them |
| `prelude.Control.Exception.Safe` | `catchAny`, `tryAny`, `bracket`, … that never swallow a `killThread` or a `timeout`, and whose cleanup can't be interrupted (the safe-exceptions package) |
| `prelude.Effectful` (`.Dispatch.Dynamic`, `.Dispatch.Static`, `.State.Static.Local`, `.Reader.Static`, `.Writer.Static.Local`, `.Error.Static`, `.Fail`, `.NonDet`, `.Labeled`, `.Provider`) | Extensible effects (the effectful-core package): `Eff`, operations that are data (`contents = await ReadFile(path)`), handlers that can be swapped (`interpret_`, `reinterpret_`, `interpose_`), and effects that keep their state when there's an exception; `runEff` and `runPureEff` |
| `prelude.Polysemy` (`.State`, `.Reader`, `.Writer`, `.Error`, `.Input`, `.Output`, `.Trace`, `.Resource`, `.Async`, `.NonDet`, `.Fail`, `.AtomicState`, `.Fixpoint`, `.Final`, `.Embed`, `.IO`, `.Scoped`, `.Tagged`, `.Bundle`, `.Opaque`) | Effects whose interpreters decide what they mean (the polysemy package): `Sem`, operations that are data, `interpret`/`reinterpret`/`intercept` and, for operations with actions inside them, `interpretH` with `runT`/`bindT`/`pureT`; the order of the interpreters says whether an error undoes a change of state |
| `prelude.Barbies` (`.Bare`, `.Bi`, `.Constraints`), `prelude.Data.Functor.Barbie`, `prelude.Data.Functor.Transformer` | Records whose fields all wear the same functor (the **barbies** package): `Person[Maybe]` is a form that's being filled in, `Person[Either[str, T.Any]]` what's wrong with it, and `Person[list]` a table; `bmap`, `btraverse`, `bzipWith`, and `bpure` go between them |
| `prelude.Data.Generic.HKD` | Any record with its fields in a functor, without declaring it that way (the **higgledy** package): `HKD(User)` is a type of partial users, or of users' validations |
| `prelude.Data.Pool` (`.Introspection`) | Sharing connections between threads (the resource-pool package): `newPool(defaultPoolConfig(create, free, 60, 10))`, `withResource(pool, action)`, `tryWithResource`, `destroyAllResources` |
| `prelude.Data.Cache` (`.LRU`, `.LRU.IO`) | A map in STM whose entries expire (the cache package): `fetchWithCache(cache, url, download)`; and ones that keep only what was used last (lrucache) |
| `prelude.Validation` | An `Either` that collects every error (the validation-selective package): `validateAll([p => failureIf(len(p) < 8, "too short"), ...], password)` |
| `prelude.Refined` | Values that satisfy a predicate (the refined package): `refine(FromTo(1, 65535), port)`, `And(Even(), GreaterThan(3))`, `strengthen`, `weaken` |
| `prelude.System.Envy` | A data type from environment variables (the envy package): `decodeEnv(PGConfig)`, `decodeWithDefaults(PGConfig("localhost", 5432))` |
| `prelude.Configuration.Dotenv` | Environment variables from `.env` files (the dotenv package): `loadFile(defaultConfig)`, with variables and commands in values, and a file that says which ones there have to be |
| `prelude.Env` (`.Generic`) | Environment variables as a parser that says everything that's wrong at once, and prints help (the envparse package): `parse(header("example"), var(str_ <=< nonempty, "NAME", help("Who to greet")))` |
| `prelude.RIO` (`.Prelude`, `.Process`, `.File`, `.Time`, `.Deque`) | One way to put a program together (the rio package): `RIO[App, A]` is `IO` that can use your program's `App`, whose fields decide what it can do: `logInfo` finds the `LogFunc` in it, and `proc("ls", ["-l"], runProcess_)` the environment and directory. `runSimpleApp` needs no `App` |
| `prelude.System.Cron` (`.Parser`, `.Schedule`, `.Describe`) | Cron's schedules (the cron package): `parseCronSchedule("0 12 * * mon-fri")`, `nextMatch`, `describe` ("At 12:00 PM, Monday through Friday"), and `execSchedule`, which runs jobs on them |
| `prelude.System.FSNotify` | Being told when files change (the fsnotify package): `watchTree(manager, "src", pred, action)`, with inotify on Linux, and by looking twice a second elsewhere |
| `prelude.System.FileLock` | Files that only one program can lock at a time (the filelock package): `withFileLock("app.lock", Exclusive(), _ => action)` |
| `prelude.Control.Retry` | Trying again (the retry package): `recovering` from exceptions or `retrying` until a result is good, with policies that add up: `exponentialBackoff(50_000) <> limitRetries(5)`, `capDelay`, `fullJitterBackoff`, `simulatePolicy` |
| `prelude.Control.Monad.Logger` | Logging as an effect (the monad-logger package): `logInfo`, `logWarnS`, … say where they were called from, and `runStderrLoggingT`, `runFileLoggingT`, `runWriterLoggingT`, `filterLogger`, or `withChannelLogger` (which only logs what led up to an exception) say where the messages go |
| `prelude.Katip` (`.Monadic`, `.Scribes.Handle`, `.Format.Time`) | Structured logging (the katip package): messages with severities, namespaces, and data, written as text or JSON by scribes that each have a thread and a queue of their own: `katipAddContext(sl("user", 3), logFM(InfoS(), "Signed in"))` |
| `prelude.Haxl.Core`, `prelude.Haxl.Prelude` (`prelude.Haxl.DataSource.ConcurrentIO`) | Fetching data from databases and services (the haxl package): requests that don't depend on each other are put together in batches, made at the same time, and only made once, without the program having to say so |
| `prelude.Control.Monad.Newtype` | Monads of your own from other ones, in one line (Haskell's `newtype App a = … deriving (Monad, MonadIO, …)`): `data App[A](unApp: ReaderT[Env, IO, A]) from MonadNewtype[A]` |
| `prelude.System.Log.FastLogger` | Log files (the fast-logger package): messages wait in a buffer and are written together, and a file is replaced by a new one once it's large enough, or each day |
| `prelude.System.Log.Logger` (`prelude.System.Log.Handler`, `.Handler.Simple`, `.Handler.Syslog`, `.Handler.Log4jXML`, `.Formatter`) | Logging from anywhere in a program (the hslogger package): `warningM("MyApp.Database", "slow")`, with levels and handlers for a whole hierarchy of names |
| `prelude.Control.AutoUpdate`, `.Debounce`, `.Reaper` | Doing something at most once in a while: a value that's computed again when it's old, an action that's asked for often, and a workload that a thread goes through (the auto-update package) |
| `prelude.Control.Monad.Catch` (`.Pure`) | Exceptions in any monad (the exceptions package): `throwM`, `catch`, `try_`, `mask`, `bracket`, `finally_`, `generalBracket`, … for `IO`, `STM`, `Either`, and the transformers over them, where a `bracket` also releases its resource after a `Left` or a `Nothing`; and `CatchT` |
| `prelude.Control.Monad.Trans.Control` | Functions that take `IO` actions, used in a stack of transformers (as in monad-control): `control`, `liftBaseWith`, `liftBaseOp`, … |
| `prelude.Control.Monad.ST`, `prelude.Data.STRef` (`.Strict`, `.Lazy`) | `runST` and local mutable references |
| `prelude.Control.Concurrent` (`.MVar`, `.Chan`, `.QSem`, `.QSemN`, `.Async`) | `forkIO`, `forkFinally`, `killThread`, `threadDelay`, `MVar`s, `Chan`s, and semaphores on Python threads, and the async package's `async_`/`wait`/`cancel`/`withAsync`/`race`/`concurrently` (the losers and siblings are cancelled) |
| `prelude.Control.Concurrent.Lock`, `.RLock`, `.ReadWriteLock`, `.ReadWriteVar`, `.Broadcast`, `.Event`, `.STM.Lock` | Locks, ones that a thread can take again, ones for many readers or one writer, and ways to wake up everyone who's waiting (the concurrent-extra package). Import them qualified: `Lock.with_(lock, action)` |
| `prelude.Control.Immortal`, `prelude.Control.Concurrent.STM.Delay` | Threads that start again whenever they end, until they're told to stop (the immortal package), and timers that a transaction can wait for and that can be put off (stm-delay) |
| `prelude.Control.Concurrent.STM` (`.TVar`, `.TMVar`, `.TChan`, `.TQueue`, `.TBQueue`, `.TSem`, `.TArray`), `prelude.Control.Monad.STM` | Software transactional memory (the stm package): `TVar`, `atomically`, `retry`, `orElse`, `check`, `registerDelay`, `TMVar`, `TChan` (with `dupTChan` and broadcast channels), `TQueue`, bounded `TBQueue`, `TSem`, and `TArray` (stack-safe, with `empty`/`<\|>` as `retry`/`orElse`) |
| `prelude.Control.Concurrent.STM.TBMQueue` (`.TMQueue`, `.TMChan`, `.TBMChan`, `.TBChan`) | Queues and channels that can be closed, so that readers know when to stop, or bounded, or both (the stm-chans package) |
| `prelude.StmContainers.Map` (`.Set`, `.Multimap`, `.Bimap`), `prelude.Focus`, `prelude.ListT`, `prelude.DeferredFolds.UnfoldlM` | Hash tables for STM whose transactions only wait for the part that they use (the stm-containers package), with composable updates of one element (focus), and lists that take an action for each element (list-t) |
| `prelude.Control.Concurrent.Async` | `async_`, `withAsync`, `wait`, `cancel`, `mapConcurrently`, `concurrently`, `race`, the `Concurrently` applicative |
| `prelude.Control.Concurrent.Async.Pool` | Tasks of which only so many run at a time, and which can wait for each other (async-pool): `withTaskGroup(4, group => mapTasks(group, actions))`, `asyncAfter`, `mapReduce`, and a `Task` applicative |
| `prelude.UnliftIO`, `prelude.Control.Monad.IO.Unlift` | The functions above, and those for `MVar`s, `STM`, files, processes, temporary files, …, for actions that aren't plain `IO`, such as a `ReaderT` with your program's configuration (the unliftio package); also thread pools (`pooledMapConcurrently`), `Conc`, and `memoizeMVar`. Their results have no type of their own, so annotate them: `r: Maybe[int] = await timeout(…)` |
| `prelude.UnliftIO.IO.File` | Writing files all at once: `writeBinaryFileAtomic` leaves either the old file or the new one, and `writeBinaryFileDurable` returns when it's on the disk |
| `prelude.Control.Parallel.Strategies` | `parMap`, `parFmap` (over any Traversable), `parBuffer` (lazily), `using`, `rpar`/`rseq`/`rparProcesses` (on Coconut's `thread_map` and `process_map`) |
| `prelude.Control.DeepSeq` | `force`, `deepseq`, `rnf`, `$!!`: evaluate the lazy iterators anywhere inside a value |
| `prelude.Control.Lens` | The lens package: lenses, traversals, folds, isos, prisms, and their indexed versions, all plain functions that compose with Coconut's `..`. `view`/`^.`, `over`/`%~`, `set`/`.~`, `^..`, `^?`, `_1`…`_19`, `ix`, `at`, `traversed`, `itraversed`, `partsOf`, `holesOf`, `_Just`/`_Left`/`_Right`, `non`, `from_`, `review`, `field`, `makeLenses`, `makePrisms`, `zoom`, … |
| `prelude.Control.Foldl` | Folds as values that can be combined and run in one pass (the foldl package): `fold(liftA2((/), sum, genericLength), xs)`, `premap`, `prefilter`, `handles` (with a traversal), `foldM`; with `.NonEmpty` (`Fold1`), `.Text`, and `.ByteString` |
| `prelude.Control.Scanl` | Scans as values (the foldl package): `scan(postscan(L.sum / L.length), xs)` is a running average; they compose as arrows, and `ScanM`s have effects |
| `prelude.Control.Selective` (`.Free`) | Selective functors (the selective package), between Applicative and Monad: `ifS`, `whenS`, `branch`, `<*?`, `<\|\|>`, and `Over`/`Under`, which find a computation's possible and certain effects without running it |
| `prelude.Data.Either.Validation` | `Validation`, an `Either` that collects every error: `traverse(validate(...), fields)` |
| `prelude.Witherable` | `mapMaybe`, `catMaybes`, `filter`, `wither` (filtering with an effect), and `ordNub`, for any container |
| `prelude.Control.Lens.Reified`, `.Unsound` | Optics as values with instances (`Fold(both) <> Fold(_3)`), and the combinators that can break the lens laws (`lensProduct`, `prismSum`, `adjoin`) |
| `prelude.Control.Lens.Plated` | Rewriting recursive types (uniplate): `transform`, `rewrite`, `universe`, `children`, `cosmos`, `para`, for any `union` without writing an instance |
| `prelude.Data.Aeson.Lens` | Reading and editing JSON (the lens-aeson package): `key`, `nth`, `values`, `members`, `_String`, `_Number`, …, on a `Value` or directly on JSON text |
| `prelude.Control.Exception.Lens`, `prelude.System.IO.Error.Lens`, `.Exit.Lens`, `.FilePath.Lens` | `catching(_DivideByZero, …)`, `trying`, `throwing`; `errorType`, `location`; `_ExitFailure`; `basename`, `extension`, `directory` |
| `prelude.Numeric.Lens`, and `prelude.Data.*.Lens` for `Bits`, `Text`, `ByteString`, `List`, `Map`, `Set`, `HashSet`, `Sequence`, `Tree`, `Array`, `Vector`, `Complex`, `Dynamic`, `Typeable`, `Data` | `hex_`, `adding`; `bitAt`, `bits`; `unpacked`; `sliced`; `_polar`; `template` (everything of a type inside any value); … |
| `prelude.Data.Functor.WithIndex`, `.Foldable.WithIndex`, `.Traversable.WithIndex` | The indexed-traversable package: `imap`, `ifoldMap`, `ifoldr`, `itoList`, `itraverse`, `ifor` |
| `prelude.Data.Tagged` | `Tagged`, `retag`, `untag` |
| `prelude.Test.QuickCheck` | Property-based testing: `quickCheck` on functions whose parameter annotations choose the generators, the `Gen` monad (`choose`, `elements`, `frequency`, `listOf`, `sized`, …), `forAll`, `==>`, `===`, `label`/`classify`, modifiers like `Positive`, shrinking to minimal counterexamples, and `assertProperty` for pytest; random functions (`Fun`, or any `A -> B` annotation), coverage (`cover`, `tabulate`, `checkCoverage`), `within`, `expectFailure`, `quickCheckAll`, and monadic properties (`.Monadic`) |
| `prelude.Data.Validity`, `prelude.Data.GenValidity` | Values that have to fit together (the validity packages): a type's `__validity__` says what's wrong with a value and where, `prettyValidate` tells it, and `genValid`, `genInvalid`, and `producesValid` test with it |
| `prelude.Test.QuickCheck.Classes` (`.Base`) | Checks that a type's instances obey their classes' laws (the quickcheck-classes package): `assertLaws(monadLaws(Maybe), traversableLaws(Tree))` in a test, or `lawsCheck` to print each; monads that have to be run take a function that does, `monadLaws(gen, runIt)` |
| `prelude.Test.SmallCheck` (`.Series`, `.Drivers`), `prelude.Test.Tasty.SmallCheck` | Properties checked for every small value, rather than random ones (the smallcheck and tasty-smallcheck packages): `smallCheck(4, reversing)` finds one of the simplest counterexamples, and `exists` and `existsUnique` say what there should be. `listSeries(3, Shape)` has every value of a type up to a depth, functions included |
| `prelude.Test.LeanCheck` (`.Error`, `.Function`, `.Stats`, `.Tiers`, `.Utils`), `prelude.Test.Tasty.LeanCheck`, `prelude.Test.Hspec.LeanCheck` | Properties checked for values in order of their size (the leancheck, tasty-leancheck, and hspec-leancheck packages): `check(prop)`, or `assertHolds(1000, prop)` in a test, and the first counterexample is one of the smallest. `list_(Shape)` has every value of a type, and functions are listed and shown too |
| `prelude.Test.Extrapolate` | LeanCheck, with counterexamples generalized (the extrapolate package): besides that `sort(xs) == nub(sort(xs))` fails for `[0,0]`, `check` says that it fails for any `x:x:_` |
| `prelude.Test.Speculate` | Finds laws (the speculate package): `speculate` takes a few functions and constants and prints the equations, inequalities, and conditional equations that hold for them, such as `x + y == y + x` |
| `prelude.Test.FitSpec` | Says whether a function's properties are enough (the fitspec package): `report(sorted, properties, tp)` tries them on thousands of mutants of it, and shows the smallest that none of them notices, and which properties could be left out |
| `prelude.Data.Express` (`.Triexpr`, `.Utils`) | Haskell expressions that are values (the express package): built from constants, variables, and applications, whose types are checked, then shown, evaluated, matched, and rewritten; `expr(x)` is the one for a value |
| `prelude.Test.StateMachine` (`.Logic`, `.Types`, `.Sequential`, `.Parallel`, `.Labelling`, `.BoxDrawer`) | Tests of things that have a state, compared with a model (the **quickcheck-state-machine** package): a `StateMachine` says what commands there are, how each changes the model, and what has to be true of what it gives; `forAllCommands` tries sequences of them, and `forAllParallelCommands` does them in several threads and checks that the results are linearisable |
| `prelude.Test.DejaFu` (`.Settings`, `.SCT`, `.Conc`, `.Refinement`), `prelude.Test.HUnit.DejaFu`, `prelude.Test.Tasty.DejaFu` | Tests of concurrent programs that try every way their threads could be interleaved that matters (the **dejafu**, hunit-dejafu, and tasty-dejafu packages): `autocheck(program)` finds deadlocks, exceptions, and results that depend on who comes first, and prints a schedule that leads to each. The program is any `IO` action that uses the prelude's `MVar`s, `IORef`s, `STM`, exceptions, `Async`, `timeout`, … |
| `prelude.Hedgehog` (`.Gen`, `.Range`, `.Main`) | Property-based testing where shrinking comes for free (the hedgehog package), since a generator makes each value along with what it shrinks to. A property is a `do` block: `xs = await forAll(Gen.list(Range.linear(0, 100), Gen.alpha))`, then checks such as `===`, `diff`, `tripping`, and `evalIO`. A failure is shown in the source of the test, with the smallest inputs that cause it, and the call that goes straight back to it. Also state machines (`Command`, `executeSequential`, and `executeParallel`, which looks for races), and coverage (`cover`, `withConfidence`) |
| `prelude.Test.Falsify` (`.Generator`, `.Predicate`, `.Range`, `.Interactive`, `.GenDefault`), `prelude.Test.Tasty.Falsify` | Property-based testing where shrinking keeps working across every `await` (the falsify package), since the random samples are shrunk and the generator runs on them again: `n = await gen(Gen.int(...))` and then a list whose length depends on `n` both get as small as they can. Predicates say why they don't hold (`assert_(P.pairwise(P.le)(xs=xs))`), functions can be generated (`Gen.fun`), and `testShrinking` and `testMinimum` test shrinking itself |
| `prelude.Test.HUnit` | Unit tests as values (the HUnit package): `TestList`, `label`, `@?=`, `~?=`, `assertBool`, `runTestTT` |
| `prelude.Test.DocTest` | Checks the examples in docstrings (the doctest package), which are Coconut and can use their module's operators: `>>> fib(10)`, with `...` for anything, `$setup`, and `prop>` for QuickCheck properties. Run it with `python -m prelude.Test.DocTest src` |
| `prelude.Test.Hspec` (`.QuickCheck`, `.Runner`, `.Formatters`, `.Megaparsec`) | Tests that read as a description (the hspec package): `describe`, `it`, `prop`, expectations (`shouldBe`, `shouldSatisfy`, `shouldThrow`, …) that say what went wrong with a colored diff, hooks (`before`, `around`, `beforeAll`, …) that can give examples an argument, `focus`, `pending`, `parallel`, and hspec's command line (`--match`, `--fail-fast`, `--rerun`, …) |
| `prelude.Test.Tasty.Bench` | Benchmarks (the tasty-bench package): `bench("tenth", nf(fibo, 10))`, `bgroup`, `bcompare`, `env`, and `--csv`, `--svg`, and `--baseline` |
| `prelude.Test.Tasty.Golden` | Tests that compare output with files of the right output (the tasty-golden package): `goldenVsString("page", "tests/page.html", fmap(render, readFile("page.md")))`, `--accept` to update them, and any diff command to show what changed |
| `prelude.Criterion` (`.Main`, `.Report`, …) | Benchmarks with statistics (the criterion package): `defaultMain([bench("sort", nf(sorted, xs)), ...])` fits a line to how long more and more iterations take, says how sure it is, and with `--output report.html` draws it all on a page |
| `prelude.Weigh` | How much memory functions and actions take (the weigh package), as a table, with checks: `validateFunc("a sum", sum, xs, maxAllocs(10_000))` |
| `prelude.Development.Shake` (`.FilePath`, `.Command`, `.Config`, `.Database`, `.Rule`, `.Util`) | A build system (the shake package): `"*.o" %> compile` says how to make a file, and `need(["main.c"])` in the middle of a rule what it depends on, which is rebuilt only if that changed. Rules for several files (`&%>`), phony targets (`~>`), oracles, commands (`cmd(Stdout, "gcc -c", [src])`), directory listings, resources, `--lint`, a cache to share between machines (`--share`), progress, profiles, and your own kinds of rules |
| `prelude.Test.Tasty` (`.HUnit`, `.QuickCheck`, `.Hedgehog`, `.Options`, `.Patterns`, `.Providers`, `.Ingredients`, `.Runners`) | Test suites made of a tree of tests of any kind (the tasty, tasty-hunit, tasty-quickcheck, and tasty-hedgehog packages): `testGroup`, `testCase`, `testProperty`, resources that tests share (`withResource`), tests that depend on others (`sequentialTestGroup`, `after`), timeouts, options for part of a tree (`localOption`), awk patterns to choose tests (`-p '$2 == "Unit"'`), and tasty's command line and output. New kinds of tests, options, and reporters can be added |
| `prelude.Control.Applicative` | `ZipList`, `liftA3`, `optional`, Alternative |
| `prelude.Control.Applicative.Backwards`, `.Lift`, `prelude.Data.Functor.Reverse`, `.Constant` | The transformers package's Applicative wrappers: `Backwards` (effects in reverse order), `Lift` and `Errors` (`failure`/`runErrors`: validation that collects every error), and `Reverse` (fold and traverse from the right) |
| `prelude.Control.Exception` | `catch`, `handle`, `catches`, `try_`, `bracket`, `finally_`, `throwIO`, `evaluate`, `mapException`, … and asynchronous exceptions as in GHC: `throwTo`, `mask`/`uninterruptibleMask`, `allowInterrupt`, interruptible blocking operations, and deadlock detection (`BlockedIndefinitelyOnMVar`, `BlockedIndefinitelyOnSTM`) |
| `prelude.Control.Arrow`, `.Category` | `first`, `second`, `***`, `&&&`, `+++`, `\|\|\|`, `loop`, … on functions and `Kleisli` arrows (and any type that defines the class); `WrapArrow` and `WrapMonad` are in `Control.Applicative` |
| `prelude.Text.Read` (+ `.Lex`), `.Show`, `.Printf` | `readMaybe`, `readEither`, the `ReadPrec` interface for writing readers (`readPrec`, `lexP`, `parens`, `prec`, `step`) and the `Lexeme` lexer, Haskell-compatible `printf` |
| `prelude.Text.ParserCombinators.ReadP` | Parallel parser combinators: `munch`, `sepBy`, `chainl1`, `between`, `+++`, `<++`, `manyTill`, … |
| `prelude.Text.ParserCombinators.ReadPrec` | `ReadP` parsers that know their context's precedence: `prec`, `step`, `reset`, `lift`, `readPrec_to_S` |
| `prelude.Text.Parsec` (`.Char`, `.Combinator`, `.Expr`, `.Token`, `.Language`, `.Perm`, …) | Parsec's committed-choice parser combinators with its error messages (`"name" (line 1, column 3):` / `unexpected "x"` / `expecting digit or ","`): `try_`, `<?>`, `many1`, `sepBy`, `between`, `chainl1`, `manyTill`, `notFollowedBy`, user state, `getPosition`, `buildExpressionParser` for operator tables, and `makeTokenParser` lexers from language definitions (`haskellDef`, `javaStyle`, …); parsers of lists of tokens (`token`, `tokenPrim`), `setInput`, and `permute` for things in any order; `Text.ParserCombinators.Parsec` has Parsec 2's names; stack-safe, with `lazy` for recursive grammars |
| `prelude.Network.URI` (`.Lens`) | The network-uri package: `parseURI`, `parseURIReference`, `relativeTo`, `relativeFrom`, `escapeURIString`, `unEscapeString`, `normalizePathSegments`, … |
| `prelude.Text.URI` (`.QQ`, `.Lens`) | URIs whose parts have types, and can't be wrong (the modern-uri package): `mkURI`, `render`, `relativeTo`, `appendPath`, and `mkPathPiece("a/b")`, which `render` encodes. `QQ.uri("https://example.com/")` makes one that's known when a program is written. What a parser expected is in its error messages, and what was read is written again as it was. |
| `prelude.URI.ByteString` | URIs as bytes (the uri-bytestring package): `parseURI(strictURIParserOptions, …)`, whose queries are pairs and whose parts are decoded, `normalizeURIRef_(httpNormalization, uri)`, and lenses |
| `prelude.Lucid` (`.Base`, `.Html5`, `.Bootstrap`) | The lucid package: HTML written as functions, `ul_([class_("menu")], li_("a"), li_("b"))`, joined with `<>` or in a `do` block, and escaped; `renderText`, `renderBS`, `renderToFile`, and `HtmlT`, to do a monad's effects while making it |
| `prelude.Text.Blaze` (`.Html`, `.Html5`, `.XHtml5`, `.Html4`, `.XHtml1`, `.Renderer`, …) | The blaze-html package: `p("Hi, ", em(name)) ! class_("greeting")`, written quickly as one str, with indentation, or piece by piece |
| `prelude.Text.Hamlet` (`.Runtime`, `.RT`) | HTML templates (the shakespeare package): indentation in place of closing tags, `#{name person}`, URLs by what they are rather than as text, `@{PersonR 3}`, and `$forall`, `$if`, `$case`, and others |
| `prelude.Text.Lucius`, `prelude.Text.Cassius` (`.Ordered`) | CSS templates, with nested blocks, variables, and mixins; Cassius has indentation in place of braces |
| `prelude.Text.Julius`, `prelude.Text.Shakespeare` (`.Text`, `.I18N`), `prelude.Text.Coffee`, `prelude.Text.TypeScript` | Templates of JavaScript, where values are safe literals, and of any other text; and messages in many languages |
| `prelude.Text.Digestive` (`.Form`, `.View`, `.Lucid.Html5`, `.Scotty`) | Forms in web pages (the digestive-functors packages): `record(User, name=text() \|> check$("Can't be empty", bool))`, `runForm("user", userForm)` |
| `prelude.Clay` (`.Media`, `.Render`, `.Property`, …) | CSS as code (the clay package): `nav(display(flex), a(color(red), hover(color(blue))))`, with selectors such as `(ul & ".menu") >> li` and typed values such as `pct(100) - px(20)`; styles are values, and a monad |
| `prelude.Text.XML` (`.Cursor`, `.Stream.Parse`, `.Stream.Render`, `.Unresolved`), `prelude.Data.XML.Types` | The xml-conduit and xml-types packages: documents, with namespaces, entities, and doctypes, `parseText`, `readFile`, `renderText`, parsers and renderers of events for documents of any size, and cursors, whose axes find things as XPath does: `page \|> descendant >=> element("a") >=> attribute("href")` |
| `prelude.Text.Feed` (`.Import`, `.Query`, `.Constructor`, `.Export`, `.Translate`), `prelude.Text.Atom.Feed`, `prelude.Text.RSS.Syntax`, `prelude.Text.RSS1.Syntax` | Feeds of news in Atom, RSS 2.0, and RSS 1.0 (the feed package): `parseFeedFromFile(path)` reads any of them, `feedItems`, `getItemTitle`, `getItemPublishDate`, … ask without knowing which it is, `newFeed(AtomKind())` and `withFeedTitle`, `addItem`, … make one, and `translateFeedTo` turns one kind into another |
| `prelude.Text.HTML.DOM`, `.TagStream` | HTML as it's found on the web, valid or not, as `Text.XML`'s documents (the html-conduit package) |
| `prelude.Text.HTML.TagSoup` (`.Tree`, `.Match`, `.Entity`) | Pages as a list of tags, however broken they are (the tagsoup package): `[tag for tag in parseTags(page) if tag ~== "<a href>"]`, `sections`, `partitions`, `innerText`, `renderTags`, and trees of them |
| `prelude.Text.HTML.Scalpel` | Getting values out of web pages (the scalpel package): `scrapeURL(url, chroots("div" @ hasClass("comment"), text("span" @ hasClass("author"))))`. Scrapers are monads with `<\|>`, so they go together as parsers do, and `inSerial` is for siblings that belong together |
| `prelude.Text.HTML.SanitizeXSS` | HTML from people who aren't to be trusted, without what could run scripts (the xss-sanitize package): `sanitize(comment)` |
| `prelude.Text.CSS.Parse`, `.Render` | CSS, taken apart into selectors and properties (the css-text package) |
| `prelude.Text.Email.Validate`, `.Parser` | Whether something is an email address (the email-validate package): `isValid("simon@example.com")` |
| `prelude.Commonmark` (`.Extensions`) | Markdown (the commonmark and commonmark-extensions packages): `commonmark(Html, "input", "*Hello*")`, which passes all of CommonMark's tests, with `gfmExtensions` for GitHub's tables, task lists, footnotes, and alerts, and other extensions for math, smart quotes, attributes, definition lists, …. A document can be made into any type with the right class methods |
| `prelude.Commonmark.Pandoc`, `prelude.Text.Pandoc` (`.Definition`, `.Builder`, `.Walk`, `.Generic`, `.JSON`, `.MetaFields`, `.Arbitrary`) | Pandoc's documents (the pandoc-types and commonmark-pandoc packages): `doc(header(1, "Hello") + para("This is " + emph("quite") + " easy"))`, in the JSON that `pandoc -f json` reads; changing and collecting things anywhere in one (`walk(Inline, shout, page)`, `query(Inline, urls, page)`); filters for `pandoc --filter` (`toJSONFilter(Block, behead)`); and `commonmark(Cm, "a.md", text)` to make one from Markdown |
| `prelude.Text.DocTemplates` | Pandoc's templates (the doctemplates package): `$for(author)$$author.name$$sep$, $endfor$`, with partials and pipes, filled in from anything that can be JSON |
| `prelude.Text.DocLayout` | Laying out text in lines (the doclayout package): `render(Just(40), hang(2, "- ", hsep(words)))`, with blocks beside each other (`lblock(10, a) + rblock(8, b)`), prefixes, and `realLength`, which knows how wide characters and emojis are |
| `prelude.Text.Emoji` | Emojis by name (the emojis package): `emojiFromAlias("smile")`, `aliasesFromEmoji` |
| `prelude.Text.Mustache` (`.Types`, `.Compile`, `.Render`, `.Parser`) | Templates in the mustache language (the mustache package): `substitute(mustache("Hello {{name}}!"), user)`, sections, partials, and functions in the data |
| `prelude.Text.Ginger` (`.GVal`, `.Run`, `.Parse`, …) | Templates in the language of Jinja2 (the ginger package), for HTML, text, or any output, in any monad: `easyRender(Html, {"names": names}, template)`, with includes, inheritance, macros, and about 70 filters |
| `prelude.Web.Scotty` (`.Cookie`, `.Session`) | Web applications (the scotty package): `get("/hello/:name", ...)`, parameters parsed as the type they're given (`pathParam("id", int)`, `jsonData(User)`), forms, uploads, cookies, sessions, `middleware`, and `scotty(3000, routes)` to serve them |
| `prelude.Yesod` (`.Core`, `.Form`, `.Persist`, `.Auth`, `.Static`, `.EmbeddedStatic`, `.Default`) | Web sites whose routes are a union (the yesod packages): `@mkYesodData("/hello/#name HelloR GET")`, so that links can't be broken, with pages from templates, widgets, sessions, forms that check what's sent, a database, accounts, and messages in many languages |
| `prelude.Yesod.Test` | Tests of a site, which visit it as a browser does (the yesod-test package): `get(HomeR())`, `statusIs(200)`, `htmlAnyContain("h1", "Hello")`, and filling in forms by their labels |
| `prelude.Web.ClientSession`, `prelude.Web.PathPieces` | Cookies that a browser can neither read nor change (the clientsession package), and types that can be a piece of a URL (path-pieces) |
| `prelude.Network.Wai` (`.Parse`, `.Test`, `.EventSource`, `.UrlMap`, `.Middleware.*`), `prelude.Network.Wai.Handler.Warp`, `.WarpTLS` | Haskell's interface between web applications and servers (wai, wai-extra, wai-cors, and wai-middleware-static), with middleware for logs, gzip, CORS, basic auth, static files, limits on sizes and times, and so on; and a server (warp, for HTTP/1.1 and HTTP/2) that streams, keeps connections alive, serves ranges of files, and shuts down gracefully |
| `prelude.Data.GraphViz` (`.Attributes.*`, `.Types.*`, `.Algorithms`, `.Commands`, …) | Drawing graphs with Graphviz (graphviz): Dot code from nodes and edges, or from `Data.Graph.Inductive`'s graphs; every attribute, with its values' types; HTML-like labels; graphs written as `do` blocks; a parser and a printer of Dot code; and running `dot`, `neato`, … |
| `prelude.Hakyll` (`.Core.*`, `.Web.*`, …) | Static sites (hakyll): rules, compilers, routes, templates, Markdown, tags, feeds, and pagination; only what has changed is made again. `watch` serves the site as it changes, and `check` finds broken links |
| `prelude.Network.Wai.Application.Static`, `prelude.WaiAppStatic` (`.Types`, `.Listing`, `.Storage.Filesystem`, `.Storage.Embedded`, `.CmdLine`) | Serving a folder of files, or files from memory (wai-app-static): index files, lists of what's in a folder, ETags and dates, and `python -m prelude.WaiAppStatic.CmdLine` |
| `prelude.Network.Wai.RateLimit` (`.Redis`) | Middleware that turns away requests when there are too many (wai-rate-limit), counting them in memory or in Redis |
| `prelude.Prometheus` (`.Metric.*`), `prelude.Network.Wai.Middleware.Prometheus` | Counters, gauges, histograms, and summaries for a Prometheus server (prometheus-client and wai-middleware-prometheus), with metrics of requests, of Python, and of the process |
| `prelude.Servant` (`.API`, `.Server`, `.Links`), `prelude.Servant.Client` | Web APIs whose server, client, and links all come from one description (the servant packages): `"users" / Capture("id", int) / Get([JSON], User) \| "users" / ReqBody([JSON], User) / PostCreated([JSON], User)`. A type checker knows from it what the handlers in `serve(api, handlers)` have to be, and what the functions in `client(api)` are |
| `prelude.Servant.Auth` (`.Server`) | Users of a Servant API, who log in with a JSON web token in a header or a cookie, or with a password (servant-auth, servant-auth-server, and servant-auth-client): `Auth([JWT, Cookie], User) / api` gives a handler an `AuthResult[User]` |
| `prelude.Servant.Multipart` (`.API`, `.Client`) | Forms with files in a Servant API (the servant-multipart packages): `"posts" / MultipartForm(Mem, Post_) / Post([JSON], int)` finds a data type's fields by their names, with files in memory or in temporary files (`Tmp`), limits, and clients |
| `prelude.Servant.API.WebSocket` | WebSockets in a Servant API (servant-websockets): `"chat" / WebSocket()`, whose handler has the connection, and `WebSocketConduit(Question, Answer)`, whose handler is a conduit of values |
| `prelude.Servant.Docs` | Documentation for a Servant API, in Markdown, with examples of what's sent and what comes back (servant-docs) |
| `prelude.Autodocodec` (`.Schema`, `.Yaml`, `.OpenAPI`) | One description of a type for writing its JSON, reading it, and explaining it (the autodocodec packages): `object("Person", record(Person, requiredField("name", str, "what to call them"), …))`; `readYamlConfigFile(Person, path)` shows what can be in a file, in colour, if there's something wrong with it |
| `prelude.Data.OpenApi`, `prelude.Servant.OpenApi` | OpenAPI 3.0 documents, and schemas for types, that values can be checked with and made from (openapi3); `toOpenApi(api)` describes a Servant API (servant-openapi3) |
| `prelude.Data.Morpheus` (`.Types`, `.NamedResolvers`, `.Document`), `prelude.Data.Morpheus.Subscriptions`, `.Client` | GraphQL APIs from data types, whose fields are values, functions of arguments, or actions (morpheus-graphql): `interpreter(RootResolver(Query(...)))` answers requests, `webSocketsApp` sends events to those who have subscribed, and a client gets answers as types of its own. Both kinds of types can be written from a schema |
| `prelude.Network.HTTP.Media` | Media types, languages, and encodings, and choosing what an `Accept` header wants the most (the http-media package) |
| `prelude.Network.GRPC.Client`, `.Server`, `.Common` (`.NextElem`, `.Protobuf`, …), `.Spec` | gRPC (the grapesy and grpc-spec packages): procedures as values, such as `Protobuf("auction.Auction", "Bid", Offer, Lot)`, called with `nonStreaming(conn, bid, offer)`, and clients and servers with every kind of streaming, deadlines, metadata, compression, and reconnecting |
| `prelude.Network.JSONRPC` | JSON-RPC 1.0 and 2.0 (json-rpc): either end of a connection can send requests, notifications, and batches, and answer them, over TCP or anything else that carries bytes; a union of data types says which requests there are: `sendRequest(Add(1, 2), int)` |
| `prelude.Network.HTTP2.Client`, `.Server`, `.Frame`, `.TLS`, `prelude.Network.HPACK` | HTTP/2 clients and servers (the http2 and http2-tls packages): many requests on one connection, server push, trailers, flow control, and pings; its frames, and its compression of headers; with what all versions of HTTP share in `prelude.Network.HTTP.Semantics` (http-semantics), and `prelude.Network.Control` (network-control) |
| `prelude.Network.HTTP.Client` (`.TLS`, `.MultipartFormData`), `prelude.Network.HTTP.Simple`, `prelude.Network.HTTP.Conduit` | Making requests (the http-client and http-conduit packages): `httpJSON(User, "https://...")`, connections that are used again, redirects, cookies, proxies, timeouts, and bodies that are streamed either way |
| `prelude.Network.HTTP.Req` | Requests as one function's arguments (the req package): `req(GET, https("api.github.com") / "users" / name, NoReqBody(), jsonResponse(User), param("page", 2))`, in `Req` or a monad of your own |
| `prelude.Network.Wreq` (`.Session`, `.Cache`, `.Lens`) | The easiest way to use a web service (the wreq package): `get(url)`, `post(url, [("name", "Ann")])`, `getWith(defaults \|> param("q") .~ ["x"], url)`, `asJSON(User, response)`, and lenses for what's in a response |
| `prelude.Web.Authenticate.OAuth` | OAuth 1.0a (the authenticate-oauth package), for clients and servers |
| `prelude.Network.WebSockets` (`.Client`, `.Server`, `.Stream`, …), `prelude.Network.Wai.Handler.WebSockets`, `prelude.Wuss` | WebSockets (the websockets, wai-websockets, and wuss packages): `runServer`, `runClient`, `receiveData(str, connection)`, `sendTextData`, pings, compression, `websocketsOr` for an application that has both kinds of request, and clients of `wss://` addresses |
| `prelude.Network.HTTP.Types`, `prelude.Web.Cookie`, `prelude.Network.Mime`, `prelude.Data.Vault.Lazy` | What those share (the http-types, cookie, mime-types, and vault packages): statuses, methods, headers, query strings, `Set-Cookie`, files' types, and typed keys |
| `prelude.Web.HttpApiData`, `prelude.Web.FormUrlEncoded` | Values as pieces of URLs, headers, and forms (the http-api-data package): `parseQueryParam(int, "12")`, and data types as forms, `urlDecodeAsForm(User, b"name=Ann&age=3")` |
| `prelude.Test.Hspec.Wai` | Tests of web applications, without a server (the hspec-wai package): ``get("/") `shouldRespondWith` 200``, `post`, `postHtmlForm`, `ResponseMatcher`, `jsonBody` |
| `prelude.Text.Regex.Applicative` (`.Common`) | Regular expressions that give values (the regex-applicative package), over anything that has elements: `match(Just$ <$> decimal <* sym("%"), "50%")`, `findLongestPrefix`, `findFirstInfix`, `replace`, in time that's linear in the input |
| `prelude.Text.Alex` | Lexers from regular expressions, as Alex makes (its syntax, start codes, and contexts): `lexer(macros, [(r"$digit+", s => Int(int(s))), ...])` uses the rule that matches the most, in one pass of an automaton |
| `prelude.Text.Happy` (`.GLR`) | Parsers from grammars, as Happy makes (LALR(1), with precedences, parameterized rules, and error recovery): `happy(tokens, rules)` is a function from tokens, and says where the grammar is ambiguous; `GLR` gives every way to parse something |
| `prelude.Text.Earley` (`.Mixfix`) | Any context-free grammar (the Earley package), even one that's ambiguous or recursive on the left: `@nonterminal` functions refer to each other, `fullParses` gives every way to parse something, and `generator` everything that a grammar can parse |
| `prelude.Text.Regex`, `prelude.Text.Regex.TDFA`, `prelude.Text.Regex.Posix`, `prelude.Text.Regex.PCRE` | Regular expressions (regex-compat, regex-tdfa, regex-posix, and regex-pcre): `=~` and `=~~`, `getAllTextMatches`, `matchAll`, `match`, `mkRegex`, `matchRegex`, `subRegex`, `splitRegex`, …; POSIX ones, which match the longest string that they can (unlike Python's), in time that's never exponential, or Perl's (Python's `re`) |
| `prelude.Text.Megaparsec` (`.Char`, `.Char.Lexer`, `.Byte`, `.Byte.Lexer`, `.Byte.Binary`, `.Error`, `.Error.Builder`, `.Debug`) | Parsec's successor (the megaparsec package): error messages that show the line that's wrong, `withRecovery` and `registerParseError` for reporting several errors at once, custom errors, lexers for indentation-sensitive languages (`indentBlock`, `lineFold`), parsers of `str`, `bytes`, or any list of tokens, and `dbg` |
| `prelude.Text.Trifecta` (`.Delta`, `.Rendering`, `.Token`, `.Expr`, …) | Parsers whose errors show their line, with a caret, and which keep where things are (`spanned`, `careted`), to underline them or suggest a fix later; with tokens, comments, and expressions, also for input in pieces (the trifecta and parsers packages) |
| `prelude.Data.Attoparsec.Text`, `.ByteString`, `.ByteString.Char8` (and their `.Lazy`), `.Combinator`, `.Types` | Parsers for input that arrives in pieces (the attoparsec package): `parse` gives a `Partial` when it needs more, and `feed` or `parseWith` provides it; `takeWhile1`, `string`, `scan`, `match_`, `double`, … |
| `prelude.Control.Monad.Combinators` (`.Expr`, `.NonEmpty`), `prelude.Control.Monad.Permutations` | Combinators for any parser, or anything else with `<\|>` (the parser-combinators package): `sepBy`, `between`, `manyTill`, `someTill`, `skipMany`, `makeExprParser` for operator tables, and `runPermutation` |
| `prelude.System.Mem` (`.Weak`, `.StableName`) | `performGC`; weak pointers with finalizers (`mkWeak`, `deRefWeak`, `addFinalizer`, and `mkWeakIORef`/`mkWeakMVar`/`mkWeakThreadId`); `makeStableName` |
| `prelude.GHC.Stack`, `.Records`, `.Exts`, `.Float`, `.Conc` | `callStack`/`prettyCallStack`; `getField`; `the`, `sortWith`, `groupWith`; `castDoubleToWord64`, …; `threadStatus`, `labelThread`, … |
| `prelude.Debug.Trace` | `trace`, `traceShow`, `traceShowId`, `traceM`, `traceStack`, …; `traceEvent` and `traceMarker` log to Python's `logging` |
| `prelude.Data.Fixed` | `mod_` (`mod'`), `div_` (`div'`), `divMod_`, `showFixed` |
| `prelude.System.IO`, `.Exit`, `.Environment` (`.Blank`) | Handles (`withFile`, `hGetLine`, `hSeek`, `hLookAhead`, `hSetBuffering`, encodings, newline modes, `openTempFile`; `withSystemTempFile` and `withSystemTempDirectory` in `.IO.Temp`), `exitWith`, `getArgs`, `withArgs`, `lookupEnv`, … |
| `prelude.System.IO.Error` | `IOError`s as in GHC: `mkIOError`, `ioeGetErrorType`/`ioeGetFileName`/…, `annotateIOError`, `isDoesNotExistError`, `isEOFError`, `catchIOError`, `tryIOError`, and GHC's `show` format |
| `prelude.System.Console.GetOpt` | `getOpt`/`getOpt_` with `Permute`/`RequireOrder`/`ReturnInOrder`, `NoArg`/`ReqArg`/`OptArg`, unique prefixes of long options, and `usageInfo` (output and error messages match GHC's) |
| `prelude.System.Console.CmdArgs` (`.Explicit`, `.Implicit`, `.GetOpt`, `.Text`, `.Verbosity`, …) | A program's command line from a record of its options (the cmdargs package): `Options(jobs=1 & help("How many") & name("j"), files=[] & args)`, with commands for a union's constructors (`modes`), help in Haskell's layout, versions, verbosity, `@file` arguments, and completion in bash; and `Explicit`'s modes and flags, which are values |
| `prelude.System.Timeout`, `.IO.Unsafe` | `timeout`; `unsafePerformIO` |
| `prelude.System.FilePath` | The filepath package: `</>`, `<.>`, `splitExtension`, `takeBaseName`, `splitPath`, `normalise`, `makeRelative`, `splitDrive`, `-<.>`, … (matching its documented examples) |
| `prelude.System.FilePath.Glob` (`.Primitive`) | Finding files by patterns (the Glob package): `glob("src/**/*.coco")`, `match("*.[ch]", "main.c")`, and `<1-12>` for numbers |
| `prelude.System.FilePath.Find`, `.GlobPattern`, `.Manip` | Searching directories by clauses, and changing files with functions (the filemanip package): `find(always, (extension ==? ".coco") &&? (fileSize >? 1000), "src")`, `fold`, `path ~~ "*.(py\|coco)"`, `modifyInPlace(str, .replace("a", "b"), path)` |
| `prelude.System.Directory` | The directory package: `createDirectoryIfMissing`, `listDirectory`, `doesFileExist`, `withCurrentDirectory`, `findExecutable`, `getPermissions`, `getXdgDirectory`, … |
| `prelude.System.Process` | The process package: `readProcess`, `readProcessWithExitCode`, `callProcess`, `proc`/`shell` with `CreateProcess` fields, `createProcess` pipes as Handles, `waitForProcess`, `createPipe`, `runInteractiveProcess`, process groups and sessions, … |
| `prelude.System.Process.Typed` | Running programs, with what's connected to them in the type (the typed-process package): `proc("sort", []) \|> setStdin$(b"b\na\n") \|> readProcess_`, `withProcessWait`, `createPipe`, and `ExitCodeException`s that say what the program wrote |
| `prelude.System.Console.ANSI` (`.Codes`, `.Types`) | A terminal's colors, cursor, and screen (the ansi-terminal package): `setSGR`, `setCursorPosition`, `clearLine`, `hyperlink`, `getTerminalSize`, `getCursorPosition` |
| `prelude.System.Posix` | What Unix systems have (the unix package): `forkProcess` and `executeFile`, signals, whose handlers are IO actions (`installHandler(sigTERM, Catch(action), nothing)`), file descriptors, pipes and locks, files' owners, modes and times, terminals, users and groups, resource limits, semaphores, shared memory, and C libraries; on Windows, they raise an IOError |
| `prelude.System.ProgressBar` | A bar that shows how much is done, with percentages, estimates, and labels of your own (the terminal-progress-bar package) |
| `prelude.System.Console.Haskeline` (`.Completion`, `.History`, `.IO`) | Reading lines that can be edited (the haskeline package): `getInputLine("> ")`, with a history, completion, and keys as in Emacs or vi, set in `~/.haskeline`; `getPassword`, `withInterrupt` for control-C, and `getExternalPrint` for output from other threads |
| `prelude.Brick` (`.Main`, `.Widgets.*`, `.Forms`, `.Keybindings`, `.Themes`, `.Focus`, `.Animation`, …) | Whole-screen applications for the terminal (the brick package): an `App` says how to draw a state, as `Widget`s that go beside (`<+>`) and under (`<=>`) each other, and what each event does to it. Lists, editors, dialogs, menus, tables, forms, file browsers, scrolling, borders that join, the mouse, and keys and colors that can be changed in a file |
| `prelude.System.Console.Concurrent`, `prelude.System.Console.Regions` | Output from several threads and processes at once (the concurrent-output package): `outputConcurrent` and `createProcessConcurrent` don't mix up what they write, and `withConsoleRegion(Linear(), r => …)` has lines at the bottom of the terminal that `setConsoleRegion` changes, or that follow an `STM` action's result |
| `prelude.Graphics.Vty` (`.Image`, `.Attributes`, `.Input`, `.Inline`, `.CrossPlatform`, …) | What Brick is made from (the vty packages): images made of text, which are drawn by writing only the lines that have changed, and events for keys, the mouse, pasting, and resizing |
| `prelude.Codec.Picture` (`.Types`, `.Png`, `.Jpg`, `.Gif`, `.Bitmap`, `.Tga`, `.Tiff`, `.HDR`, `.Metadata`, `.ColorQuant`, `.Saving`) | Reading and writing images (the JuicyPixels package), without any libraries: `readImage("photo.jpg")` for PNG, JPEG (progressive too), GIF, BMP, TGA, TIFF, and Radiance files, `generateImage((x, y) => PixelRGB8(x, y, 128), 256, 256)`, `pixelMap`, `convertImage(Pixel8, img)`, `savePngImage`, `writeGifAnimation`, `palettize`, and what a file says about its image, Exif included |
| `prelude.Codec.QRCode` (`.Intermediate`, `.JuicyPixels`) | QR codes (the qrcode-core and qrcode-juicypixels packages): `encodeText(defaultQRCodeOptions(M()), Utf8WithoutECI(), url)`, with each part of a text encoded in the shortest way, as an image or a matrix of anything |
| `prelude.FRP.Yampa` (`.Event`, `.Switches`, `.Task`, `.Conditional`, …) | Programs whose inputs and outputs change over time, like games and simulations (the Yampa package): signal functions such as `integral`, `edge`, and `hold`, which `@proc` puts together in an `async def` as Haskell's arrow notation does (`speed = await integral(gravity)`), `switch` from one to another when something happens, `parB` and `pSwitch` for collections of them, and `reactimate` and `embed` to run them |
| `prelude.Data.MonadicStreamFunction`, `prelude.Control.Monad.Trans.MSF` (`.Except`, `.Maybe`, `.State`, `.List`, …) | Functions with a memory and with effects in any monad, run once for each input (the dunai package): `@MSF.proc` for arrow notation, `count`, `sumS`, `mealy`, and `feedback`, `embed` and `reactimate` to run them, and `MSFExcept`, a monad for what comes after an MSF ends |
| `prelude.Apecs` (`.Stores`, `.System`, `.Tags`, `.Experimental.Reactive`, `.Experimental.Children`, …) | An entity-component system for games and simulations (apecs): `@component(Map)` above a data type says how it's stored, and `cmap(type (Position; Velocity), def ((p, v)) => Position(p.x + v.x))` moves every entity that has both. A type such as `(Position; Not[Frozen]; Maybe[Name])` is a query, and what's written goes by what it is |
| `prelude.Reactive.Banana` (`.Combinators`, `.Frameworks`, `.Model`), `prelude.Control.Event.Handler` | Functional reactive programming with events and behaviors (the reactive-banana package): `accumB`, `stepper`, `switchE`, ..., and networks that take events from handlers and run actions for them, `reactimate(fmap(print, event))` |
| `prelude.Money`, `prelude.Money.Currencies` | Amounts of money, exactly, each with its currency (the safe-money package): `discreteFromDense(Round(), "cent", dense_("USD", Fraction(341, 200)))` gives 170 cents and the half of one that's left, and dollars can't be added to euros. Import it qualified |
| `prelude.Graphics.Gloss` (`.Interface.Pure`, `.Interface.IO`, `.Data.*`, `.Geometry.*`, `.Export`, `.Juicy`), `prelude.Graphics.Gloss.Data.QuadTree`, `prelude.Graphics.Gloss.Algorithms.RayCast` | Pictures, animations, simulations, and games from a few functions (the **gloss** package, with gloss-export, gloss-juicy, and gloss-algorithms): `animate(InWindow("Clock", (250, 250)), black, time => rotate(6 * time, hand))`. The window is a page that the program opens in a browser, and a picture or an animation can also be written to a file |
| `prelude.Graphics.UI.Threepenny` (`.Core`, `.Elements`, `.Attributes`, `.Events`, `.Widgets`, `.Canvas`, `.SVG`, …), `prelude.Reactive.Threepenny` | User interfaces that a browser shows, without writing any JavaScript (the threepenny-gui package): `startGUI(defaultConfig, setup)`, where `setup` makes elements, `await (UI.button |> set$(text, "Click me!"))`, and says what happens with them, `await on(UI.click, button, _ => ...)`. `sink` keeps an attribute the same as a behavior, which is a value that changes |
| `prelude.Foreign.JavaScript`, `prelude.Foreign.RemotePtr` | What that's made with: running JavaScript in a browser, `callFunction(window, str, ffi("navigator.userAgent"))`, and giving it functions from here |
| `prelude.Diagrams` (`.Prelude`, `.Backend.SVG`, `.TwoD.*`, `.Trail`, `.Animation`, …) | Pictures, made by putting smaller ones together (the diagrams packages, in two dimensions): `circle(1) \|\|\| square(2)`, `\|> fc$(red) \|> rotateBy$(1/8)`, with paths, arrows between named parts, splines, offsets, gradients, clipping, text, and images, saved as SVG by `renderSVG`, or by a program that `mainWith` makes from a diagram or a function (`import *` from `.Diagrams.Prelude`) |
| `prelude.Graphics.Rendering.Chart` (`.Easy`, `.Plot.*`, `.Axis.*`, `.Layout`, `.Backend.Diagrams`, …) | Charts (the Chart package): lines, points, bars, areas, histograms, pies, candles, error bars, and vectors, on axes that suit the type of the values (numbers, dates, percentages, logarithms, names), beside or above each other, as SVG or an image. `Layout("Prices", plots=[PlotLines("ours", [prices])])`, or `await plot(line("ours", [prices]))` in a block, changed with lenses as in Haskell |
| `prelude.Graphics.Rasterific` (`.Texture`, `.Transformations`, `.Immediate`) | Drawing on images of pixels, anti-aliased (the Rasterific package), without any libraries: `fill(circle(V2(50, 50), 30))`, `stroke`, `dashedStroke`, `withClipping`, `printTextAt`, gradients, patterns, and groups with an opacity, for `renderDrawing` |
| `prelude.Diagrams.Backend.Rasterific` (`.CmdLine`, `.Text`) | Diagrams as PNG, JPEG, TIFF, BMP, and animated GIF files (the diagrams-rasterific package): `renderRasterific("logo.png", mkWidth(400), d)` |
| `prelude.Diagrams.TwoD.Layout` (`.Tree`, `.Grid`, `.CirclePacking`, `.Constrained`), `.Path` (`.Turtle`, `.LSystem`, `.IteratedSubset`, `.Metafont`, `.Boolean`, `.IntersectionExtras`, …), `.Tilings`, `.Apollonian`, `.Sunburst`, … | What the diagrams-contrib package adds: trees, grids, and layouts from equations; turtle graphics, L-systems, and fractals; METAFONT's curves (`metafont(p .--. q .--. cyclePath)`); the union, intersection, and difference of paths; and tilings of the plane |
| `prelude.Physics.ForceLayout`, `prelude.Optimisation.CirclePacking`, `prelude.Math.MFSolve` | Places for things: graphs as springs and charges (force-layout), circles close together (circle-packing), and equations that are solved as they come, in any order (mfsolve) |
| `prelude.Graphics.Text.TrueType` | The outlines, sizes, and kerning of the letters in TrueType fonts, and finding the system's fonts (the FontyFruity package) |
| `prelude.Euterpea` (`.Music`, `.IO.MIDI`, `.IO.Audio`) | Music (the Euterpea package): notes and rests joined with `+` (one after another) and `|` (at once), transformations, phrases, and forever; to and from MIDI files, and to WAVE files with instruments made from signal functions: `writeMidi("tune.mid", instrument(Flute, line([c(4, qn), e(4, qn), g(4, hn)])))` |
| `prelude.Codec.Midi`, `prelude.Codec.Wav`, `prelude.Data.Audio` | MIDI and WAVE files, and arrays of samples (the HCodecs package) |
| `prelude.Network.Socket` (`.ByteString`), `prelude.Network.Run.TCP`, `.UDP` | Sockets (the network package), whose waits can be interrupted, and servers and clients on them (network-run): `runTCPServer(nothing, "8080", s => recv(s, 1024).__bind__(sendAll$(s)))` |
| `prelude.Network.DNS` (`.Lookup`, `.LookupRaw`, `.Resolver`, `.Types`, `.Utils`, `.Encode`, `.Decode`, `.IO`) | A client of the Domain Name System, and its messages (the dns package): `withResolver(seed, lookupA$(?, "example.com"))`, `lookupMX`, `lookupTXT`, `lookupSRV`, … |
| `prelude.Data.IP` (`.RouteTable`) | IP addresses, ranges of them, and routing tables (the iproute package): `read("192.0.2.0/24", AddrRange[IPv4])`, `address `isMatchedTo` addresses`, `lookup(address, table)` |
| `prelude.Network.Transport` (`.TCP`, `.InMemory`) | Connections between end points, which carry whole messages in order, and say when they're lost (the network-transport packages) |
| `prelude.Control.Distributed.Process` (`.Node`, `.Closure`, `.Backend.SimpleLocalnet`), `prelude.Control.Distributed.Static` | Cloud Haskell (the distributed-process packages): processes that send each other messages, on any number of computers. `spawn(node, mkClosure(func)(x))` starts one somewhere else, `expect(tp)` and `receiveWait([match(tp, handler), …])` wait for a message of some type, and `link` and `monitor` find out how others end |
| `prelude.Control.Distributed.Process.ManagedProcess` (`.Client`, `.Server`, `.Server.Priority`, `.Server.Restricted`), `.Extras` (`.Time`, `.Timer`), `.Async` | Servers for Cloud Haskell (distributed-process-client-server), as with Erlang's gen_server: `ProcessDefinition(apiHandlers=[handleCall(Total, (total, _) => reply(total, total)), …])` says what one does with each type of message, `serve` runs it, and `call(int, server, Total())` asks it something, wherever it is. `.Priority` sorts and checks messages first. Timers, names as addresses, and processes that work something out, which can be waited for and cancelled (-extras, -async) |
| `prelude.Control.Distributed.Process.Supervisor` | Supervision trees (distributed-process-supervisor): processes that start others from `ChildSpec`s, and start them again if they end, by themselves or with their siblings, unless it happens too often |
| `prelude.Network.Mail.Mime`, `prelude.Network.Mail.SMTP` | Emails (the mime-mail and smtp-mail packages): `simpleMail`, attachments, images inside of HTML, and sending them, with the system's sendmail or through a server: `sendMailWithLoginTLS("smtp.example.com", user, password, mail)` |
| `prelude.Graphics.Svg` (`.Core`, `.Path`, `.Elements`, `.Attributes`) | SVG documents, written like Lucid's HTML (the svg-builder package) |
| `prelude.Graphics.Vega.VegaLite` | Charts as values, drawn in a browser by Vega-Lite (the hvega package): `toVegaLite([dataFromUrl("cars.json", []), mark(Circle(), []), encoding(position(X(), [PName("Horsepower"), PmType(Quantitative())])), …])`, with transformations of data, layers, facets, selections, and maps; `toHtmlFile`, `toHtml`, and `fromVL` |
| `prelude.Granite` (`.Svg`, `.Spec`, `.Scale`, …) | Charts as text in a terminal, or as SVG (the granite package): `bars([("A", 3), ("B", 5)], defPlot)`, lines, points, boxes, pies, heatmaps, flame graphs, and a grammar of graphics for any others |
| `prelude.DataFrame` (`.Functions`, `.Operators`, `.Display.Terminal.Plot`, `.IO.CSV`, `.IO.JSON`) | Tables with named columns (the dataframe package): `games \|> D.groupBy$(["team"]) \|> D.aggregate$([F.mean(F.int("goals")) `as_` "mean"])`, with expressions of columns, missing values as `Maybe`s, joins, reshaping, samples, statistics, charts, records, and CSV and JSON files |
| `prelude.Data.Active` | Values that change over time, with a start and an end (the active package): `ui`, `stretch(2, a)`, `a ->> b`, and `simulate`, which animations are made of |
| `prelude.System.Console.Terminfo` | What a terminal can do, from its terminfo entry (the terminfo package): `setupTermFromEnv`, `getCapability`, `tiGetStr`, `tParm`, `termColors` |
| `prelude.Database.SQLite.Simple` (`.FromRow`, `.FromField`, `.Function`, …) | SQLite databases (the sqlite-simple package), with data types as rows: `query(User, conn, "SELECT * FROM users WHERE age >= ?", (18,))`, `executeMany`, `fold`, `withTransaction`, `withSavepoint`, and SQL functions written in Coconut |
| `prelude.Database.PostgreSQL.Simple` (`.FromRow`, `.FromField`, `.Transaction`, `.Notification`, `.Copy`, `.Range`, `.HStore`, …), `.LibPQ` | PostgreSQL databases (the postgresql-simple and postgresql-libpq packages), without anything to install: the same functions as SQLite's, and arrays, ranges, JSON, `COPY`, `LISTEN`, cursors, large objects, and transactions that try again |
| `prelude.Hasql` (`.Connection`, `.Session`, `.Statement`, `.Encoders`, `.Decoders`, `.Pipeline`, `.Transaction`, `.Pool`, `.Interpolate`, `.TH`, …) | PostgreSQL with statements whose parameters and results have types, sent in the server's binary format (the hasql packages): `maybeStatement("select name :: text from users where id = $1 :: int8")`, `interp(True, sql("select * from users where age > #{age}", age=18), type User[])`, pipelines of statements that are sent together, and pools of connections |
| `prelude.Database.Redis` (`.Sentinel`, `.Cluster`) | The Redis database (the hedis package): `Redis.set("hello", "world")`, with commands that don't depend on each other sent together, transactions, scripts, streams, publishing and subscribing, clusters, and sentinels |
| `prelude.Database.Persist` (`.Sqlite`, `.Postgresql`, `.Postgresql.JSON`, `.Sql`) | An SQLite or PostgreSQL database whose tables are data types (the persistent, persistent-sqlite, and persistent-postgresql packages): `insert(Person("Ann", 30))`, `selectList(Person, [P.age >=. 18], [Desc(P.age)])`, `updateWhere`, `getBy`, and migrations that make the tables fit the types |
| `prelude.Data.Acid` (`.Advanced`, `.Memory`, `.Remote`, `.Repair`) | A program's state in ordinary values, that's safe on the disk (the acid-state package): `@acidEvent` above the functions that change it, `update(acid, insertKey("a", "1"))`, `query(acid, lookupKey("a"))` |
| `prelude.Database.Esqueleto` (`.Experimental`, `.SQLite`, `.PostgreSQL`, `.PostgreSQL.JSON`) | SQL's queries as `do` blocks over those tables (the esqueleto package): joins, subqueries, aggregates, unions, and recursive queries; and PostgreSQL's arrays, JSON, `DISTINCT ON`, `LATERAL`, `ON CONFLICT`, and locks |
| `prelude.Language.LSP.Server`, `.Protocol.Types`, `.Protocol.Message`, `.Protocol.Capabilities`, `.VFS`, `.Diagnostics`, `.Logging` | Language servers, which tell editors about a language (the lsp and lsp-types packages): handlers for the protocol's methods, `requestHandler(SMethod_TextDocumentHover, (request, respond) => respond(Right(Hover(mkMarkdown("*hi*")))))`, in the monad `LspM`, which knows the documents that are open, the settings, and what the editor can do; every type of version 3.17 of the protocol, with its JSON; and progress, dynamic registration, and diagnostics by source |
| `prelude.Language.LSP.Test` (`.Exceptions`, `.Parsing`) | Testing any language server with a script that plays the editor's part (the lsp-test package): `runSession("my-server --stdio", fullLatestClientCaps, "tests/data", session)`, where a `Session` opens and changes documents, asks for things, and waits for messages with the combinators that parsers have |
| `prelude.Language.Haskell.Exts` (`.Syntax`, `.Parser`, `.Lexer`, `.Pretty`, `.ExactPrint`, `.Build`, `.Fixity`, `.Extension`, …), `prelude.Language.Preprocessor.Unlit` | Haskell's own syntax as data types (the haskell-src-exts package), with GHC's extensions: `parseModule("main = print 1")` gives a tree that knows where everything is, `prettyPrint` lays one out, and `exactPrint` puts a source back together as it was, comments and all |
| `prelude.Language.JavaScript.Parser`, `prelude.Language.JavaScript.Process.Minify` | JavaScript as data types (the language-javascript package), up to ECMAScript 2015, with async functions: `readJs(source)` gives a tree that holds every space and comment, `renderToString` gives the same source back, and `minifyJS` makes it short |
| `prelude.Distribution.PackageDescription`, `prelude.Distribution.Version` | What `.cabal` files say about Haskell's packages (the Cabal-syntax package): `parseGenericPackageDescription(source)` reads a file, or gives errors and warnings with their places, `showGenericPackageDescription` writes one, and `finalizePD` decides its conditions for a system, a compiler, and flags. There are versions and their ranges, SPDX licenses, lenses for every field, `Distribution.Fields` for the syntax alone, and `Distribution.FieldGrammar`, which makes a reader and a writer of your own fields from one description. |
| `prelude.Language.Python.Version3`, `.Version2` (with `.Common`) | Python as data types (the language-python package): `parseModule(source, "file.py")` gives a tree that knows where everything is, and its comments, and `prettyText` prints one |
| `prelude.Language.SQL.SimpleSQL` (`.Parse`, `.Pretty`, `.Syntax`, `.Dialect`, `.Lex`) | A parser of SQL into data types, and a printer that lays it out (the simple-sql-parser package), in the dialects of the SQL:2011 standard, PostgreSQL, MySQL, Oracle, SQL Server, or your own: `parseQueryExpr(postgres, "", nothing, "select a from t limit 3")` |
| `prelude.Turtle` (`.Prelude`, `.Shell`, `.Pattern`, `.Format`, `.Options`) | Shell scripts (the turtle package): `stdout(grep(has("err"), input("app.log")))`, `find`, `cp`, `inproc`, `inshell`, `fold`, and `do` blocks that go through a `Shell`'s values, stopping commands whose output isn't needed any more |
| `prelude.Path` (`.IO`) | File paths whose types say if they're absolute, and if they're of files or directories (the path and path-io packages): `absdir("/home/ann") </> relfile("notes.md")` is a `Path[Abs, File]`; `listDirRecur`, `walkDir`, `withSystemTempDir`, … |
| `prelude.Control.Monad.Managed` (`.Safe`) | Resources without a level of nesting for each (the managed package): `reader = await managed(withFile("a", ReadMode))` in a `do` block that `runManaged` runs |
| `prelude.Formatting` (`.Combinators`, `.Time`, …) | Text from formats that are values (the formatting package): `F.format("Hello, " + F.text + ", it's " + F.fixed(1) % "°", "Ann", 21)`, `F.commas`, `F.bytes`, and `diff(True)` from `.Time` ("a few hours ago"), … |
| `prelude.Text.PrettyPrint.Boxes` | Text in rows and columns (the boxes package): `hsep(2, top, [names, counts])`, `vcat`, `para`, `punctuateH` |
| `prelude.Colonnade` (`.Encode`) | Tables whose columns are functions (the colonnade package): `ascii(mconcat([headed("Name", .name), headed("Age", .age ..> str)]), people)`, headers over several columns, and what other kinds of output, such as HTML, need |
| `prelude.Text.Colour` (`.Layout`, `.Chunk.Parsing`, …) | Coloured text for terminals, in as many colours as each of them has (the safe-coloured-text packages): `putChunksLocale([fore(red, "no"), " ", bold("yes")])`, tables, and reading what other programs have coloured |
| `prelude.Text.LaTeX` (`.Base.Parser`, `.Base.Syntax`, `.Base.Warnings`, `.Packages.*`, …) | Documents in LaTeX (the HaTeX package): `document(section("One"), "5% is ", textbf("bold"))`, or `await section("One")` in a `LaTeXT`; math (`1 / raw("x")` is a fraction), tables, and LaTeX's packages: `AMSMath`, `AMSThm`, `Beamer` for slides, `TikZ` for drawings, `Hyperref`, `BibLaTeX`, …; and a parser of LaTeX |
| `prelude.Text.BibTeX.Parse`, `.Entry`, `.Format` | Files of references (the bibtex package) |
| `prelude.Text.Layout.Table` (`.Cell.Formatted`, `.Cell.WideString`, `.Pandoc`, …) | Tables and grids of text (the table-layout package): `tableString(columnHeaderTableS([fixedLeftCol(10), numCol], unicodeS, titlesH(["Text", "Number"]), rows))`, with numbers lined up by their points, long cells cut off, and lines of many styles |
| `prelude.Algebra.Graph` (`.AdjacencyMap`, `.NonEmpty`, `.Relation`, `.Undirected`, `.Labelled`, `.Acyclic`, `.Bipartite`, `.Export.Dot`, …) | Graphs as expressions (the algebraic-graphs package): `1 * (vertex(2) + 3)` has edges from 1 to 2 and 3. Depth-first searches, topological sorts, components, closures, shortest paths by labelling edges with a semiring (`Label`), matchings, and Graphviz files |
| `prelude.Algebra.Lattice` (`.Ordered`, `.Lifted`, `.Free`, …), `prelude.Algebra.Heyting`, `prelude.Algebra.PartialOrd` | Joins and meets as `\|` and `&` (the lattices package): `join({"x": {1}}, {"x": {2}})`, `lfpFrom` (fixed points), and `isProvable` for intuitionistic logic |
| `prelude.Data.Colour` (`.SRGB`, `.Names`, `.RGBSpace.HSL`, `.RGBSpace.HSV`) | Colors that blend as light does (the colour package): `blend(0.5, lime, red)`, `withOpacity`, `over`, `sRGB24show` |
| `prelude.Data.Ini.Config` (`.Bidir`, `.Raw`) | INI files (the config-ini package): `section("server", ...)` and `fieldOf("port", number)`, or a specification that reads and writes, and keeps the comments and order of a file that it updates |
| `prelude.Data.Text.Zipper`, `prelude.Text.Wrap`, `prelude.Data.CircularList`, `prelude.Data.IMap` | Text with a cursor (the text-zipper package), breaking lines (word-wrap), lists that go around (data-clist), and maps with the same value for a run of keys (brick) |
| `prelude.Data.List.PointedList` (`.Circular`) | Lists that always have an element in focus (the pointedlist package), as for a menu or tabs: `next`, `previous`, `moveTo`, `insert`, `delete`, `find` |
| `prelude.Data.DList`, `prelude.Data.List.Ordered` | Lists with a cheap append (the dlist package), and sorted lists as sets and bags, lazily enough for infinite ones (the data-ordlist package): `union`, `minus`, `mergeAll`, `nubSort` |
| `prelude.System.Random` (`.Stateful`) | The random package: the SplitMix `StdGen` (`mkStdGen 42` and its outputs match Haskell's), `randomR`, `random`, `randomRs`/`randoms` (infinite iterators), `split`, `uniformR`, `uniformShuffleList`, seeds that can be saved, `randomRIO`/`getStdRandom` in IO, and generators that live in IO, ST, STM, or State (`uniformRM`, `runStateGen`) |
| `prelude.System.Random.Shuffle` | `shuffleM` in any `MonadRandom`, and `shuffle` by numbers that say what to take next (the random-shuffle package) |
| `prelude.System.Clock`, `.Clock.Seconds` | The system's clocks (the clock package): `getTime(Monotonic())` is a `TimeSpec`, or a number of seconds |
| `prelude.Codec.Compression.GZip`, `.Zlib`, `.Zlib.Raw` | Compressing `bytes` (the zlib package): `GZip.decompress(GZip.compress(b"text"))`, with levels, strategies, and dictionaries |
| `prelude.Codec.Archive.Tar` (`.Entry`, `.Check`, `.Index`), `prelude.Codec.Archive.Zip` | Archives (the tar and zip-archive packages): `create("x.tar", ".", ["src"])`, `extract`, which never writes outside of its directory, `append`, and `pack`, `write`, `read`, and `unpack` for the entries, which are read as they're needed; zip archives as values, `addFilesToArchive([OptRecursive()], emptyArchive, ["src"])`, `fromArchive`, `toArchive` |
| `prelude.Codec.Xlsx` (`.Formatted`, `.Lens`, `.Parser.Stream`, `.Writer.Stream`) | Spreadsheets for Excel and LibreOffice (the xlsx package): cells, formulas, formats, comments, pictures, charts, tables, pivot tables, and so on. `toXlsx(contents)` and `fromXlsx(time, xlsx)`, or a row at a time for large sheets |
| `prelude.System.CPUTime`, `.Info`, `.Mem` | `getCPUTime`; `os`, `arch`, `compilerVersion`; `performGC` |
| `prelude.Statistics.Distribution` (`.Normal`, `.Gamma`, `.Binomial`, `.StudentT`, …) | Probability distributions (the statistics package): `cumulative`, `quantile`, `density`, `probability`, `mean`, `variance`, `genContVar`, `fromSample`, …, of 19 of them and of your own |
| `prelude.Numeric.Probability.Distribution` (+ `.Transition`, `.Random`, `.Simulation`, `.Trace`, `.Monad`, `.Object`, `.Expectation`, `.Percentage`) | Distributions as a monad (the probability package), with exact Fractions: `die = Dist.uniform(range(1, 7))`, `Dist.expected(die + die)`, `Dist.probability(event, dist)`, `Dist.filter` for what's given; and what comes out of running a process many times (`1000 ~. step`) |
| `prelude.Statistics.Sample` (`.Powers`, `.Histogram`, `.KernelDensity`), `prelude.Statistics.Quantile`, `.Correlation`, `.Transform`, `.Matrix` | What a sample is like: `mean`, `stdDev`, `quantiles`, `spearman`, `kde`, `fft`, … |
| `prelude.Statistics.Test.*`, `prelude.Statistics.Resampling` (`.Bootstrap`), `prelude.Statistics.Regression` | Tests of hypotheses (`welchTTest`, `mannWhitneyUtest`, `levenesTest`, …), confidence intervals from resampling, and `olsRegress` |
| `prelude.Numeric.AD` (`.Newton`, `.Halley`, `.Mode.*`) | Derivatives by automatic differentiation (the ad package), of ordinary functions: `diff(sin, 0.0) == 1.0`, `grad`, `jacobian`, `hessian`, `diffs` and `taylor` (every order, as they're looked at), `findZero`, `gradientDescent`, … |
| `prelude.Numeric.Backprop` (`.Op`, `.Class`, `.Prelude`) | Gradients of functions of anything that holds numbers (the **backprop** package): `gradBP(loss, network)` is another network. The function gets a `BVar`, whose fields and elements are more of them, so it's written like any other; an `Op` is a function that knows its own gradient, for what isn't arithmetic |
| `prelude.Numeric.Units.Dimensional` (`.Prelude`, `.SIUnits`, `.NonSI`, `.Dynamic`) | Arithmetic with units (the dimensional package): `90 * kilo(meter) / hour == 25 * meter / second`, `showIn(minute, t)`; adding meters to seconds is an error, which pyright also finds |
| `prelude.Numeric.Integration.TanhSinh`, `prelude.Math.Integrators` (`.StormerVerlet`) | Integrals (the integration package), and how a physical system moves (from the monad-bayes package) |
| `prelude.Numeric.Log` (`.Signed`), `prelude.Data.ExactPi` | Numbers kept as their logarithms, for products of many probabilities (the log-domain package), and exact multiples of powers of pi (exact-pi) |
| `prelude.Data.Interval`, `.IntegerInterval`, `.IntervalSet`, `.IntervalMap.Lazy`, `.IntervalRelation`, `.ExtendedReal` | Intervals, whose ends can be open, closed, or infinite (data-interval, extended-reals): `0 <=..< 10`, arithmetic, `member`, `intersection`, comparisons of all their elements (`<!`) or of some (`<?`), Allen's relations, sets of intervals, and maps from them |
| `prelude.Numeric.Interval` (`.NonEmpty`) | Arithmetic with intervals, for everything that a calculation can give (the intervals package): `(10 +/- 0.5) * (3 `through` 4)`, `1 / (0 `through` 4)`, and comparisons that are certain (`<!`) or possible (`<?`) |
| `prelude.Data.TDigest` (`.Vector`, `.NonEmpty`, `.Postprocess`) | Quantiles of more numbers than there's room for (the tdigest package): `tdigest(100, times) \|> quantile$(0.99)` |
| `prelude.Data.KdMap` and `.KdTree` (`.Static`, `.Dynamic`) | Points in any number of dimensions, and finding the nearest ones (the kdt package): `nearest(build(tuple, points), (2, 2))`, `inRadius(points, 3, (2, 2))` |
| `prelude.Data.RTree` (+ `.MBB`, `.Strict`) | A map whose keys are rectangles (the data-r-tree package): `intersect(mbb(3, 0, 7, 1), city)` finds the values of those that touch one, without looking at all of them |
| `prelude.Data.Histogram` (+ `.Fill`, `.ST`, and `.Bin` with `.BinVar`, `.MaybeBin`, and `.Extra`) | Histograms with any kind of bins, in one dimension or two, several of which can be filled in one pass (the histogram-fill package): `fillBuilder(mkSimple(binD(0, 4, 2)), xs)`, `mkSimple(binI(1, 6) >< binI(1, 6))`, `joinHBuilder([ages, ages <<? adult])` |
| `prelude.Data.Poly` (`.Sparse`, `.Multi`, `.Laurent`, `.Multi.Laurent`, `.Orthogonal`, …) | Polynomials (the poly package), in one variable or many, whose coefficients can be from any semiring: `(X + Y) ** 2`, `eval`, `subst`, `deriv`, `integral`, `gcd`, `quotRem`, negative powers, and Legendre's, Chebyshev's, Hermite's, … |
| `prelude.Data.Mod` | Integers by a modulus (the mod package): `Mod(3, 10) ** -1` |
| `prelude.Math.NumberTheory` (`.Primes`, `.ArithmeticFunctions`, `.Moduli`, `.Quadratic.GaussianIntegers`, `.Recurrences`, `.Zeta`, `.DirichletCharacters`, `.Roots`, …) | Number theory (arithmoi, integer-roots): `factorise(2 ** 64 + 1)`, `primes$[10 ** 6]`, primality with a proof, counting primes, totients and divisors (also by a sieve, or backwards), square roots, equations, and discrete logarithms by a modulus, Gaussian and Eisenstein integers, and sequences such as `partition`, `bernoulli`, and `stirling2` |
| `prelude.Math.Combinat` (`.Partitions`, `.Permutations`, `.Tableaux`, `.Trees`, `.LatticePaths`, `.Sets`, `.Compositions`, …) | Counting and enumerating things (the combinat package): `partitions(5)`, `standardYoungTableaux`, `nthNestedParentheses`, Kostka numbers and Littlewood-Richardson coefficients, random choices of each kind, and pictures in ASCII |
| `prelude.Linear` (`.V2`, `.V3`, `.V4`, `.Matrix`, `.Quaternion`, `.Affine`, `.Projection`, `.Plucker`, `.V`, …) | Vectors, matrices, and quaternions (the linear package): `V2(1, 2) + V2(3, 4)`, `dot`, `cross`, `norm`, `m !* v`, `inv33`, `luSolve`, `rotate`, `slerp`, `lookAt`, optics like `_xy`, … |
| `prelude.Data.Geometry` (`.Point`, `.Vector`, `.Line`, `.LineSegment`, `.Box`, `.Ball`, `.Triangle`, `.Polygon`, `.PolyLine`, `.BezierSpline`, `.Transformation`, …) | Geometry with exact numbers (the hgeometry package): points, with or without something extra, and shapes, which `intersect`, can be moved, and know their `area`, `centroid`, and what's `inPolygon`. Integers stay exact: where two lines meet is a `Fraction` |
| `prelude.Algorithms.Geometry` (`.ConvexHull`, `.DelaunayTriangulation`, `.PolygonTriangulation`, `.LineSegmentIntersection`, `.VisibilityPolygon`, `.SSSP`, `.LinearProgramming`, `.SmallestEnclosingBall`, `.ClosestPair`, `.Diameter`, `.EuclideanMST`, `.PolyLineSimplification`, `.FrechetDistance`, `.LowerEnvelope`, `.RedBlueSeparator`, `.RayShooting`, `.WSPD`) | hgeometry's algorithms, each compared with a simple version of it on random shapes |
| `prelude.Data.Geometry.PlanarSubdivision`, `.Arrangement`, `.PointLocation`, `.VerticalRayShooting`, `prelude.Data.PlanarGraph` | What lines, line segments, or polygons divide the plane into, with data for each corner, edge, and face: `fromCrossingSegments(segments) \|> facePolygons`; and finding the face that a point is in |
| `prelude.Data.Geometry.IntervalTree`, `.SegmentTree`, `.RangeTree`, `.KDTree`, `.PrioritySearchTree`, `.QuadTree` | Trees for finding intervals and points |
| `prelude.Data.Range`, `.Data.Ext`, `.Data.UnBounded`, `.Data.Intersection` | Ranges with open or closed ends; anything with something extra; and what two shapes have in common |
| `prelude.Numeric.LinearAlgebra` (`.Data`) | Vectors and matrices of any size (the hmatrix package): arithmetic that stretches numbers, rows, and columns; slices such as `m[1:, [0, 2]]`; `a <\> b`, `linearSolve`, `inv`, `det`, `pinv`; `eig`, `eigSH`, `geig`, `svd`, `qr`, `chol`, `schur`, `hess`, `lu`; `expm`, `sqrtm`, `matFunc`; norms, null spaces, convolutions, sparse matrices with `cgSolve`, and `disp`. It needs nothing but Python, and exact numbers (`Fraction`s, `Mod`s) stay exact |
| `prelude.Numeric.LinearAlgebra.Backprop` | Gradients through vectors and matrices (the hmatrix-backprop package): `gradBP(loss, layer)`, where `loss` has products such as `layer.weights @ x`, norms, inverses, decompositions, … |
| `prelude.Numeric.SpecFunctions`, `.RootFinding`, `.Series`, `.Sum`, `.Polynomial`, `.MathFunctions.Comparison` | The math-functions package: gamma and beta functions and their inverses, `ridders`, `newtonRaphson`, sums that keep what rounding loses, … |
| `prelude.System.Random.MWC` (`.Distributions`, `.CondensedTable`) | A fast mutable generator with the same numbers as Haskell's (the mwc-random package), and `normal`, `gamma`, `binomial`, `poisson`, `uniformShuffle`, … |
| `prelude.Numeric.Natural` | `Natural`, an int subclass whose arithmetic raises `Underflow` instead of going negative, and `minusNaturalMaybe` |
| `prelude.Numeric` | `showHex`, `showFFloat`, `showEFloat`, `readHex`, `floatToDigits`, … (formatting exactly as GHC does) |

Every function has a docstring with its Haskell type signature; use `help(...)`.

## Naming

Haskell operators and names that collide with Python keywords are renamed:

| Haskell | coconut-prelude | Coconut operator |
| --- | --- | --- |
| `($)`, `($!)` | `apply`, `cbv` | `$$`, `$!` |
| `(.)` | `dot` | (use Coconut's `..`) |
| `(<$>)`, `(<$)`, `($>)`, `(<&>)` | `fmap`, `fmapConst`, `fmapConstFlipped`, `fmapFlipped` | `<$>`, `<$`, `$>`, `<&>` |
| `(<*>)`, `(*>)`, `(<*)`, `(<**>)` | `ap`, `seqAr`, `seqAl`, `apFlipped` | `<*>`, `*>`, `<*`, `<**>` |
| `(>>=)`, `(>>)`, `(=<<)` | `bind`, `seqM`, `bindFrom` | `>>>=`, `>>>`, `=<<<` |
| `(>=>)`, `(<=<)` | `kleisli`, `kleisliFrom` | `>=>`, `<=<` |
| `(<>)`, `(<\|>)` | `mappend`, `alt` | `<>`, `<\|>` |
| `(:)`, `(++)`, `(!!)` | `cons`, `chain`, `at` | `++`, `!!` |
| `(!)`, `(!?)` (for lists, Maps, arrays, Seqs, and Vectors) | `index`, `atMaybe` | `!`, `!?` |
| `(^)`, `(^^)`, `(%)` | `power`, `fracPower`, `over` | `^^`, `%%` |
| `(\\)` | `difference` | |
| `not`, `and`, `or`, `return`, `break`, `pass`, `for` | `not_`, `and_`, `or_`, `return_`, `break_`, `pass_`, `forA` | |
| `foldl'`, `scanl'`, `iterate'` | `foldl_`, `scanl_`, `iterate_` | |
| `bool` (Data.Bool) | `bool_` | |
| `(:+)` (Data.Complex) | `mkComplex` | |

Operators are imported by name in Coconut, e.g. `from prelude import operator <$>` (one to an import line, until `coconut-develop` 3.4.0.post0.dev5).

## Haskell semantics in Python

- **Currying:** functions take all their arguments at once (`fmap(f, xs)`), as is idiomatic in Python. Use Coconut's partial application (`fmap$(f)`), `curried(f)`, or `of(f, *args)` for curried use. Applicative style (`pure(f) <*> x <*> y`) needs a curried `f`: `pure(curried((+))) <*> Just(1) <*> Just(2)`, or just use `liftA2((+), x, y)`.
- **Laziness:** functions that return lists in Haskell return lazy iterators when that matters (`map`, `filter`, `iterate`, `concatMap`, `catMaybes`, …) and concrete lists or strings otherwise. Functions on `str`s return `str`s (e.g. `filter(isUpper, "aBc") == "B"`).
- **Return-type polymorphism:** `pure(x)`, `fail(msg)`, `mempty`, and `empty` resolve their type from context. To pin one down explicitly, use `asTypeOf`: `pure(1) `asTypeOf` [0] == [1]`.
- **Type applications:** where Haskell finds what to decode, read, or generate from the type of the result, the type is passed, as with `@Type`: `decode(Person, s)`, or `type` and any type in Coconut's syntax: `decode(type Person[], s)`, `read("[1,2]", type float[])`, `coerce(type int -> Sum[int], f)`. Pyright knows what type the result has.
- **Strings** are `str`s and `Char`s are one-character `str`s.
- **Coconut built-ins are Haskell instances too:** Coconut's `Expected` (which `safe_call` returns) is a Monad (`Data.Either.fromExpected`/`toExpected` convert it), Coconut's lazy `map`/`iterate`/`scan`/`unfold` objects are lazy lists, and `frozendict`s are `Data.Map`s. Where Coconut has a built-in for something Haskell does, the prelude uses it; see [docs/haskell-in-coconut.md](docs/haskell-in-coconut.md) for what maps onto what, and for what Coconut makes hard.
- **`undefined`** raises an `ErrorCall` when it's used, and `error(msg)` raises `ErrorCall(msg)` immediately.
- **Numbers:** `int` is `Integer` (bounded `Int` operations assume 64 bits), `float` is `Double`, `Fraction` is `Rational`, and `complex` is `Complex Double`. Numbers have no default Monoid instance (as in Haskell); use `Sum`, `Product`, etc.

## Writing instances

Give your types the dunder methods for the type classes they belong to:

| Class | Methods |
| --- | --- |
| Functor | `__fmap__(self, func)` |
| Applicative | `__pure__(x)` (static), optionally `__ap__(self, other)` |
| Monad | `__bind__(self, func)`, or `__join__(self)` |
| MonadFail | `__fail__(msg)` (static) |
| MonadError | `__throwError__(err)` (static), `__catchError__(self, handler)` |
| MonadState / MonadReader / MonadWriter | `__state__(func)` / `__reader__(func)`, `__local__(self, func)` / `__writer__(aw)`, `__listen__(self)`, `__pass__(self)` (the statics are lifted with `__lift__` when missing) |
| Semigroup / Monoid | `__mappend__(self, other)` / `__mempty__()` (static) |
| Alternative | `__empty__()` (static), `__alt__(self, other)` |
| Foldable | `__toList__(self)` (defaults to `__iter__`) |
| Traversable | `__traverse__(self, func)` |
| Show | `__show__(self)` or `__showsPrec__(self, d)` |
| Enum / Bounded | `__fromEnum__`, `__toEnum__`, `__succ__`, `__pred__` / `__minBound__`, `__maxBound__` |
| Arbitrary (QuickCheck) | `__arbitrary__(*type_args)` (classmethod, returning a `Gen`), `__shrink__(self, *type_args)`; `data` types without them are generated from their field annotations |
| ToJSON / FromJSON (Aeson) | `__toJSON__(self)` (returning a `Value`) / `__parseJSON__(v, *type_args)` (static, returning an `Either`) |
| Random | `__random__(g)` / `__randomR__(bounds, g)` (static, returning `(value, next_gen)`) |
| Pretty | `__pretty__(self)` (returning a `Doc`) |
| NFData | `__force__(self)` or `__rnf__(self)` |

For example:

```coconut
@deriving(Ord, Read)  # Eq and Show come for free
union Tree[A]:
    data Leaf()
    data Node(left: Tree[A], value: A, right: Tree[A])
    with:
        def __fmap__(self, func) = match self:
            case Node(l, x, r) = Node(fmap(func, l), func(x), fmap(func, r))
            case _ = self

        def __toList__(self) = match self:
            case Node(l, x, r) = toList(l) :: (x,) :: toList(r)
            case _ = ()

t = Node(Leaf(), 1, Node(Leaf(), 2, Leaf()))
assert sum(fmap((.*10), t)) == 30
assert show(t) == "Node Leaf 1 (Node Leaf 2 Leaf)"
assert read(show(t)) == t
```

If your type is a monad, make `Monadic[A]` one of its base classes (`union Parser[A] from Monadic[A]:`), so that it can be awaited in a `do` block. If it's a wrapper around another monad, `MonadNewtype` gives it everything that the other one can do, as `deriving (Functor, Applicative, Monad, MonadIO, MonadReader Env)` does in Haskell:

```coconut
from prelude.Control.Monad.Newtype import MonadNewtype

data App[A](unApp: ReaderT[Env, IO, A]) from MonadNewtype[A]

@do
async def greet(name: str) -> App[Unit]:
    env = await ask
    return liftIO(putStrLn(env.greeting + ", " + name))
```

For a type that's defined somewhere else, declare an instance, which holds the same methods. It covers the type's subclasses too, and works for types written in C and for unions. Making it a subclass of the type (where Python allows that) isn't required, but tells pyright what `self` is:

```coconut
@instance(Decimal)
class DecimalMonoid(Decimal):
    @staticmethod
    def __mempty__() -> Decimal = Decimal(0)

    def __mappend__(self, other: Decimal) -> Decimal = self + other
```

For a type class of your own, write each of its methods as an `@overloaded` function, whose body is the default implementation (or `noInstance("Shape", x)`, if there isn't one). `describe` then calls the `__describe__` method of its first argument, from its type or from an `@instance`.

`@deriving(...)`, above a `data` type or a `union`, takes any of `Eq`, `Ord`, `Show`, `Read`, `Enum`, `Bounded`, `Functor`, `Foldable`, and `Traversable`, which come from the Prelude. The last three go by the fields' types, so the `Tree` above didn't have to define its methods:

```coconut
@deriving(Ord, Read, Functor, Foldable, Traversable)
union Tree[A]:
    data Leaf()
    data Node(left: Tree[A], value: A, right: Tree[A])
```

For a type that's already defined, call it: `deriving(Ord)(TheirType)`. To make a type class of your own derivable, decorate a function that adds the class's methods to a type with `@derivable(TheClass)`.

Single-field wrappers can subclass `prelude.base.newtype.Newtype` to get the identity Functor/Monad/Traversable instances and Haskell record syntax in `show`/`read`.

## Development

All source is Coconut in `prelude-source/`. `prelude/` holds the compiled Python and is generated by the build, so never edit it by hand.

```
make setup    # install coconut-develop, pyright, and pytest
make build    # compile and type-check with pyright
make test     # build, then run the tests in prelude-source/tests
make format   # format the Coconut source
make watch    # recompile on changes
```

## Changes in 0.89.0

- New: `Distribution` (**Cabal-syntax**): `.cabal` files as data types, read, written, and decided for a system and a compiler. All of the 944 files from Hackage and Cabal's own tests that can be read are the same after they're written and read again, and what's read, printed, and complained about is what Haskell gives for Cabal's examples.
- A new example, `examples/bounds.coco`: which dependencies of a package don't allow the newest versions, and the package with bounds that do.

## Changes in 0.88.0

- New: `System.Posix` (**unix**): processes, signals, files, descriptors, terminals, users, semaphores, shared memory, and C libraries, as GHC has them, with the package's own tests.
- A new example, `examples/shell.coco`: a small Unix shell, with pipelines, redirections, and variables.

## Changes in 0.87.0

- New: `Language.JavaScript` (**language-javascript**): a parser, a printer that puts back exactly what was there, and a minifier. What the minifier makes of libraries such as jQuery means the same as before, which Terser was asked about; Haskell's changes what a few programs do.
- New: `Language.Python` (**language-python**): parsers of Python 2 and 3, and a printer, which are compared with Python's own `ast` on its standard library.
- A new example, `examples/transpile.coco`: simple Python functions as JavaScript, for a web page.

## Changes in 0.86.0

- New: `Data.Geometry` and `Algorithms.Geometry` (**hgeometry**, with **hgeometry-combinatorial**): points, lines, polygons, and other shapes, and what to do with them, from convex hulls to shortest paths inside a polygon. Everything is exact if the coordinates are, and the algorithms agree with simple versions of themselves on thousands of random shapes, also if many points are on one line.
- It can also do a few things that Haskell's package leaves undefined or doesn't have: linear programs without a limit, `cutSegments` and `fromCrossingSegments` for line segments that cross or overlap, Bézier curves that are approximated to a distance that's certain, and triangulations of polygons with holes.
- A new example, `examples/gallery.coco`: corners from which guards see all of an art gallery, with a drawing of what each of them sees.

## Changes in 0.85.0

- New: `Language.Copilot` and `Copilot` (**copilot**, with **copilot-core**, **-language**, **-interpreter**, **-prettyprinter**, **-libraries**, and **-c99**): streams that monitor something, which are tried out in Python and compiled to C. Random specifications are compiled and compared with the interpreter in the tests. Unlike in Haskell, C only calculates what the branch that it takes needs, so it doesn't divide by zero or read past an array where the interpreter wouldn't.
- `Copilot.Theorem` (instead of **copilot-theorem**) proves properties by k-induction, with a solver that's part of the prelude, and says what the variables are when one isn't true.
- `Language.C99.Simple` (**language-c99-simple**): C's syntax as data types, and a printer.
- A new example, `examples/heater.coco`: a heater's monitor, which is simulated, proved, and compiled.
- New: `Data.Massiv` (**massiv**): arrays that are functions until they're computed, which the package's documentation's examples were compared with.
- New: `Data.Text.Normalize` (**unicode-transforms**).
- New: `Data.SBV` (**sbv**): proofs, solutions, and the best solutions of problems about symbolic values. Haskell's package needs Z3 or another solver; here, one is part of the prelude, which agreed with Z3 on thousands of random problems. Z3 is only needed for strings, lists, sets, and floating point numbers.
- Another new example, `examples/rota.coco`: who works when in a café, with as few unwanted shifts as possible, or which rules contradict each other.

## Changes in 0.84.0

- New: `DataFrame` (**dataframe**): tables with named columns, for looking at data. Columns are derived, filtered, and aggregated by expressions, which print as the code that makes them; joins, windows over groups, and samples; CSV and JSON files, whose columns' types are found from what's in them; and charts of it all in the terminal.
- New: `Servant.Multipart` (**servant-multipart**, **servant-multipart-client**) and `Servant.API.WebSocket` (**servant-websockets**): forms with files, and WebSockets, in Servant's APIs. Endpoints of your own can answer a request in any way, by an `__answer__` method.
- New: `Network.JSONRPC` (**json-rpc**): JSON-RPC over TCP, or any other way to send bytes, with requests from types, and both ends able to ask and answer.
- New: `Granite` (**granite**): charts in the terminal or as SVG, whose output is the same as in Haskell.
- New: `Language.Haskell.Exts` (**haskell-src-exts**): a parser of Haskell, a pretty printer, and one that puts back exactly what was there. All of them are tested on Haskell's own 227 files; its grammar runs on `Text.Happy`.
- A new example, `examples/orders.coco`: what a shop sells, from a CSV file of its orders, as tables and a chart in the terminal.
- And `examples/translate.coco`, which translates Haskell's functions and data types to Coconut.
- `Text.Happy` can say which of its starts are `partial`, tell kinds of tokens apart with a function (`kinds`), and run monadic rules after an error.
- Every `__all__` is now written in a way that pyright can read, so it finds names that a module doesn't export.

## Changes in 0.83.0

- New: `Language.LSP` (**lsp**, **lsp-types**): language servers. The types and methods come from the protocol's own description of itself, and the server keeps the editor's documents, settings, and capabilities, over stdin and stdout, pipes, or WebSockets.
- New: `Language.LSP.Test` (**lsp-test**): tests of language servers, as scripts that do what an editor does.
- A new example, `examples/editor.coco`: a server for the example language, with errors, values, completion, and definitions in your editor.
- Closing the pipes of a process that has ended, as `withCreateProcess` does, isn't an error any more if there was something left to write to it.

## Changes in 0.82.0

- New: `Hasql` (**hasql**, **hasql-transaction**, **hasql-pool**, **hasql-notifications**, **hasql-th**, **hasql-interpolate**, **hasql-dynamic-statements**, **hasql-implicits**): PostgreSQL with statements that have encoders of their parameters and decoders of their results, checked against the types that the server says they have. Pipelines send thousands of statements at once; transactions are tried again after conflicts; and errors say which statement failed, with its parameters. `TH` takes the types from the SQL itself, and `Interpolate` from the type of the result.
- New: `PostgreSQL.Binary` (**postgresql-binary**): the binary format of PostgreSQL's types.
- New: `Graphics.Vega.VegaLite` (**hvega**): charts as values, which Vega-Lite draws in a browser. Haskell's own examples give the same JSON.
- New: `Text.URI` (**modern-uri**): URIs whose parts have types that only allow what can be there, with lenses, and errors that say what was expected.
- `Test.QuickCheck.choose` takes the bounds of anything that `System.Random` has an instance for, such as characters, as in Haskell.

## Changes in 0.81.0

- New: `Network.HTTP2` (**http2**, **http2-tls**), with `Network.HPACK`, `Network.HTTP.Semantics` (**http-semantics**), and `Network.Control` (**network-control**): HTTP/2 in Coconut alone, for clients and servers. Its compression of headers has been checked with what eleven other implementations wrote.
- `Network.Wai.Handler.Warp` speaks HTTP/2 too, over TLS (with `WarpTLS`) or when a client starts with it, so that any WAI application can use server push, trailers, and early hints.
- New: `Network.GRPC` (**grapesy**, **grpc-spec**): gRPC clients and servers, with every kind of streaming, deadlines, cancellation, metadata, and compression. It has been tested with Google's implementation at the other end, both ways around. `Proto3.Suite.DotProto.Generate` makes values for the procedures of a `.proto` file's services.
- A new example, `examples/auction.coco`: an auction over gRPC, whose bids can be watched as they're made.
- `stateTVar` is faster.
- Fixed: until Python 3.12, a thread that an exception was thrown to (by `killThread` or `timeout`) just as it was starting another thread could wait for that one forever.

## Changes in 0.80.0

- New: `Text.LaTeX` (**HaTeX**): documents in LaTeX, from functions whose results can't be wrong syntactically, or from `@do` blocks of a `LaTeXT`, which can have the effects of another monad too. `Packages` has what 25 of LaTeX's own packages add, among them `AMSMath`, `Beamer`, `Hyperref`, `TikZ`, and `BibLaTeX`, which can look up papers by their DOIs as they're cited. `Base.Parser` reads LaTeX, and `Base.Warnings` checks it.
- New: `Text.BibTeX` (**bibtex**): reads and writes files of references.
- New: `System.Console.Concurrent`, `System.Console.Regions`, and `System.Process.Concurrent` (**concurrent-output**): output from several threads and processes that isn't mixed up, and regions at the bottom of a terminal, for showing how each of several things is getting on. Lines are as wide as the terminal shows them, also with wide characters.
- New: `Numeric.LinearAlgebra.Backprop` (**hmatrix-backprop**): gradients through matrices, for learning. A variable's `@` is the product of matrices and vectors. The gradients by symmetric matrices are right here, which `chol`'s, `eigensystem`'s eigenvectors', and `cov`'s aren't in Haskell.
- New: `Autodocodec` (**autodocodec**, **autodocodec-schema**, **autodocodec-yaml**, and **autodocodec-openapi3**): a codec for a type says how it's written as JSON, how it's read, and what there is to know about it, all at once. `@deriving(Autodocodec)` gives a type its `Data.Aeson` and `Data.OpenApi` instances from that; `Autodocodec.Schema` has JSON schemas, and `Autodocodec.Yaml` reads files and documents them.
- New: `Text.Colour` (**safe-coloured-text**, with its terminfo, layout, and parsing packages): coloured text, tables of it, and parsing it.
- New: `Text.Ginger` (**ginger**): templates in the language of Jinja2, for HTML or anything else, with variables and functions that can be actions of your monad. It has been checked with all of the examples in Haskell's tests, also after optimizing them.
- A `str` can be added to anything that Haskell's `OverloadedStrings` makes strings into, as in `"5% " <> textbf("more")`, if its type has a static `__fromString__` method.
- Fixed: `mempty` inside of a `Prettyprinter` document.
- Fixed: a `Writer` with about a thousand actions one after another, inside a `StateT`, an `ExceptT`, or a `@do` block, overflowed the stack. Any number of them is fine now, and joining long outputs takes much less time.
- `make build` runs pyright again if pyright itself crashed.

## Changes in 0.79.0

- New: `Data.MonoTraversable`, `Data.Sequences`, `Data.NonNull`, and `Data.Containers` (**mono-traversable**): functions for any kind of sequence, such as `bytes`, whose results are the same kind, containers that can't be empty, and any kind of map or set.
- New: `Text.Trifecta` (**trifecta**, with what it takes from **parsers**): parsers whose errors show the line that they're about, and that can show any part of a text later.
- New: what **diagrams-contrib** adds to `Diagrams`: layouts of trees, grids, packed circles, and from equations (`TwoD.Layout`), `TwoD.Path.Turtle`, `TwoD.Path.LSystem`, `TwoD.Path.IteratedSubset`, `TwoD.Path.Metafont`, `TwoD.Path.Boolean`, `TwoD.Path.IntersectionExtras`, `TwoD.Tilings`, `TwoD.Apollonian`, `TwoD.Factorization`, `TwoD.Sunburst`, `TwoD.Grid`, `Layout.Wrap`, `Anchors`, `Color.XKCD`, and more. `Tilings`' octagons and the turtle's `towards` have bugs fixed that they have in Haskell.
- New: `Numeric.LinearAlgebra` (**hmatrix**): vectors and matrices of any size, systems of equations, eigenvalues, singular values, the other decompositions that Haskell gets from LAPACK, and functions of matrices, in Python alone.
- New: `Physics.ForceLayout` (**force-layout**), `Optimisation.CirclePacking` (**circle-packing**), and `Math.MFSolve` (**mfsolve**), which those are made with.
- Fixed: an error in a parser from `Text.Parsec.Expr` says what an expression can start with, rather than "expecting operator".
- Fixed: `Data.List.unsnoc` of a `str` gives a `str` and a character.

## Changes in 0.78.0

- New: `Text.Alex` and `Text.Happy` (**alex** and **happy**): lexers and parsers from the same rules that Haskell's tools read. Where those write modules, here `lexer` and `happy` are functions that give one. Happy's attribute grammars aren't there.
- New: `Test.LeanCheck` (**leancheck**, with **tasty-leancheck** and **hspec-leancheck**), and what's made from it: `Data.Express` (**express**), `Test.Speculate` (**speculate**), which finds the laws that functions obey, `Test.Extrapolate` (**extrapolate**), which generalizes counterexamples, and `Test.FitSpec` (**fitspec**), which looks for what properties leave out. They're compared with the output that Haskell's packages record for their own examples. Speculate is told the types of constants that Python doesn't know, and doesn't find laws that only hold for a lazy language.
- A new example, `examples/logo.coco`: turtle graphics as SVG files, whose language is read by Alex and Happy.
- `typeRep` has the types of unions, such as `typeRep(:type (int | str))`.

## Changes in 0.77.0

- New: `Pipes.Parse` (**pipes-parse**), `.Group` (**pipes-group**), `.Safe` (**pipes-safe**), `.Concurrent` (**pipes-concurrency**), `.Text` (**pipes-text**), `.ByteString` (**pipes-bytestring**), `.Attoparsec` (**pipes-attoparsec**), and `.Extras` (**pipes-extras**): what goes with `Pipes`, for reading files and sockets in constant memory. `Pipes.Parse`'s lenses give the beginning of a producer, for `zoom`, and `Pipes.Group`'s give all of its groups, for `over`.
- New: `Data.MonadicStreamFunction` and `Control.Monad.Trans.MSF` (**dunai**): stream functions in any monad, with `@MSF.proc` for arrow notation. They can end, in an `ExceptT` or a `MaybeT`, and `@do` blocks of `MSFExcept` say what comes next.
- New: `Data.Morpheus` (**morpheus-graphql**, with its **-core**, **-app**, **-server**, **-subscriptions**, and **-client**): GraphQL. An API's schema comes from its data types, and each field is a value, a function of its arguments, or an action, which only runs when it's asked for. Types can also find their own values, a few at once (`Data.Morpheus.NamedResolvers`), and APIs can be joined with `<>`. Where Haskell makes types from a schema as it's compiled, `Data.Morpheus.Document` and `Data.Morpheus.Client.Generate` write modules, which pyright can check your code with. Haskell's own examples get the same answers.
- New: `Data.Versions` (**versions**): reads, compares, and changes version numbers, semantic or not.
- New: `Control.Arrow.Util`, and `hGetChunk` in `Data.Text.IO`.
- `foldM` and `foldlM` don't need the stack in `Maybe`, `Either`, and `Identity`, so lists there can be of any length.
- Aeson says what's wrong with a value inside an `A?`, rather than that no alternative matched.
- An exception in a connection to `testWithApplication`'s server that comes after the test is over isn't thrown any more.
- Fixed: Aeson, `Data.Csv`, `Data.Default`, `Web.FormUrlEncoded`, and OpenAPI ignored the default values of fields in types that the stable Coconut 3.4.0 compiled.
- Compiled with coconut-develop 3.4.0.post0.dev141: types such as `Parsec[A]`, `Logic[A]`, and `Graph[A]`, whose constructors hold more of the same type, are covariant too.

## Changes in 0.76.0

- New: `Yesod` (**yesod**, **yesod-core**, **yesod-form**, **yesod-persistent**, **yesod-static**, **yesod-auth**): web sites whose routes are a union's constructors. Where Haskell makes code from a list of routes, `@mkYesodData(...)` and `@mkYesodDispatch(...)` decorate the two types, and a route without a handler is an error as soon as the site starts. A path's dynamic pieces are named after the constructor's fields (`/people/#key PersonR GET`), whose types say how to read them. Sites are data types with `Yesod` as a base class, whose methods such as `__isAuthorized__` and `__defaultLayout__` have defaults. `Yesod.Auth` has logging in with an email address and a password, and plugins for other ways, but not those for Google's, BrowserID's, and other companies' accounts.
- New: `Yesod.Test` (**yesod-test**): tests that visit a site, by routes, CSS selectors, and the labels of a form's fields.
- New: `Crypto.Cipher.AES`, `.ChaCha`, and `.ChaChaPoly1305`, with `Crypto.MAC.CMAC` and `.Poly1305` and `Crypto.Data.Padding` (**crypton**), and `Crypto.Skein` (**skein**), checked against the standards' examples. They're written in Python, and work on many blocks at a time. As with the other ciphers here, how long they take can depend on the key, so they aren't for a program whose time others can measure closely.
- New: `Web.ClientSession` (**clientsession**) and `Web.PathPieces` (**path-pieces**).
- New: `Text.HTML.SanitizeXSS` (**xss-sanitize**), `Text.CSS` (**css-text**), and `Text.Email.Validate` (**email-validate**). The first is stricter than Haskell's about `url`s in styles.
- `read` and `readMaybe` read times (`Day`, `TimeOfDay`, `LocalTime`, `ZonedTime`, `UTCTime`, `DiffTime`, …), and types that say how they're read themselves now also work inside of tuples, lists, dicts, unions, and other types' fields.
- XML elements and documents can be put into pages of `Text.Blaze` and `Text.Hamlet`.
- Templates can call functions without arguments (`f()`) and have `!=`.
- Fixed: `Text.HTML.DOM` put an element's attributes in reverse, and the last of two with the same name won, where browsers take the first.
- Fixed: `Network.Wai.Parse.parseHttpAccept` left out types' parameters (`text/html;level=1`), and any digits of a quality after the third.
- A new example, `examples/shelf.coco`: a reading group's site, with accounts, where people suggest books and vote for them.

## Changes in 0.75.0

- New: `Text.Hamlet`, `Text.Lucius`, `Text.Cassius`, `Text.Julius`, `Text.Shakespeare.Text`, and `Text.Shakespeare.I18N` (**shakespeare**): the templates of Yesod. Haskell compiles a template with the code around it; here it's a string that's given its names, `hamlet("<p>Hello, #{name}", name="Ann")` or `hamlet(template, locals(), globals())`, and the expressions in it are still Haskell's, with currying, `$`, operators, and patterns. Those that end in `File` and `FileReload` read files. In Haskell, a template that's read again each time puts mixins' blocks in another order than one that's compiled; here they're the same.
- New: `Text.Blaze` (**blaze-markup** and **blaze-html**): HTML from functions, for HTML 5, HTML 4, and XHTML. Hamlet's templates give it, so the two can be mixed.
- A new example, `examples/recipes.coco`: a book of recipes on the web, made from templates.

## Changes in 0.74.0

- New: `Data.RTree` (**data-r-tree**): a map from rectangles, which quickly finds those that touch another, are inside of it, or are around it. `fromList` packs them all at once, which is faster than inserting each. Haskell's loses entries if two of its nodes have the same box, can have a key twice after `insert`, and prefers the wrong side in some `union`s; this doesn't.
- New: `Data.Histogram` (**histogram-fill**): bins of ints, floats, enumerations, and pairs, or as large as you say; builders, which choose, change, and join what's counted; and slices, projections, and text that can be read again. In Haskell's, `binIntN` and the conversion of `BinI` to `BinInt` give bins of the wrong size, a `MaybeBin` counts values below its bins as `Nothing`, `rebin` fails for more bins than there are, and `BinPermute` for a value that's in no bin; these don't.
- A type whose text depends on its arguments can define `__readsAs__(*args)`, and `read(s, Histogram[BinD, int])` uses it.

## Changes in 0.73.0

- New: `Graphics.Gloss` (**gloss**): a program that draws is a function to a `Picture`, and `display`, `animate`, `simulate`, or `play` is all it needs besides. Haskell's opens a window with OpenGL; here the window is a page that the program serves and opens in a browser, so there's nothing to install. Everything else is the same: panning and zooming, which keys do that, `Controller`, and the events that `play` gets. An arc always goes counter-clockwise from one angle to the other, also past 0, and a picture's color is `Colored`, since `Color` is the type of colors.
- New: `Graphics.Gloss.Export` (**gloss-export**) writes pictures as PNG, BMP, TGA, or TIFF files and animations as GIFs, without any window. `Graphics.Gloss.Juicy` (**gloss-juicy**) reads images, and `Graphics.Gloss.Data.QuadTree` and `Graphics.Gloss.Algorithms.RayCast` are from **gloss-algorithms**.
- New: `Data.Generic.HKD` (**higgledy**): `HKD(User)` makes a type like `User` whose fields wear a functor, with everything that `Data.Functor.Barbie` has for those. `construct` turns a `HKD(User)[Maybe]` into a `Maybe[User]`, and `deconstruct` goes back.
- New: `Money` (**safe-money**): fractions of a currency to calculate with, whole numbers of its units to pay with, and exchange rates, where no conversion loses anything without saying so. It knows the units of 181 currencies, and `defineCurrency` adds others.
- `bmempty` uses the functor's own `mempty`, so a record of `Last`s starts out empty.
- More types are covariant for Pyright: a `Seq[int]` can be used as a `Seq[int | str]`, and so can an `Either`'s, `NonEmpty`'s, `Tree`'s, `Validation`'s, `Heap`'s, `DList`'s, `SCC`'s, and dozens of others' (unions whose constructors hold the union itself, such as `Parsec`, aren't yet). `+`, `<|>`, and `bind` on them join types: binding an `Either[str, int]` to a function that gives an `Either[int, int]` is an `Either[str | int, int]`. For that, the fields and results that are always lists, such as a `NonEmpty`'s `tail` and a tree's `subForest`, are typed as sequences; write `list(...)` to have one that can be changed.
- Fixed: a type's static class methods weren't found on the type with arguments if it was compiled for Python 3.12 or newer, so that `read(s, AddrRange[IPv4])` was `no parse`. Instances declared with `@instance(list)` now also apply to `list[int]`.
- Fixed: on Windows, an absolute path in a Dhall import lost the separator after its drive, and so depended on that drive's current directory.
- A new example, `examples/snake.coco`: the game, which can also play by itself and make a GIF of that.

## Changes in 0.72.0

- New: `Test.Falsify`, with `Test.Tasty.Falsify` and `Data.Falsify` (**falsify**): property testing in which generators shrink by themselves, whatever they depend on. In Hedgehog, once a list is being shrunk, the number that its length came from can't be any more; here it can. It makes the same values from the same samples as Haskell's. `genDefault(Std(), tp)` makes a generator from a type, and `Test.Falsify.Interactive` finds a counterexample without a framework.
- Fixed: a time in a JSON web token that had a fraction of a second came back a few picoseconds away from what it was.
- Fixed: `Test.StateMachine` failed when it drew a counterexample where stdout's encoding doesn't have its lines, as when it's redirected on Windows. Now they're `?`s there, as in the other packages' reports.

## Changes in 0.71.0

- New: `Text.Pandoc` (**pandoc-types**): the documents that Pandoc converts between most formats, with its JSON and its native format. `Text.Pandoc.Builder` makes them, from text that can be added up with `+`; `walk` and `query` change or collect everything of one type in them, which is an argument: `walk(Inline, shout, page)`, or `type Inline[]` for whole runs of text. `Text.Pandoc.JSON` makes filters, which `pandoc --filter` runs.
- New: `Commonmark.Pandoc` (**commonmark-pandoc**): Markdown, with any of the extensions, to those documents.
- New: `Text.DocTemplates` (**doctemplates**), Pandoc's templates, and `Text.DocLayout` (**doclayout**), which lays out what they're filled in with.
- Fixed: `read` took forever on a deeply nested value with constructors whose names several types have (`Space`, `Str`, …), since it tried every combination. Now it keeps what such a name could be until the type decides, which takes linear time.
- New: `Codec.Xlsx` (**xlsx**), which reads and writes spreadsheets. `Codec.Xlsx.Formatted` takes each cell with its own format and makes the workbook's styles from them, `Codec.Xlsx.Lens` has the lenses (`xlsx |> (ixSheet("Sheet1") .. cellValueAt((1, 2))) ?~ CellDouble(42)`), and `Codec.Xlsx.Parser.Stream` and `.Writer.Stream` read and write a row at a time, as an `XlsxM` action and a conduit. Optional fields are `None` if they aren't there, and Haskell's enumerations are strings, such as `Alignment("center")`.
- It differs from Haskell's in a few places where that wrote or read something wrong: pivot tables have their records, comments are shown or hidden at their own cells, rows that only have a height are kept, a drawing at an absolute place can be read, and each slice of a pie has a color.
- New: `Data.Avro` (**avro**): Apache Avro, with containers that are compressed or not. Haskell makes types from schemas, and here it's the other way around: `schemaFor(Person)` is made from a type's annotations, `decodeValue(Person, encodeValue(ada))` is `Right(ada)`, and `T.Any` reads anything as Python's own values. `deconflict` reads what was written with an older or newer schema. `Data.Avro.Deriving` writes the code of types for a schema that you already have. Unlike Haskell's, it has the codecs bzip2 and xz, resolves types that are inside of themselves, uses an enum's default for a symbol that the reader doesn't have, and checks schemas with `validateSchema`.
- New: `Proto3.Suite` and `Proto3.Wire` (**proto3-suite**, **proto3-wire**): Protocol Buffers. `data Person(name: str, id: int32, email: str?, friends: Person[])` is a message as it is, `toLazyByteString` and `fromByteString` write and read it, and `Proto3.Suite.JSONPB` does the same in JSON. A union is an enum or a oneof. `Proto3.Suite.DotProto` reads and writes `.proto` files, and its `Generate` makes types from them. Its bytes, JSON, and `.proto` files are checked against Google's implementation. In JSON, fields are in camel case, as the specification has it, which Haskell's aren't.
- New: `Crypto.JOSE` and `Crypto.JWT` (**jose**): JSON web keys, signatures, and tokens, with secrets, RSA, ECDSA, Ed25519, or Ed448. Keys are records, `asPublicKey(key)` is what others can have, and a set of them, such as a server publishes, can be used wherever one can. All of RFC 7515's examples are tests.
- New: `Crypto.PubKey.ECC`, `.Ed25519`, `.Ed448`, `.Curve25519`, and `.Curve448`, and `Crypto.Error` (**crypton**), checked against OpenSSL and the RFCs' examples. ECDSA's numbers are made from the key and the message as well as at random (RFC 6979), so that a bad generator can't give a key away. They're written in Python, so they take milliseconds, and how long depends a little on the key: they aren't for a program whose time others can measure closely.
- `Data.X509.Memory` reads keys of those kinds too, as `PubKeyEC`, `PrivKeyEd25519`, and so on, where it gave `PubKeyUnknown` or nothing. `Data.X509.certPubKey` gets a certificate's.
- New: `Data.Validity` and `Data.GenValidity` (**validity**, **genvalidity**).
- Types with `T.Annotated` inside of an alias now work wherever a type is a value: in `decode`, `arbitrary`, `coerce`, and the rest.
- A new example, `examples/expenses.coco`: a trip's expenses as a spreadsheet, and who has to pay whom.

## Changes in 0.70.0

- New: `Data.Acid` (**acid-state**): a program's state in ordinary data types, which survives crashes, because every change is written down before `update` returns. A decorator, `@acidEvent`, does what Haskell's `makeAcidic` does with Template Haskell. The files are the same as Haskell's, and so is the protocol of `Data.Acid.Remote`, for using a state from other programs. An `update` whose event can't be written raises the error, where Haskell's would wait forever, and closing a state writes what's still waiting first.
- New: `Data.SafeCopy` (**safecopy**), with the same bytes as Haskell's: a type has a version, and a function from the version before it, so that old data can always be read.
- New: `Data.MessagePack` (**msgpack**), and conversions of data types to it and back.
- New: `System.FileLock` (**filelock**), also on Windows.
- New: `Text.Digestive` (**digestive-functors**), with `.Lucid.Html5` and `.Scotty`: forms in web pages that are described once, for showing them and for checking what's sent. `record(User, name=text(), age=stringRead(int, "Not a number"))` makes one from a data type, which isn't in Haskell, and `name ~> form` is Haskell's `name .: form`. What someone wrote in an `inputTextArea` is escaped, which it isn't in Haskell, a file in a `listOf` is noticed, and names of choices can have dots.
- New: `Data.KdMap` and `Data.KdTree` (**kdt**), which find the nearest points. They stay balanced if many points are at the same place, and `inRadius` doesn't miss points that are exactly as far away as they may be, as Haskell's sometimes does.
- Fixed: `bracket`, `bracketOnError`, `withMVar`, `modifyMVar`, `withResource`, `Data.Acquire`'s `with_`, and others didn't clean up if the function they were given raised an exception itself, rather than the action that it returned: `withMVar(m, x => print(1 // x))` left `m` empty if `x` was 0. In Haskell there's no difference between the two.
- A new example, `examples/guestbook.coco`: a guestbook in a browser, with a form, that keeps its data itself.
- A `MonadNewtype` can have more fields after the monad, if they have defaults.
- `get`, `put`, `ask`, `tell`, and the like from the class modules can now end a typed `do` block without an error from pyright.

## Changes in 0.69.0

- New: `Network.DNS` (**dns**), a client of the Domain Name System: `makeResolvSeed(defaultResolvConf)` finds the system's servers (also on Windows), and `withResolver(seed, lookupA$(?, "example.com"))` asks them, over UDP, and over TCP if the answer doesn't fit. A resolver can keep the answers for as long as they say. `encode` and `decode` are for whole messages, for servers too. A `Domain` is a `str`, written as in a zone's file, and `lookupRDNS` also takes IPv6 addresses.
- New: `Data.IP` and `Data.IP.RouteTable` (**iproute**): addresses, ranges, and tables that find the longest range that an address is in. Haskell's `>:>` is `>.>`, since an operator here can't contain a colon.
- New: `Data.TDigest`, `.Vector`, `.NonEmpty`, and `.Postprocess` (**tdigest**): the quantiles of a lot of numbers from a small digest of them, which can be made in parts. How much a digest keeps, which is part of its type in Haskell, is the first argument.
- `catch`, `handle`, and the like now run their handlers with asynchronous exceptions masked, as GHC does, so that a handler which cleans up can't be cut off by a second one. A handler can still be interrupted where it waits, and `handler(e)`'s own `catch`es work as before.
- `read` works at a union of types that each say how they're read, such as `read("::1", type IP)`.

## Changes in 0.68.0

- New: `Control.Distributed.Process.ManagedProcess` (**distributed-process-client-server**), `.Supervisor` (**distributed-process-supervisor**), `.Extras` (**-extras**), and `.Async` (**-async**), which are to Cloud Haskell what OTP is to Erlang: servers that are described by a handler for each type of message, and supervisors that start processes again when they end. A handler's type comes first, `handleCall(Add, (state, add) => …)`, as does the one of a reply, `call(int, server, Add(1))`. If a server replies with something else, that's an error here, where in Haskell the caller waits forever. The two kinds of servers, with priorities and without, run in the same loop, so that `evalAfter`, external messages, and a `shutdownHandler` after a crash are the same for both. A supervisor's children can leave out most of their `ChildSpec`, count as failed if they're asked to exit for an `ExitOther`, and stay stopped if they're stopped while they wait to be restarted.
- New: `Apecs` (**apecs**), an entity-component system. Haskell goes by the types of a system's function; here a query's type comes first, and a result is written where its own type belongs. A world is made from a list of components, `makeWorld("World", [Position, Velocity])`, with nothing to generate, and a component's tag is its type. A store's methods act when they're called instead of being actions, so that systems go through many entities quickly. `UCache`, `SCache`, and `Experimental.Reload` are left out.
- New: `Numeric.Probability` (**probability**): distributions that are a monad, with exact results.
- New: `Control.Concurrent.Async.Pool` (**async-pool**). Canceling a task that hasn't started gives the exception to whoever waits for it, and leaving a group cancels only its own tasks, where Haskell's leaves the one waiting forever and cancels the whole pool's.
- Fixed: on macOS, `Control.Distributed.Process.Backend.SimpleLocalnet` could only have one node on each machine.
- Fixed: when two asynchronous exceptions were thrown to a thread at about the same time, only one of them arrived. If a thread handled one that asked it to stop, a `killThread` could be lost. Now each arrives in turn, the second once the first's handler is done, as in GHC.
- Fixed: a masked thread that already had what it waited for, such as an `MVar`'s value, could still be interrupted there by an exception that was thrown afterwards.
- Fixed: an exception thrown to a thread while `catch` looked up what type its handler is for could be lost.
- Fixed: a process that `Control.Distributed.Process`'s `spawn` started could end without having done anything if the one that spawned it ended right away.
- Fixed: `waitAny` and `waitAnyCatch` gave the last of the `Async`s along with the result, whichever one it was from.
- Fixed: with more than one scribe, all of `Katip`'s messages went to the last one.
- A new example, `examples/theater.coco`: a box office and a printer that breaks down, with a supervisor that repairs it.
- `Control.Monad.Catch`'s `catch`, and what's made from it, also catches what plain code raises in a `ReaderT`, `StateT`, or a monad made from one before the first action of the monad inside, as Haskell's does.
- `catch`, `handle`, and `Handler` also find the type of exception for a partially applied handler, `catch(action, recover$(log))`, from `recover`'s annotations.
- A `ProcessExitException` says what the reason was.

## Changes in 0.67.0

- New: `Numeric.Backprop` (**backprop**), for gradients of functions of records, lists, vectors, and whatever else holds numbers. Haskell needs lenses, or a record whose fields can each be a variable, to get at a part of one. Here `v.weights[0]` is a variable too, and so is a data type that holds some. Haskell's modules for `Num` and for explicit dictionaries aren't separate ones, since there's nothing to choose between here. Its variables are `Numeric.AD`'s kind of number, so calls can be inside of each other, also with that module's functions.
- New: `Graphics.UI.Threepenny`, `Reactive.Threepenny`, and `Foreign.JavaScript` (**threepenny-gui**): user interfaces in a browser, whose elements and handlers are all here. Elements have attributes that follow behaviors, and there are widgets, timers, canvases, SVG, and dragging and dropping. Haskell's `#`, `#+`, and `#.` are `|>`, `+>`, and `|.`, since a `#` starts a comment, and `laterB(() => b)` stands for a behavior that's defined further down, as `mdo` does. The page has a small `$` of its own instead of jQuery. A page of another website can't connect, which Haskell's allows.
- New: `Control.Distributed.Process` (**distributed-process**, with **distributed-static** and **distributed-process-simplelocalnet**), which is Cloud Haskell, and the `Network.Transport` that it runs on (**network-transport**, `-tcp`, and `-inmemory`). Functions that say which messages to wait for take their types first, `expect(int)`, and `@remotable` above a function does what takes Template Haskell in Haskell. Anything that says what it is can be sent: data types, collections, and what `Data.Binary` knows. Nodes only talk to others of this package, not to Haskell's, and tracing and the management of agents are left out. `spawnMonitor` always finds out how a process ended, which in Haskell it can miss.
- A new example, `examples/counting.coco`: words counted by programs that a master starts, which go on when some of them die.
- A new example, `examples/people.coco`: a list of people to add to, change, and search, in a browser.
- `Codec.CBOR` no longer takes a break that ends nothing for a value.
- `Text.Mustache`'s templates and `Criterion`'s reports are UTF-8 on every system, also on Windows.

## Changes in 0.66.0

- New: `Math.Combinat` (**combinat**), for counting and enumerating partitions, permutations, tableaux, trees, paths, and more, with pictures of them in ASCII. Littlewood-Richardson coefficients are counted a row at a time rather than by listing tableaux. Prime numbers and compact partitions are left out, since `Math.NumberTheory` has the former and a tuple of ints does for the latter, as are free groups, braids, and root systems.
- New: `Ersatz` (**ersatz**), which solves problems that are described by what's true of their solutions, by turning them into Boolean formulas. The prelude has a solver of its own, `cdcl`, so nothing else has to be installed.
- New: `Numeric.Interval` (**intervals**), for arithmetic with intervals.
- New: `Data.Decimal` (**Decimal**) and `Colonnade` (**colonnade**). A table's column gets wider if a header over it doesn't fit, where Haskell's cuts it off.
- New: `Data.Group` (**groups**) and `Data.BEncode` (**bencode**).
- New: `Test.StateMachine` (**quickcheck-state-machine**), for testing things that have a state against a model of it: commands are made at random and run one after another, or by several threads at once, where what they gave has to be explained by doing them in some order. What fails is shrunk, and a race is shown as a picture of the threads. Haskell has a separate set of functions for exactly two threads, which are the same ones here. Commands run in `IO`, and references are found in any data type's fields without declaring anything.
- `Configuration.Dotenv` reads its files as UTF-8 on Windows too.
- A new example, `examples/sudoku.coco`: a solver of sudokus with Ersatz, which also says whether there's another solution.

## Changes in 0.65.0

- New: `Control.Unification` (**unification-fd**), for unifying terms of any structure, with bindings in a map, which can go back in a search, or in references. Its tests infer types with it.
- New: `Data.Time.Zones` (**tz**), for times in places whose offset from UTC changes. It reads the system's database of time zones, and unlike Haskell's, the rule at the end of a file for the times after those listed.
- New: `Data.Aeson.Diff`, `.Patch`, and `.Pointer` (**aeson-diff**), and `Data.Aeson.Encode.Pretty` (**aeson-pretty**). `Data.Aeson`'s `Result` is a monad, and `read` can read a `Value`.
- New: `System.Log.Logger` and its handlers and formatters (**hslogger**), and `Configuration.Dotenv` (**dotenv**).
- New: `Data.ByteString.Base32` and `.Base32.Hex` (**base32-bytestring**), `Data.Vector.Distance` (**edit-distance-vector**), and `System.Random.Shuffle` (**random-shuffle**).
- `read` can read a tuple with one element back (`MkSolo 1`), and converts the elements of a `tuple[T, ...]` that was written as a tuple.

## Changes in 0.64.0

- New: `Test.DocTest` (**doctest**), which checks the examples in documentation. They're Coconut, so unlike Python's `doctest`, it knows the module's custom operators, and it checks properties too. `python -m prelude.Test.DocTest src` checks a directory.
- New: `Witch` (**witch**), for converting between types: `into` for conversions that always work, and `tryInto` for those that can fail or would lose something. The target is a type, and the source is whatever the value is.
- New: `System.FilePath.Find`, `System.FilePath.GlobPattern`, and `System.FilePath.Manip` (**filemanip**), for finding files by what's true of them and changing them.
- New: `Data.FuzzySet` (**fuzzyset**), for finding what a misspelled text was meant to be; `Text.PhoneticCode` (**phonetic-code**), for names that sound alike, whose `soundexNARA` gives the National Archives' code for names that start with W or H and another consonant, unlike in Haskell; and `Data.MemoCombinators` (**data-memocombinators**).
- New: `URI.ByteString` (**uri-bytestring**), for parsing and normalizing URIs as bytes. Unlike in Haskell, an IPv6 address keeps its brackets when it's written, and a password is encoded.
- `Data.Monoid.Monus` has Haskell's operator `<\>`, now that Coconut can import it.
- `read` can read `bytes` back from how `show` writes them.

## Changes in 0.63.0

- New: `Data.Monoid.Factorial`, `.Null`, `.Textual`, `.GCD`, `.LCM`, `.Monus`, and `Data.Semigroup.Cancellative` and `.Factorial` (**monoid-subclasses**), whose functions take monoids apart again: into their factors, by a prefix, a suffix, or whatever two of them share. `Data.Monoid.Instances.Positioned` has text that knows its line and column, wherever it's split.
- `mempty` in a wrapper takes what's inside it from the value that it meets, so ``mempty `asTypeOf` Dual("a")`` is `Dual("")`, and `Identity` and `Down` have a `mempty`.
- Fixed-width ints and `Natural`s leave arithmetic with other types to those: `[0] * Natural(2)` was an error, and `Natural(1) + 0.5` lost its half.
- Built with a newer Coconut, which compiles faster.

## Changes in 0.62.0

- New: `Weigh` (**weigh**), for measuring how much memory functions and actions take. Python's `tracemalloc` knows the most that was in use at once, and what still is, rather than how much was ever allocated, so those are its columns.
- The examples in the modules' documentation have all been run. About twenty were wrong, among them the first one for `Text.Parsec`; some had missing imports of operators or parentheses, and in `help()`, some had characters such as `\x00` instead of their escapes.
- `Text.Parsec` says what it got when something that isn't a parser is used as one, rather than "not a reply".

## Changes in 0.61.0

- New: `Language.SQL.SimpleSQL` (**simple-sql-parser**), a parser and a printer of SQL: queries, and statements that define, change, and grant things, in the dialects of several databases. It gives the same trees as Haskell's for each of that package's tests, and what it prints parses to the same tree again. Its errors show the line and what was expected, also when the text is a part of a file.
- New: `Data.Discrimination` (**discrimination**), for grouping, sorting, and joining. Python's dicts find which values are equal, so it works on whatever has `==` and `<`, without instances.
- New: `Data.List.PointedList` (**pointedlist**), `Web.Hashids` (**hashids**), `Text.Fuzzy` (**fuzzy**), `Text.Numeral.Roman` (**roman-numerals**), and `Data.Duration` (**human-readable-duration**). Fuzzy's `caseSensitive` does what it says, unlike in Haskell.
- `Text.Megaparsec`'s errors for tokens from a separate lexer can be as good as those for text: if the tokens define `__tokenLength__` and `__endPos__`, and their sequence `__sourceLine__`, they show the line with the whole token underlined.

## Changes in 0.60.1

- What Hedgehog, Tasty, Hspec, and QuickCheck report no longer fails where stdout's encoding doesn't have their symbols, as when it's redirected on Windows; each such character is a `?` there.
- Built with a newer Coconut, and tests that depended on how fast the computer is don't any more.

## Changes in 0.60.0

- New: `System.IO.Streams` (**io-streams**), for reading and writing files, sockets, and processes as streams in plain `IO`. `gunzip` reads files that were joined together, and leaves what's after them in its source; it raises an exception if its input ends too soon. An empty chunk at the end doesn't make another empty line, and `concurrentMerge` goes on without a stream that has failed.
- New: `Codec.QRCode` (**qrcode-core**, **qrcode-juicypixels**), for QR codes. They're the same, square for square, as those that Python's `qrcode` makes, in every version. Kanji take 13 bits each.
- New: `Web.Sqids` (**sqids**), for short IDs that stand for numbers.
- New: `System.ProgressBar` (**terminal-progress-bar**).
- New: `Control.Immortal` (**immortal**), `Control.Concurrent.STM.Delay` (**stm-delay**), and `Algorithms.NaturalSort` (**natural-sort**).

## Changes in 0.59.0

- New: `Options.Generic` (**optparse-generic**), for a whole command line from a `data` type or a union. What Haskell says with types that change a field's value, and have to be unwrapped again, is a `T.Annotated` here, so the fields stay as they are.
- New: `Text.Layout.Table` (**table-layout**), for tables of text with lines, headers, and columns that fit what's in them. Several of Haskell's mistakes are fixed: marks for what's been cut off that didn't add up to a column's width, headers wider than a centered column of numbers, and a corner that was another corner.
- New: `Codec.Serialise` (**serialise**) and `Codec.CBOR.Encoding` (from **cborg**), whose bytes are the same as Haskell's.
- New: `Env` and `Env.Generic` (**envparse**), for settings from environment variables, with help. A variable that's optional and set to something wrong is an error here, where Haskell's goes on as if it weren't set.
- New: `Control.Monad.Random` and `Control.Monad.Trans.Random` (**MonadRandom**), and `Data.Graph.AStar` (**astar**).
- An exception in making the input of a command in `Turtle` is no longer lost if the command is done very soon after it.

## Changes in 0.58.0

- New: `Network.Mail.Mime` and `Network.Mail.SMTP` (**mime-mail** and **smtp-mail**), for making emails and sending them. Haskell's puts the addresses of `mailBcc` in the headers of what it sends through a server, where everyone can read them; this doesn't. Attachments' names can have spaces and accents, long headers are folded, parts can be nested, CRAM-MD5 works, a command can't have a second one in it, and a server that adds something of its own before the encryption begins is refused.
- New: `Control.Concurrent.Lock`, `RLock`, `ReadWriteLock`, `ReadWriteVar`, `Broadcast`, `Event`, and `STM.Lock` (**concurrent-extra**). They're shorter than Haskell's, as they're made from transactions where that helps, and `Test.DejaFu` has tried them with every order of their threads.
- New: `Data.Generics.Product`, `Sum`, `Labels`, and `Wrapped` (**generic-lens**): lenses for fields by name, position, or type, and prisms for constructors, that work from a type's annotations. With `typed(LogLevel)`, a function can take any record of settings that has one in it.

## Changes in 0.57.0

- New: `Test.DejaFu` (**dejafu**), for testing concurrent programs. It takes over from the operating system in deciding which thread goes next, and tries every order that could make a difference, so a race that a test would hit once in a million runs is found each time: `dejafu("never deadlocks", deadlocksNever, program)`. Haskell's needs programs to be written for a class, `MonadConc`; here it's any `IO` action, since it knows the prelude's own primitives when it sees them. So `Chan`, `QSem`, `Async`, `timeout`, `bracket`, and transactions can all be tested as they are, exceptions from other threads included, and the prelude's tests now do that. There's also a memory model for `IORef`s that are written without synchronising, simplification of what's found, random schedules for programs with too many, invariants that are checked after every step, and `Test.DejaFu.Refinement`, for whether one program can do no more than another.
- New: `Test.HUnit.DejaFu` and `Test.Tasty.DejaFu` (**hunit-dejafu**, **tasty-dejafu**).
- New: `Text.Feed`, `Text.Atom`, `Text.RSS`, `Text.RSS1`, and `Text.DublinCore` (**feed**), for reading, making, and changing feeds. `translateItemTo` works between any two kinds, where Haskell's only makes Atom out of RSS, and there's a `translateFeedTo` for whole feeds, and `withItemContent`. What's read and written again stays the same, also where Haskell's drops or repeats something: an item's content, the language of an Atom feed, replies, and most of RSS 1.0.
- `registerDelay` waits in a thread of its own, made with `forkIO`.

## Changes in 0.56.0

- New: `Barbies`, `Data.Functor.Barbie`, and `Data.Functor.Transformer` (**barbies**), for records that can change what their fields wear. With `data Person[F](name: Wear[F, str], age: Wear[F, int])`, a `Person[Maybe]` is what someone has filled in so far, `btraverse` turns it into a whole person or nothing, and `bzipWith` fills it in from defaults. Nothing needs deriving, and where Haskell's functions take a constraint, a function is given the type of each field: `bmapC((tp, text) => readMaybe(text, tp), texts)`. `Barbies.Bi` has records with two functors, and `tmap` and the others change the functor in a monad transformer.
- `Wear[F, A]` is the type `F A` that Python can't write. The functions that work from types know what it is, so `decode(Person[Maybe], json)`, `read`, and `arbitrary` take such records as they are.

## Changes in 0.55.1

- The tests now also run on Windows and macOS (each file by itself, in `.github/workflows/platforms.yml`), which found what was wrong there:
  - Waiting for a pipe or a console (`hWaitForInput`, `isEOF`, `threadWaitRead`, …) and for a connection that's refused no longer hangs or fails on Windows, and neither does a UDP server end there because something it sent got nowhere.
  - `System.FilePath.normalise` and `dropTrailingPathSeparator` follow Haskell's rules for drives, servers, and `/` on Windows, and so does `Path`.
  - Files that Hakyll, Brick (themes and key bindings), Shake, Turtle, and tasty-bench read and write are in UTF-8, whatever the system's encoding is, and Hakyll's identifiers have `/`s everywhere.
  - An open log file can be renamed on Windows, so `System.Log.FastLogger`'s rotation works; Shake's shared cache can replace its read-only files; copied links to directories stay links to directories; and `getPermissions` tells programs by their extensions.
  - Socket options and control messages have the numbers and sizes that macOS and Windows use.
- `isPortUnreachableError`, `System.Envy.setEnvironment`, and a command that doesn't read all of its input behave the same on each system.

## Changes in 0.55.0

- New: `Servant.Auth` and `Servant.Auth.Server` (**servant-auth**, **servant-auth-server**, and the rest of their family): `Auth([JWT, Cookie], User) / api` in a Servant API finds out who a request is from, and gives the handlers an `AuthResult[User]`. `acceptLogin` and `clearSession` set and clear the cookies, which are renewed with every response, and a request with a cookie also has to prove that it's from one of the site's own pages. `throwAll(api, err401)` is a whole API that only refuses. `Servant.Docs` and `Servant.OpenApi` describe it, and a way of your own to log in is a class with one method. Tests come from the Haskell package's.
- New: `Web.JWT` (**jwt**), JSON web tokens with HS256 and RS256. A token is `Unverified` or `Verified`, and pyright knows which.
- New: `Crypto.PubKey.RSA` (**crypton**): keys, signatures (PKCS15 and PSS), and encryption (OAEP and PKCS15), tested against OpenSSL in both directions. `Data.X509.Memory` (**crypton-x509-store**) reads RSA keys from PEM files.
- New: `Data.Password` (**password**), with scrypt and PBKDF2 hashes in the same format as Haskell's, and `Validate`'s policies. bcrypt and Argon2 are left out: they'd have to be in Python, which is too slow for them to be any good.
- New: `Prometheus` (**prometheus-client**), and its middleware for WAI (**wai-middleware-prometheus**). What a vector's labels are is part of its type, so pyright finds a `withLabel` with too few.
- New: `Network.Wai.RateLimit` (**wai-rate-limit**), with fixed and sliding windows, and its Redis backend.
- `ask`, `asks`, `local`, `get`, `put`, and so on now work anywhere in a `do` block of a monad that has its own `__reader__`, `__state__`, or `__writer__`, even if it isn't a transformer. Before, a block that began with them stayed a `Reader` or a `State`.
- A check of your own in a Servant server can add headers to the response, by resulting in `AddingHeaders(argument, headers)`. A `SetCookie` can be read from a header.
- It's built with coconut-develop dev117.

## Changes in 0.54.2

- Fixed: `__all__` was missing some names that modules re-export, so `import *` left them out: a third of `RIO.Process`, and some of `RIO.Prelude.Extra` and `RIO.Prelude.Trace`; the positions in `Commonmark.Types`; `(***)` and `(&&&)` in `Data.Tuple.Extra`; `(!?)` in `Data.List.Extra`; `some`, `many`, and `optional` in `Text.Regex.Applicative`; and a few more.
- It's built with coconut-develop dev116.

## Changes in 0.54.1

- Fixed: `Network.Socket` took a Unix socket whose path is two or four characters long for an IP address, and raised an error.

## Changes in 0.54.0

- New: `Polysemy` (**polysemy**), another way to write programs with effects, which their interpreters give a meaning. An effect is a class and its operations are `data` types, as in `Effectful`, but here an interpreter is a function of a whole program, so the order that they're in decides how effects combine: `m |> runError |> runState$(0)` keeps the state after an error, and `m |> runState$(0) |> runError` loses it. With `State`, `Reader`, `Writer`, `Error`, `Input`, `Output`, `Trace`, `Resource`, `Async`, `NonDet`, `Fail`, and more; `interpretH` for operations with actions inside them; `Final`'s interpreters into IO; and `Scoped` effects, which each part of a program can have its own interpreter for. Two effects of the same kind have names (`tag("total", State, m)`), since nothing at runtime has Haskell's types to tell them apart by.
- New: `System.Console.CmdArgs` (**cmdargs**), the shortest way to give a program a command line: an example of its options, whose fields have the defaults. `&` adds an annotation to a value, as Haskell's `(&=)` does (`port=8000 & help("The server's port") & name("p")`), and the value keeps its type, so pyright still checks the record. The types of the fields say how their flags are read, a union's constructors are commands, and help, versions, and completion come by themselves.
- A new check in the tests, that every expression over several lines is in parentheses.

## Changes in 0.53.0

- New: `Data.GraphViz` (**graphviz**), for drawing graphs. `graphElemsToDot(params, nodes, edges)` and `graphToDot(params, graph)` make a graph in Dot code, `runGraphviz(dot, Png(), "graph.png")` has Graphviz draw it, and `Params` says how: attributes for each node and edge, and which clusters they're in. There are three more types of graphs in Dot code besides `Types.Canonical`'s: `Types.Generalised` keeps statements in any order, `Types.Graph` is indexed, for changing nodes and edges, and `Types.Monadic` is written as a `do` block: `await ("a" --> "b")`. `parseDotGraph` reads Dot code, with a parser of its own, and `Algorithms` has `canonicalise` and `transitiveReduction`. What to parse comes first, as elsewhere: `parseDotGraph(DotGraph, s)`, `readDotFile(DotGraph, path)`. `Params` has defaults instead of `blankParams`, and `Types.Graph`'s `hasClusters` says whether a graph has clusters, where Haskell's says that it doesn't.
- `Criterion`'s and `Test.Tasty.Patterns`' modules no longer lose `IO` and `Parser` to their submodules with those names.
- A new example, `examples/imports.coco`: a drawing of what a package's modules import from each other.
- Compiled with coconut-develop 3.4.0.post0.dev113.

## Changes in 0.52.2

- Compiled with coconut-develop 3.4.0.post0.dev57, in which every case of a `match` sees all of an iterator's items.
- `Toml.Codec.Generic` no longer depends on the order that modules are imported in.

## Changes in 0.52.1

- Compiled with coconut-develop 3.4.0.post0.dev44, and formatted by it.

## Changes in 0.52.0

- New: `Hakyll` (**hakyll**), the static site generator, with its compilers, templates, tags, feeds, pagination, dependencies, `watch`, and `check`. A site is `hakyll(...)` of its rules, and a rule's own are its arguments: `match_("posts/*", route(setExtension("html")), compile_(markdownCompiler >>>= relativizeUrls))`. Pages are read as Markdown by `Commonmark`, with tables, footnotes, definition lists, and the other things that Pandoc's Markdown has, or as HTML; there's no Pandoc, so no other formats or bibliographies. `load(name, str)` checks what type an item is, if it's given one. An item that couldn't be made is tried again by the next `build`, also when its file hasn't changed since. `<` is escaped in JSON-LD, and `check --internal-links` really checks the links between pages. Its tests are the package's own, but for the ones about Pandoc.
- `mapM` over a very long list of actions whose monad isn't known yet (such as `ask`s, or `getMetadata`s) no longer overflows the stack.
- A new example, `examples/essays.coco`: a site of essays, with topics and a feed, from a folder of Markdown.

## Changes in 0.51.0

- New: `Database.Persist.Postgresql` (**persistent-postgresql**): the same tables, queries, and migrations as SQLite's, on a PostgreSQL server, with `upsertWhere`, `upsertManyWhere`, arrays (`PostgresArray`), intervals, extensions, and pools of connections. Persist's own tests now run on both databases. `Database.Persist.Postgresql.JSON` has conditions about JSON: `E.details @>. {"kind": "login"}`, and ``E.details `hasKey` "user"`` for Haskell's `?.`, which can't be an operator in Coconut. There's no `RawPostgresql`: `getSimpleConn` gives a backend's own connection. A foreign key that a migration made is dropped when a type no longer has it, where Haskell leaves it.
- New: `Database.Esqueleto.PostgreSQL` and `Database.Esqueleto.PostgreSQL.JSON`: `arrayAgg`, `stringAgg`, `filterWhere`, `distinctOn`, `values`, `withMaterialized`, `insertSelectWithConflict`, locks (`forUpdateOf(job, skipLocked)`), and JSON's operators, for fields that are a `Value` or the `JSONB` of any type. Esqueleto also has `innerJoinLateral`, `leftJoinLateral`, `crossJoinLateral`, and `locking`.
- A field of an entity can be a `Value` of `Data.Aeson` or a `UUID`, also in SQLite.
- `insertMany`, `insertUnique`, `upsertBy`, `repsert`, `repsertMany`, and `putMany` are one statement each where the database can do that, so several programs can use them at once, and they're faster. An `SqlBackend` has `connInsertSql` and `connOnConflict`, rather than `connInsertedId`.
- New: `Network.HTTP.Req` (**req**): requests where the method, URL, body, options, and what to read the response as are arguments of one function: `req(GET, https("api.github.com") / "users" / name, NoReqBody(), jsonResponse(User))`. It has a monad, `Req`, and works in your own too. A path is made with `/`, and `param("page", 2)` is Haskell's `"page" =: 2`. What Haskell checks with types is checked when a request is made: that a `GET` has no body, and that `basicAuth` goes with `https`.
- New: `Text.Pretty.Simple` and `Debug.Pretty.Simple` (**pretty-simple**): `pPrint(x)` shows any value over several indented lines, in color on a terminal, and `pTraceShow` does the same for debugging.
- A new example, `examples/tasks.coco`: a queue of tasks in PostgreSQL, for any number of workers.

## Changes in 0.50.0

- New: `Database.PostgreSQL.Simple` (**postgresql-simple**), nearly all of it, on `Database.PostgreSQL.LibPQ` (**postgresql-libpq**), which speaks PostgreSQL's protocol by itself, with its passwords (SCRAM and MD5) and TLS, so there's no library to install. A row's type is given first, `query(User, conn, "SELECT * FROM users WHERE age >= ?", (18,))`, and can be a data type, a tuple of several, or a `Maybe` of one (for a `LEFT JOIN`). `bytes` are a `bytea`, where Haskell's `ByteString`s are text, and lists are arrays. A query that's interrupted, by `timeout` or `killThread`, is canceled, and the connection can still be used. `LibPQ` has no asynchronous functions or pipelines.
- New: `Database.Redis` (**hedis**), with all of its commands, clusters, and sentinels, tested by the package's own tests on real servers. It's meant to be imported qualified, `import prelude.Database.Redis as Redis`. Commands take `str`s or `bytes` and give `bytes`, or another type if one is given: `Redis.sendRequest(int, ["LLEN", "jobs"])`. Several commands that hedis sends wrongly (such as `migrateMultiple`, `zrevrankWithScore`, and `clientNoTouch`) are right here.
- New: `Data.Tuple.Only` (**Only**), which is the same for both kinds of SQL database.
- A `FieldParser` of `Database.SQLite.Simple` can result in `pure(x)`.

## Changes in 0.49.0

- New: `Control.Monad.Newtype`: a monad of your own that's made from other ones takes one line, `data App[A](unApp: ReaderT[Env, IO, A]) from MonadNewtype[A]`, and can do what they can: `ask`, `liftIO`, `catch`, `bracket`, `withRunInIO`, and so on. `TransNewtype` does the same for transformers. The prelude's own `LoggingT`, `ResourceT`, `RIO`, `InputT`, and others are made with them now.
- A `do` block whose return type is annotated is in that monad, even when everything in it could be in others too: a block with `-> App[int]` that only uses `ask` gives an `App`, not a `Reader`. If an annotation doesn't match how a block is used, this is where it's noticed: annotate a block that's used in several monads with `T.Any`.
- New: `Katip` (**katip**): structured logging, with contexts and namespaces, to any number of scribes, as text or JSON. `logLoc` and `logLocM` are Haskell's `logT` and `logTM`, without Template Haskell.
- New: `Clay` (**clay**): CSS as code. An element is called with its styles, where Haskell has `?`; `&` is Haskell's `#`, `>>` is `|>`, and sizes are added with `+`. Where Haskell has overloaded literals, a number is one of px (or percent, or degrees, or seconds), and a `str` is a color or a selector. `toHsla`, `toRgba`, `lighten`, and `darken` take percentages, as `hsl` does.

- New: `Haxl` (**haxl**): a computation asks for data as if that were free, and what it asks for is fetched in as few rounds as possible, each request only once. A data source is a class of requests, `data FriendsOf(user: int) from UserReq[type int[]]`, which are also actions themselves (`await FriendsOf(3)`), and which one method fetches a batch of. All of the package's own tests pass, but Python can't count allocated bytes, so its statistics and profiles have only times. `dumpCacheAsCoconut` writes what was fetched as a program that puts it back into the cache.
- A new example, `examples/blog.coco`: the front page of a blog, with Haxl, where however many posts there are, SQLite gets four queries. `examples/site.coco` makes its stylesheet with Clay.

## Changes in 0.48.0

- New: `Data.Poly` (**poly**): dense, sparse, multivariate, and Laurent polynomials, their gcds, and `Data.Poly.Orthogonal`'s lazy lists. There's one `X` and one `eval` for each kind, rather than two for `Num` and `Semiring`, and polynomials with ints for coefficients can be divided where the result is exact.
- New: `Data.Map.Ordered` and `Data.Set.Ordered` (**ordered-containers**). Their operators (`|<`, `>|`, `|<>`, `<>|`) are the same ones, since Coconut's can't be told apart by module.
- New: `Data.SortedList` (**sorted-list**), `Text.EditDistance` (**edit-distance**), and `Data.BloomFilter` (**bloomfilter**), whose hashes are the same as those of Haskell's.
- Looking up type class methods is a little faster.

## Changes in 0.47.0

- New: `Data.Interval`, `Data.IntegerInterval`, `Data.IntervalSet`, `Data.IntervalMap`, and `Data.IntervalRelation` (**data-interval**), and `Data.ExtendedReal` (**extended-reals**), with Haskell's operators: `5 <=..< 10`, `a <! b` for whether all of `a` is less than all of `b`, `a <? b` for whether some of it is, and `a <?? b` for an example. The comparisons have names too, for sections and pipelines. There's no `Data.RealFloatInterval`: an interval of floats can have an infinite end already.
- New: `Math.NumberTheory` (**arithmoi**), all of it but `Primes.IntSet`, since a `frozenset` of `Prime`s does the same. `Prime`s are an `Enum`, so `enumFromTo(nextPrime(100), precPrime(200))` has only primes in it, found by a sieve. Arithmetic functions can be added and multiplied: `(tauA + 2 * sigmaA(1))(60)` factors 60 once. Where Haskell has a modulus in a type, it's a value here, so `indexToChar(45, 5)` is a Dirichlet character by the modulus 45, and `sfactors(60)` and `cyclicGroup(13)` take one.
- New: `Data.Mod` (**mod**), whose `Mod` is also arithmoi's `SomeMod`: numbers by different moduli are combined by the modulus that they have in common. And `Math.NumberTheory.Roots` (**integer-roots**).
- `enumFrom`, `enumFromTo`, and the others use a type's own `__enumFrom__`, `__enumFromTo__`, … if it has them, and `stimes` its `__stimes__`, with which any number of times can make sense, such as `stimes(-1, x)` in a group. `signum` works on any type with `__signum__`.

## Changes in 0.46.0

- New: `Data.OpenApi` (**openapi3**): the parts of an OpenAPI 3.0 document as `data` types that are read and written as JSON, and `toSchema(User)`, the schema of a type. It comes from the type's fields and from the options that `deriveJSON` was given for it, so it's right about its JSON without saying anything twice; fields that have defaults aren't required. `validateToJSON` checks values against schemas, and `validateFromJSON` makes values from one. There aren't any lenses of its own, since `field("paths")` is one onto any attribute.
- New: `Servant.OpenApi` (**servant-openapi3**): `toOpenApi(api)`, `subOperations`, and `validateEveryToJSON(api)`, a test that everything an API sends fits what its document says. It describes basic authentication too, which Haskell's doesn't. `examples/todo.coco` serves its own document.
- New: `Servant.Docs` (**servant-docs**), whose Markdown for servant's own test API is the same as Haskell's, to the letter.
- Servant has `OperationId`, and arguments can have descriptions: `Capture_([Description("Which user")], "id", int)`.
- Fixed: a `__toJSON__` that returns a plain number or the like was written as `null`; it can now return anything that `toJSON` takes. When JSON fits none of a union's types, the error is that of the one that got the furthest, with the place where it's wrong.
- Fixed: QuickCheck's values of types that are inside of each other could go on forever, and `resize`, `vectorOf`, and `forAll` didn't take `pure(x)`.
- Compiled with coconut-develop 3.4.0.post0.dev39.

## Changes in 0.45.0

- New: `Network.Wai.Application.Static` and `WaiAppStatic` (**wai-app-static**): `run(3000, staticApp(defaultFileServerSettings("public")))` serves a folder. Unlike in Haskell, ETags are quoted, as HTTP requires, and `If-None-Match` can have several; the redirect from `a//b/c` goes to `a/b/c` in a browser; and links in lists of files are escaped. `mkSettings` takes its entries as values, since there's no Template Haskell.

## Changes in 0.44.0

- **`deriving` is a decorator, which takes the type classes themselves:** `@deriving(Ord, Read, Functor)` goes above a `data` type or a `union`, where `deriving("Ord", "Read", "Functor")(Tree)` had to come after it. The names of classes in strings aren't accepted anymore, nor are several types at once. `Functor` is in the Prelude for this, and `Representable` in `Data.Functor.Rep`. A union has the methods that are derived for it itself, so its variants inherit them, and can define their own.
- New: `derivable`, for deriving a program's own type classes.
- New: `Dhall` (**dhall**): the whole language, in Coconut alone. Its parser, normalizer, type checker, imports, and binary encoding have been checked with the language's own tests, and it loads the whole of Dhall's Prelude. `inputFile(Config, "config.dhall")` makes a `data` type's values, and `Dhall.Marshal` has decoders and encoders to put together by hand. When types differ, an error shows only the fields that do. Comments inside of an expression aren't kept when it's formatted, and there's no command line, `Dhall.Schemas`, `Dhall.DirectoryTree`, or custom builtins.
- New: `Dhall.JSON`, `Dhall.JSONToDhall`, and `Dhall.Yaml` (**dhall-json**, **dhall-yaml**), and `Codec.CBOR` (terms, from **cborg**).
- Fixed: in code compiled with `--target sys` (or 3.12 and up), deriving `Functor` and the like on a generic `union` made instances that did nothing, and conversions such as Aeson's lost track of its type arguments, since Coconut then gives each constructor type parameters of its own.
- New: `Test.QuickCheck.Classes` (**quickcheck-classes**): the laws of some forty type classes, from `Eq` to `Bitraversable`, as properties. The prelude's own types are now tested with it, which found the next few.
- New: `Reactive.Banana` and `Control.Event.Handler` (**reactive-banana**). `laterE(() => e)` and `laterB(() => b)` stand for an event or behavior that's defined further down, where Haskell would use `mdo`. `Moment` and `MomentIO` are one type.
- Fixed: `fmapDefault` and `foldMapDefault` raised an error on empty containers; `traverse` went over the wrong thing in `Data.Monoid`'s `First` and `Last`, and didn't work on a `Proxy`, which now is an `Alternative` too.
- `read` can make a `Seq`, `DList`, `Heap`, `CList`, `Natural`, and the types of `Data.Word` and `Data.Int`, also inside of other types. A type that's shown as `fromList [...]` is read with its `__fromList__`.
- Fixed: `traverse` raised an error on an empty `Reverse`, and `Data.Either.Validation` had no `empty`.
- `Free` programs can be compared, folded, and traversed; a `Validation` is `Bifoldable` and `Bitraversable`; and conversions know the type of what's in a `Const`.
- QuickCheck only shows a test's values if it fails, so properties of big values are much faster.
- QuickCheck's random values of recursive types with lists in them, such as `Tree`, are no longer enormous.
- `Text.Megaparsec` has `scanned`, for tokens that a function finds.
- A new example, `examples/fleet.coco`: a compose file, from a description of some services in Dhall.
- `makeBound` (`Bound`) is a decorator too: `@makeBound`.
- Compiled with coconut-develop 3.4.0.post0.dev38, which is now the exact version that `make setup` installs.

## Changes in 0.43.0

- New: `Control.Monad.Bayes` (**monad-bayes**): models as `do` blocks, and inference by enumeration, integration, Markov chain Monte Carlo, sequential Monte Carlo, and combinations of them. A model is always a `Measure`, rather than anything that's a `MonadMeasure`.
- New: `Numeric.Units.Dimensional` (**dimensional**): arithmetic with physical quantities, whose dimensions are checked when it runs, and by pyright for sums and comparisons. `Data.ExactPi` (**exact-pi**) keeps its units exact.
- New: `Bound` (**bound**): languages with variable binding, whose terms `makeBound` makes a monad.
- New: `Numeric.Log` (**log-domain**), `Numeric.Integration.TanhSinh` (**integration**).
- `exp`, `sin`, and the rest work on any number with `__float__`.
- Compiled with coconut-develop 3.4.0.post0.dev36.
- A new example, `examples/pendulum.coco`: how strong gravity is, from the swings of some pendulums, with units and Bayesian inference.
- `deriving("Functor")` and the like work on a type with a field whose type mentions another type without its parameters, such as `Scope[Unit, Exp, A]`.

## Changes in 0.42.0

(0.42.0 isn't on PyPI, since a new version of Coconut stopped its release: it's all in 0.43.0.)

- New: `Graphics.Rendering.Chart` (**Chart**, **Chart-diagrams**): charts of all of Chart's kinds, as SVG, PNG, JPEG, and more. They start with other styles than Haskell's: colors that can be told apart by people who are colorblind, thicker lines, and white between bars.
- New: `Graphics.Rasterific` (**Rasterific**): drawing on images in Coconut alone, and `Graphics.Text.TrueType` (**FontyFruity**), for text in the system's fonts. Rasterific's PDF files and mesh gradients aren't in it.
- New: `Diagrams.Backend.Rasterific` (**diagrams-rasterific**): diagrams as images, and animations as GIFs.
- New: `Control.Monad.Operational` (**operational**): monads made from their instructions, and `Numeric.Histogram`.
- New: `Euterpea` (**Euterpea**): music as a value, to and from MIDI files, and to sound by signal functions. It doesn't play music: there's nothing for MIDI devices.
- New: `Codec.Midi`, `Codec.Wav`, and `Data.Audio` (**HCodecs**). Unlike Haskell's, `Codec.Midi` reads running status and skips chunks it doesn't know, and samples that are too loud are clipped rather than wrapped.
- New: `Network.Socket` (**network**) and `Network.Run` (**network-run**).
- New examples: `examples/weather.coco`, a chart of a CSV file of the weather, and `examples/canon.coco`, a round for four voices as MIDI or sound.

## Changes in 0.41.0

- New: `Codec.Picture` (**JuicyPixels**): PNG, JPEG, GIF, BMP, TGA, TIFF, and Radiance images, read and written in Coconut alone. Checked with JuicyPixels' own test files, what it reads is the same as what Pillow does, apart from small differences: colors that a JPEG file keeps fewer of are repeated rather than smoothed, 16-bit colors are rounded, and a single transparent color in a PNG file is ignored (the first and the last as in JuicyPixels). TIFF files with a fax's compression, or the old kind of JPEG, aren't read.
- New: `FRP.Yampa` (**Yampa**): functional reactive programming, with `@proc` for arrow notation.
- New: `Data.Map.Monoidal`, `Data.IntMap.Monoidal`, and `Data.HashMap.Monoidal` (**monoidal-containers**), and `Data.MemoTrie` (**MemoTrie**).
- A new example, `examples/bouncing.coco`: balls that bounce in a box, as an animated GIF.
- An exception thrown to a thread (by `killThread`, `cancel`, `timeout`, …) can't be lost any more if it arrives while Python finalizes a socket that was never closed. Python ignores it then, so whatever waited for the thread to end could wait forever.
- Compiled with coconut-develop 3.4.0.post0.dev35.

## Changes in 0.40.0

- New: `Diagrams` (**diagrams-core**, **diagrams-lib**, **diagrams-svg**): pictures as values that are put together, for SVG files, with paths, arrows, text, gradients, animations, and programs that draw. Three dimensions aren't in it.
- New: `Graphics.Svg` (**svg-builder**), `Data.Active` (**active**), `Data.Tree.DUAL` (**dual-tree**), more of `Data.Monoid` (**monoid-extras**), `Data.UnionFind` (**union-find**), and `Data.Text.Metrics` (**text-metrics**).
- A new example, `examples/drawing.coco`: how a merge sort divides numbers, as a tree, and a snowflake.
- Compiled with coconut-develop 3.4.0.post0.dev34. It works around a bug in Python 3.12, which can call the wrong function, and crash, once many functions' annotations have been replaced, as Coconut does to evaluate them lazily. Tuple types also work in `type` expressions now: `decode(type (int; str)[], s)`.
- `Linear`'s `lerp` goes the way that Haskell's does since linear 1.23: `lerp(0, a, b)` is `a`. It was the other way around. It works on points too.
- `Control.Lens`'s names `Lens`, `Iso`, `Prism`, `Traversal`, and so on are always the types, rather than the modules `Control.Lens.Lens`, ….

## Changes in 0.39.0

(0.39.0 isn't on PyPI, because of the bug in Python 3.12 that's described above: it's all in 0.40.0.)

- New: `Database.Persist` (**persistent**, **persistent-sqlite**): databases whose tables are data types, with typed filters, updates, unique keys, foreign keys, and migrations. `Database.Esqueleto` (**esqueleto**) writes any query over them as a `do` block.
- New: `Data.Generics.Uniplate` (**uniplate**): `universe`, `transform`, and so on, for any type. `Control.Lens.Plated` works without writing an instance too.
- New: `Network.Wreq` (**wreq**), and `Web.Authenticate.OAuth` (**authenticate-oauth**).
- A new example, `examples/library.coco`: a library's books and loans, in a database.
- The generated package is a quarter smaller: Coconut puts a copy of its header into every package below a folder without an `__init__`, so now each folder has one.
- A pool (`Data.Pool`) has at most one thread waiting to destroy its unused resources, rather than one more for each time that it was used, and `destroyAllResources` stops it.
- `from prelude.Network.Wai import Request` is always the type, rather than the module `Network.Wai.Request` once something has imported that. The types are in `Network.Wai.Internal`, as in Haskell.
- Compiled with coconut-develop 3.4.0.post0.dev32.
- Functions that take a type take any type, with Coconut's new `type` expressions (`decode(type int[], s)`), and pyright knows the type of their results: `decode(type int[], s)` is a `Maybe[int[]]`. This is so for `read`, `coerce`, `random`, `arbitrary`, `minBound`, and everything that decodes JSON, YAML, CSV, forms, URLs, and rows. (With pyright 1.1.414, tuple types in a `type` expression don't work there yet: name them with a `type` statement first.)

## Changes in 0.38.0

(0.38.0 isn't on PyPI: pyright reported an error in one of the examples while it was being released, which it doesn't anywhere else. It's all in 0.40.0.)


- New: `RIO` (**rio**): a program's configuration, logging, processes, and resources, put together in one way. It has the logger's formats, `RIO.Process`, `RIO.Deque`, and unboxed references. `UnliftIO.IO.File` writes files atomically.
- New: `System.Cron` (**cron**): schedules like cron's, read, written, described in English, and run.
- New: `System.FSNotify` (**fsnotify**): being told when files change, with inotify on Linux.
- New: `Test.SmallCheck` (**smallcheck**), with `Test.Tasty.SmallCheck` (**tasty-smallcheck**): properties checked for every small value of a type. Hspec runs them too.
- `Control.Monad.Logic`'s `interleave`, `msplit`, `ifte`, `once`, and `lnot` work on any type that defines `__msplit__`, `__interleave__`, and `__fairBind__`, as Haskell's `MonadLogic` does.
- Compiled with coconut-develop 3.4.0.post0.dev31, in which type aliases are real ones on every version of Python. Type checkers no longer take an alias for a `type[A]`: Servant's `Get([JSON], Users)` and `ReqBody([JSON], Users)` still work with one.

## Changes in 0.37.0

(0.37.0 isn't on PyPI, since that version of Coconut came out while it was being tested: it's all in 0.40.0.)

- New: `Turtle` (**turtle**): shell scripts, with commands whose output is read as it's made, and stopped when it's no longer needed. `Control.Monad.Managed` (**managed**) is what it uses for resources.
- New: `Path` (**path**) and `Path.IO` (**path-io**): paths whose types say if they're absolute, and if they're of files or directories.
- New: `Formatting` (**formatting**) and `Text.PrettyPrint.Boxes` (**boxes**).
- New: `Algebra.Graph` (**algebraic-graphs**): every kind of graph that the package has, their algorithms, and labels for edges, with which a closure finds shortest paths, widest paths, or how many paths there are.
- New: `Algebra.Lattice`, `Algebra.Heyting`, and `Algebra.PartialOrd` (**lattices**).
- `formatTime` also takes Python's own `datetime`, `date`, and `time`.
- An asynchronous exception, such as `timeout`'s, now interrupts `waitForProcess` and everything else that waits for a process.
- `getTemporaryDirectory` looks at `TMPDIR` each time, as Haskell's does, rather than only the first.
- `mappend` of two placeholders (`mempty <> one`) is a placeholder.

## Changes in 0.36.0

- New: `Brick` (the **brick** package): applications for the terminal, from a function that draws a state and one that handles events, with everything that the package has: lists, editors, dialogs, menus, tables, forms, file browsers, animations, and so on. `App`'s parts have defaults, so a small one is just `App(draw, handle)`.
- New: `Graphics.Vty` (**vty**, **vty-unix**, and **vty-crossplatform**) and `System.Console.Terminfo` (**terminfo**), which it's built on. They read terminfo's files themselves, so they don't need `curses`.
- New: `Data.Ini.Config` (**config-ini**), `Data.Text.Zipper` (**text-zipper**), `Text.Wrap` (**word-wrap**), and `Data.CircularList` (**data-clist**).
- New example: `prelude.examples.board`, a board of tasks whose keys can be changed.

## Changes in 0.35.0

- New: `Commonmark` (the **commonmark** package): Markdown to HTML, or to a type of your own. It passes every example in CommonMark's specification, and parses this README in about 3 seconds. `Commonmark.Extensions` has all of **commonmark-extensions**, and `Text.Emoji` the names of emojis, from **emojis**.
- New: `Text.Earley` (the **Earley** package): parsers for any context-free grammar, which give every way that something can be parsed, and generators of what a grammar can parse. A grammar can be written as a `do` block, as in Haskell, or as functions with `@nonterminal`.
- New: `Text.Regex.Applicative` (the **regex-applicative** package): regular expressions whose matches are values rather than text, made with `<$>`, `<*>`, and `<|>`.
- New: `Codec.Archive.Tar` (the **tar** package) and `Codec.Archive.Zip` (**zip-archive**): reading, making, checking, and unpacking archives. `unpack` also refuses a link that would be outside of its directory because of the links before it.
- `System.IO`'s `ReadWriteMode` makes a file if there isn't one, as in Haskell, rather than failing.
- Parsec's `option` has the type of both its default and its parser, so they can be different.
- The `prelude.examples.site` example's notes are in Markdown.
- Compiled with coconut-develop 3.4.0.post0.dev28.

## Changes in 0.34.0

- New: `Development.Shake` (the **shake** package): build systems whose rules find out what they depend on as they run. It has the whole command line (`shakeArgs`: `-j`, `--keep-going`, `--lint`, `--digest`, `--rebuild`, `--share`, `--profile`, `--help` with your own targets, …), and `Development.Shake.Database` for programs that build more than once. What needs other programs or a server isn't there: fsatrace (`AutoDeps`, `Development.Shake.Forward`) and the cloud. A profile is JSON, or a trace for a browser's tools, rather than a page.
- New example: `prelude.examples.site`, a build program that makes a website.

## Changes in 0.33.0

- New: `System.Console.Haskeline` (the **haskeline** package): prompts whose lines can be edited, with a history that can be searched and kept in a file, completion as a list or a menu, Emacs's and vi's keys, passwords, and wide characters. `InputT` goes on top of any monad, and other threads can print without disturbing the line.
- New: `Criterion` (the **criterion** package): benchmarks with confidence intervals, regressions, and outliers, and a report with charts that needs nothing from the internet. `Test.Tasty.Bench` is still there for benchmarks among tests.
- New: `Text.HTML.TagSoup` (the **tagsoup** package): any page as a list of tags, and patterns to find some of them with. `Text.StringLike` came with it.
- New: `Text.HTML.Scalpel` (the **scalpel** package): web scraping with selectors like `"ul" @ hasClass("menu") // "li"`, and scrapers that fail, choose, and repeat like parsers.
- New: `Test.Tasty.Golden` (the **tasty-golden** package): tests whose expected output is in files, which `--accept` writes.
- In a `do` block, a pattern that a result doesn't match makes the block fail in its monad, as in Haskell: `Just(x) = await m` gives `Nothing` in `Maybe`, goes on to the next element in a list, and makes a parser try its alternatives. (It used to raise a `MatchError`, which it still does in a monad that can't fail, like `State`.)
- `Control.Monad.Par`: when a fork raises an exception, `get` stops waiting. A program with other threads could hang before.
- `python -m prelude.examples.language` is now a prompt for the example language, whose names tab completes.
- `State`, `IO`, and the other effects run 15% to 30% faster, `rnf` and `force` 30 times faster for lists of numbers, and `Statistics`' regressions and bootstraps up to four times.
- `rSquare` is NaN, as in Haskell, rather than an error if all of the responses are the same. JSON has NaN and infinities as aeson writes them: `null`, `"+inf"`, and `"-inf"`.

## Changes in 0.32.0

- New: `Network.WebSockets` (the **websockets** package): servers and clients, with pings, compression, subprotocols, and limits on the size of messages. `Network.Wai.Handler.WebSockets` (**wai-websockets**) has them in a web application, and `Wuss` (**wuss**) connects to `wss://` addresses.
- New: `Text.XML` and `Data.XML.Types` (the **xml-conduit** and **xml-types** packages): documents, streams of events, and `Text.XML.Cursor`, to look for things in a document as XPath does.
- New: `Text.HTML.DOM` (the **html-conduit** package): the same for HTML, whether or not it's valid. It goes by the HTML standard where Haskell's doesn't: end tags match whatever their case, a `<style>` is text like a `<script>`, and `?a=1&copy=2` in an address stays as it is.
- New: `System.FilePath.Glob` (the **Glob** package): `glob("src/**/*.coco")`, and patterns as values. `**/` never goes into directories that start with a dot, and only looks below the directory that it starts from.
- New: `System.Log.FastLogger` (the **fast-logger** package), and `Control.AutoUpdate`, `Control.Debounce`, and `Control.Reaper` (the **auto-update** package).
- New example: `prelude.examples.chat`, a chat room.
- `do` blocks and `bind` take about half as long, and blocks in `Maybe` and `Either` a fifth. Those can also go on for as long as they like without overflowing the stack, and a long block (one with a `while` loop, say) no longer gets slower as it goes.

## Changes in 0.31.0

- New: `Numeric.AD` (the **ad** package): exact derivatives of ordinary functions, of one variable or of any `Traversable` of them. `grad` and `jacobian` work backwards through a computation, `diff` and `du` forwards, and `diffs` and `taylor` find every order of derivative as it's looked at. Calls can be nested, ints stay ints, and a long computation doesn't overflow the stack. `Numeric.AD.Newton` and `.Halley` solve equations and find minimums, also within constraints.
- New: `Linear` (the **linear** package): vectors, matrices, quaternions, points, lines, and the projections of computer graphics. Vectors are numbers, functors, monads, and representable; lists and mappings are vectors too, of any size; and `luSolve`, `luInv`, and `luDet` swap rows where they have to, which Haskell's don't.
- The prelude's functions of numbers (`exp`, `log`, `sqrt`, `sin`, …, `atan2`, `signum`, `isNaN`) work on complex numbers, and on types of your own that have `prelude.base.num.FloatingNumber` as a base class.
- New: `Data.StateVar` (the **StateVar** package): `ref $= x`, `ref $~ func`, and `get(ref)`, for an `IORef`, a `TVar`, or anything with a getter and a setter.
- New: `Data.Fix` (the **data-fix** package), and `Math.NumberTheory.Logarithms` (the **integer-logarithms** package).

## Changes in 0.30.0

- New: `deriving("Functor", "Foldable", "Traversable")`, which goes by a type's annotations: its elements are whatever has the type of its last parameter, however deep in lists, mappings, tuples, functions, and other functors.
- New: `Data.Machine` (the **machines** package): stream processors that are connected with `~>`, plans to write them with, tees and wyes with two inputs, and Mealy and Moore machines.
- New: the rest of the **free** package. `makeFree` (in `Control.Monad.Free.TH`) makes the functions of a union's instructions from their types. There are also `Control.Alternative.Free`, `Control.Applicative.Trans.Free`, `Control.Comonad.Trans.Cofree` and `.Coiter`, `Control.Monad.Free.Church`, and `Control.Monad.Free.Ap`, whose `ap` puts instructions together, so that an interpreter can do them all at once.
- New: the **semigroupoids** package, whose classes work without an identity, as mappings do: `liftF2` puts two mappings together at the keys they share, and `traverse1` traverses something that isn't empty with any of these. The modules are `Data.Functor.Apply`, `.Alt`, `.Plus`, `.Bind`, and `.Extend`, `Data.Functor.Contravariant.Divise`, `.Decide`, and `.Conclude`, `Data.Semigroup.Foldable`, `.Traversable`, `.Bifoldable`, and `.Bitraversable`, `Data.Bifunctor.Apply`, `Data.Semigroupoid`, `Data.Groupoid`, and `Data.Isomorphism`.
- New: `Data.Key` (the **keys** package): looking up, changing, zipping, folding, and traversing any structure by its keys. `Data.Pointed` and `Data.Copointed` are the **pointed** package.
- The functions of `Control.Comonad.Env`, `.Store`, and `.Traced` find the one they're about inside any stack of comonad transformers, and there's `kfix`, `cfix`, and the rest of the **comonad** package.

## Changes in 0.29.0

- New: `Servant` (the **servant**, **servant-server**, **servant-client**, and **servant-client-core** packages): an API is a value, `/` is Haskell's `:>`, and `|` is its `:<|>`. It has the type of its server and its client, so pyright reports a handler with the wrong arguments, one that's missing, or one that results in something else, and knows the type of each function of a client. There are captures, query parameters, headers, bodies, content types, streams (as conduits), several results by status (`UVerb`), basic and other authentication, contexts, routes as attributes of a class (`NamedRoutes`), `hoistServer`, `layout`, links, and combinators of your own. The router and the order that errors are looked for in are the same as in Haskell.
- New: `Network.HTTP.Media` (the **http-media** package).
- New example: `prelude.examples.todo`, a web service and its command line.

## Changes in 0.28.0

- New: `Statistics` (the **statistics** package): 19 distributions (`Statistics.Distribution.Normal`, `.Gamma`, `.Binomial`, …), and what's needed to define your own; samples, quantiles, histograms, correlation, and kernel density estimates; t, chi-squared, Kolmogorov-Smirnov, Mann-Whitney, Wilcoxon, Kruskal-Wallis, Bartlett's, and Levene's tests; and the bootstrap, the jackknife, and linear regression. `Statistics.Matrix` is the **dense-linear-algebra** package.
- New: `Numeric.SpecFunctions`, `.RootFinding`, `.Series`, `.Sum`, `.Polynomial`, and `.MathFunctions` (the **math-functions** package).
- New: `System.Random.MWC` (the **mwc-random** package), which gives the same random words as in Haskell, with `.Distributions` and `.CondensedTable`. The distributions take any generator of `System.Random.Stateful`'s, too.
- The functions and distributions have been compared with SciPy's. Where Haskell's have a mistake or lose digits, these don't: `FDistribution`'s standard deviation, `LognormalDistribution`'s entropy (which Haskell gives in bits), its `logDensity` where the density is 0 (`-inf`, rather than 0), the upper tails of the gamma and chi-squared distributions, the lower tail of the Poisson distribution, and `chi2testCont`, which divides by each error's square.

## Changes in 0.27.0

- New: `Toml` (the **tomland** package), whose codecs read and write TOML at once: `genericCodec(Config)` makes one from a `data` type, and `decode` gives every error. The parser is TOML 1.0's, and has been compared with Python's `tomllib` on tens of thousands of documents. Its arrays have to hold one type, as in tomland, but its codecs don't mind how a table is written (`a.b = 1`, or `b = 1` in `[a]`), inline tables can be nested, and arrays of tables can go on after other tables.
- New: `Validation` (the **validation-selective** package), an `Either` that collects errors.
- New: `Refined` (the **refined** package), values that satisfy a predicate.
- New: `System.Envy` (the **envy** package), settings from environment variables.
- New: `Data.Cache` (the **cache** package), whose entries expire, and `Data.Cache.LRU` (the **lrucache** package).

## Changes in 0.26.0

- New: `Data.Functor.Rep` and `Data.Distributive` (from the **adjunctions** and **distributive** packages), for functors with a fixed set of positions. `deriving("Representable")` makes a `data` type one, whose positions are its fields' names. With them, `Control.Comonad.Representable.Store`.
- New: the **kan-extensions** package: `Control.Monad.Codensity`, `Control.Comonad.Density`, and `Data.Functor.Yoneda`, `.Coyoneda`, `.Day`, `.Day.Curried`, `.Kan.Ran`, and `.Kan.Lan`. There are no adjunctions, since Haskell finds one of the pair from the other's type.
- New: the **bifunctors** package's types (`Data.Bifunctor.Biff`, `.Clown`, `.Fix`, `.Flip`, `.Join`, `.Joker`, `.Product`, `.Sum`, `.Tannen`, …) and `Data.Biapplicative`.
- New: the rest of the **profunctors** package (`Data.Profunctor.Composition`, `.Strong`, `.Choice`, `.Closed`, `.Mapping`, `.Traversing`, `.Sieve`, `.Rep`, `.Cayley`, `.Yoneda`, `.Ran`, `.Monad`, and `.Adjunction`), and `unfirst`, `unleft`, and `roam` in `Data.Profunctor`, whose functions now work on any `Arrow` too. A `Star` or a `Costar` is a `Monad` in its result.
- New: `Data.Functor.Contravariant.Divisible` and `.Compose` (the **contravariant** package).
- Compiled with coconut-develop 3.4.0.post0.dev22.

## Changes in 0.25.0

- New: `Data.Yaml` (the **yaml** package), with `.Config` (settings from files and environment variables), `.Include`, `.Pretty`, `.Builder`, and `.TH`. Whatever converts to and from JSON does to and from YAML: `decodeThrow(Config, text)` and `encode(config)`.
- New: `Text.Libyaml` (the **libyaml** package), a document as a stream of events. The parser and the emitter are written in Coconut, so there's nothing to install, and have been compared with the C library on tens of thousands of documents.
- New: `Text.Mustache` (the **mustache** package), templates that take a data type, a dict, or JSON, and pass mustache's own specification.
- `JSONPathElement`, `Key`, `Index`, and the functions that format JSON paths are now only in `Data.Aeson.Types`, as in Haskell: in `Data.Aeson`, importing the module `Data.Aeson.Key` replaced `Key` with that module.

## Changes in 0.24.0

- New: `Streaming` and `Streaming.Prelude` (the **streaming** package).
- New: `StmContainers.Map`, `.Set`, `.Multimap`, and `.Bimap` (the **stm-containers** package), with `Focus`, `ListT`, and `DeferredFolds.UnfoldlM` (**focus**, **list-t**, and **deferred-folds**).
- New: `Data.Vector.Algorithms` (the **vector-algorithms** package), apart from `AmericanFlag`.
- New: `Crypto.Hash`, `.MAC.HMAC`, `.KDF.PBKDF2`, `.KDF.Scrypt`, `.KDF.HKDF`, `.OTP`, and `.Random` (from the **crypton** package, which also has ciphers and public keys, that aren't here), and `Data.ByteArray` (the **memory** package).
- New: `Data.Sequence.NonEmpty`, the rest of **nonempty-containers**, and `deleteMaybe`, `unionSetLeft`, and `unionSetRight` in `Data.Set.NonEmpty`.

## Changes in 0.23.0

- New: `Effectful` (the **effectful** package's core): a monad whose effects are handled one at a time. An effect is a class, its operations are `data` types, which can be awaited in a `do` block, and `interpret_` gives them a meaning, with state, reader, writer, error, fail, nondeterminism, labeled, and provider effects ready to use.
- New: `Data.Pool` (the **resource-pool** package), for sharing connections and the like between threads.
- New: benchmarks, with `Test.Tasty.Bench` (the **tasty-bench** package): `defaultMain([bench("sort", nf(sorted, xs)), ...])`, run until their times are known well enough, with comparisons, baselines, and results as CSV or SVG.
- New: `Data.Map.NonEmpty`, `Data.Set.NonEmpty`, `Data.IntMap.NonEmpty`, and `Data.IntSet.NonEmpty` (the **nonempty-containers** package), whose `NEMap`s and `NESet`s are `frozendict`s and `frozenset`s that can't be empty.
- New: `Codec.Compression.GZip`, `.Zlib`, and `.Zlib.Raw` (the **zlib** package), `System.Clock` (the **clock** package), and `Data.Default` (the **data-default** package).

## Changes in 0.22.0

- New: Haskell's web stack. **scotty** (`Web.Scotty`), **wai**, **wai-extra**, **wai-cors**, and **wai-middleware-static** (`Network.Wai`), **warp** and **warp-tls** (`Network.Wai.Handler.Warp`), **http-client**, **http-client-tls**, and **http-conduit** (`Network.HTTP.Client`, `.Simple`, and `.Conduit`), **http-types**, **cookie**, **mime-types**, **vault**, **http-api-data** (`Web.HttpApiData` and `Web.FormUrlEncoded`), and **hspec-wai** (`Test.Hspec.Wai`). Warp speaks HTTP/1.1, not HTTP/2, and there's no `Web.Scotty.Trans`.
- New example: a link shortener, with a page, a JSON API, a database, and tests that don't need a server.
- New: `Test.Hspec.Expectations.Contrib` (`annotate`). Other types with an `__evaluateExample__` method can be Hspec examples.
- `Control.Exception.Handler`'s handlers can be in any monad, for functions like `Web.Scotty.defaultHandler`.
- Fixed: `Data.Text.Read`'s `rational` and `double` read a sign, and `hexadecimal` a leading `0x`.
- Compiled with coconut-develop 3.4.0.post0.dev20.

## Changes in 0.21.0

This release checks the prelude against the examples in the documentation of base, containers, vector, lens, text, bytestring, split, foldl, and these, over 2000 of which can be run automatically, and fixes what differed.

- `Data.List`'s functions are lazy on infinite lists wherever Haskell's are (`inits`, `tails`, `groupBy`, `partition`, `isPrefixOf`, `subsequences`, …), and `null` and `length` work on lazy lists that don't know their length.
- `head`, `maximum`, `foldr1`, and the like raise `EmptyStructure` on empty lists, with GHC's message. It's an `ErrorCall`, an `IndexError`, and a `ValueError`.
- `from prelude import *` no longer breaks ordinary Python calls: `min(xs, key=f)`, `max(a, b, c)`, `sum(xs, start)`, `any(xs)`, `all(xs)`, and `round(x, 2)` do what they do in Python.
- `catMaybes`, `mapMaybe`, `lefts`, `rights`, and the rest of an `uncons` can be iterated over more than once.
- `Identity`, `Const`, `Down`, `Compose`, and `Tagged` are shown as GHC shows them (`Identity 1`), and `<>` on a data type that isn't a Semigroup is an error rather than a concatenation of its fields.
- New: `Control.Scanl` and `Control.Foldl.NonEmpty`, `.Text`, and `.ByteString` (the rest of the foldl package), `Control.Lens.Reified` and `Control.Lens.Unsound`, `Data.Vector.Primitive`, and `Test.QuickCheck.Instances` (`arbitrary` for `UTCTime`, `Word8`, `UUID`, `Seq[a]`, JSON values, …).
- `Ap` and `Alt` have their instances: `Ap([10, 20]) + Ap([1, 2]) == Ap([11, 12, 21, 22])`. `Natural` and the `Fixed` types can be written with `Data.Binary`.
- Fixed: `Data.Text.takeEnd` and `Data.ByteString.dropEnd` with more than there is; `dropBlanks`, and `onSublist` of an empty list, in `Data.List.Split`; `Data.List.NonEmpty`'s functions of any Foldable (`group`, `inits`, …) given a `NonEmpty`; `Data.IntMap.updateLookupWithKey`; `index` on constructors in `Data.Ix`; `mapAccumL` on things that aren't lists; `Data.Bits.Lens.bits` on fixed-size numbers; `show(Just(Int8(-1)))`; and `singular`, `matching_`, `<?~`, `ordinals`, and `storing` in lens.

## Changes in 0.20.0

- New: **hedgehog** (`Hedgehog`), with its generators, reports in the source of the test, coverage, and state machines, and `Test.Tasty.Hedgehog`; and **pretty-show** (`Text.Show.Pretty`).
- Fixed: `show` put a `\&` between the digits of a string: `show("12")` was `"1\&2"` rather than `"12"`. (`read` gave the same string back for both.)
- `Text.Megaparsec` parses about 1.4 times as fast, and `Text.Parsec` about 1.3 times.
- `Data.Attoparsec` and `Text.ParserCombinators.ReadP` have `lazy`, for grammars that refer to themselves, as the other parsers do.

## Changes in 0.19.0

- New: **cereal** (`Data.Serialize`), and the rest of **cassava** (`Data.Csv.Incremental`).
- Megaparsec's parsers and combinators work in a monad transformer over `Parsec`, as with Haskell's `MonadParsec`: in a `StateT[int, Parsec, A]` block, `await char("a")` needs no `lift`, and `sepBy`, `try_`, `lookAhead`, `withRecovery`, `lexeme`, and the rest take the transformer's actions, restoring its state when they backtrack.
- `WriterT`, `RWST`, and any other transformer without its own `<|>` and `empty` use the inner monad's, `ExceptT` has `empty`, and `CatchT` has both.
- A transaction that's waiting to `retry` only wakes up for a change to something that it read, as in GHC, so many of them waiting no longer slows down unrelated ones.
- `Text.Parsec.Token` can be imported before `Text.Parsec.Language` (which raised an `ImportError`), and every module is now tested to be importable on its own.
- Compiled with coconut-develop 3.4.0.post0.dev17.

## Changes in 0.18.0

- New: packages for writing real programs: **sqlite-simple** (`Database.SQLite.Simple`), **monad-logger** (`Control.Monad.Logger`), **retry** (`Control.Retry`), **typed-process** (`System.Process.Typed`), **ansi-terminal** (`System.Console.ANSI`), **colour** (`Data.Colour`), **stm-chans** (`Control.Concurrent.STM.TBMQueue` and the like), **dlist** (`Data.DList`), and **data-ordlist** (`Data.List.Ordered`).
- New example: a program that runs checks, which retries them, logs as it goes, and keeps their results in a database.
- `read` prefers a program's own constructors to the prelude's with the same names, and with a type (`read("Red", Paint)`) takes the constructor of that type if several fit, rather than calling it ambiguous.

## Changes in 0.17.0

- New: **tasty** (`Test.Tasty`, with `Test.Tasty.HUnit` and `Test.Tasty.QuickCheck`), which runs unit tests and properties as one tree, with its patterns, options, resources, dependencies, and console output.
- New example: a job runner, whose workers share their configuration with `ReaderT` and `UnliftIO`.
- Fixed: `fmap` and `traverse` (so `mapM` too) raised a `TypeError` on a dict's `keys()`, `values()`, and `items()`; they give lists now.

## Changes in 0.16.0

- New: `UnliftIO` and `Control.Monad.IO.Unlift`, for using `async_`, `timeout`, `withFile`, and the like directly with a `ReaderT`'s actions; `Control.Exception.Safe`, for handling exceptions without getting in the way of `killThread` and `timeout`; and `System.IO.Temp`.
- New: `Data.FingerTree`, `Data.IntervalMap.FingerTree`, and `Data.PriorityQueue.FingerTree`.
- Compiled with coconut-develop 3.4.0.post0.dev16.

## Changes in 0.15.0

- **Typed monad transformers:** `StateT[S, M, A]`, `ReaderT[R, M, A]`, `ExceptT[E, M, A]`, `RWST[R, W, S, M, A]`, and the rest take the same parameters as in Haskell, so `await` in a `do` block over a stack of monads has a type. `Except[E, A]`, `RWS[R, W, S, A]`, `Cont[R, A]`, `Select[R, A]`, `Accum[W, A]`, and `Html[A]` are aliases that you can write in a signature (and `SelectT` and `HtmlT` now have all of their parameters).
- **Fair concurrency, as in GHC:** threads waiting for an `MVar` have their turns in order, everyone in `readMVar` gets the next value, and a thread running one transaction after another can't keep STM to itself. `mapConcurrently` and the like give every action its own thread, however many there are, and cancel the rest when one fails. `withAsync` and `race` can cancel an action that never blocks, and a killed thread never takes a value that arrived after it was killed.
- `prelude.examples` has complete programs: a functional language, a command that turns CSV into HTML, and a bank with many threads.
- `comparing(f)` is a function (`sortBy(comparing(fst) <> comparing(snd), xs)`), `map` and `zip` take any number of lists, as Python's do, and `either` and `maybe` take a `pure(x)` that nothing has made concrete yet.
- Awaiting something that isn't an action in a `do` block says what to do about it: `among` for a list, arguments for a function, and the right `lift` instead of Coconut's own.
- `@lazy` works on a `do` block for a recursive grammar.

## Changes in 0.14.0

- New: `Lucid` (HTML), `Text.Regex` with `.TDFA`, `.Posix`, and `.PCRE` (regular expressions, with `=~`), `Network.URI`, `Data.UUID`, `Data.Hashable`, `Data.ByteString.Base16`, and `Data.ByteString.Base64`.

## Changes in 0.13.0

- New: `Data.Graph.Inductive`, the fgl package's inductive graphs and the algorithms on them.
- `read` and `readMaybe` take any type, including those with arguments and unions, and convert everything in the result to it: `read("[1,2]", T.List[float])`, `read("Just (1,\"a\")", Maybe[Pair])`, `read("fromList [1,2]", T.FrozenSet[int])`; a value that doesn't fit is an error (as it already was for simple types).
- Types written `A | B` work in Aeson, Csv, and QuickCheck where they're values, as `T.Union[A, B]` did.
- ``await m `catch` f`` in a `do` block, which Python reads as ``(await m) `catch` f``, is an error rather than silently never handling anything; the same goes for `handle`, `catches`, `finally_`, and `onException`. (Write ``await (m `catch` f)``.)
- `fmap` over `None` or a number says that it's not a Functor.

## Changes in 0.12.1

- `State`, `Reader`, and `Writer` actions (including `get`, `ask`, and `tell`) can be mixed with those of other monads in any order, not only in `do` blocks but with `*>`, `<*>`, `<|>`, `traverse`, `many`, `local`, `listen`, `censor`, `catchError`, `try_`, `bracket`, etc., as long as they're all in the stack that runs them.
- An action of the wrong monad, or a plain value where there should be an action, gives an error that says so, rather than a confusing one (or, in a `Reader`, a wrong result).

## Changes in 0.12.0

- **Conduits** (`Conduit`, `Data.Conduit`): the conduit package, with its combinators, and conduit-extra's modules for parsing, text encodings, compression, and other processes.
- **ResourceT** (`Control.Monad.Trans.Resource`) and **Acquire** (`Data.Acquire`), from the resourcet package.
- Fixed: a `do` block in a monad transformer can start with a plain `get`, `ask`, or `tell` (or any other action of `State`, `Reader`, or `Writer`) and then use `lift`, `liftIO`, `throwError`, etc.
- Fixed: `throwM` in a data type that isn't a `MonadThrow` says so.

## Changes in 0.11.0

- **Attoparsec** (`Data.Attoparsec`): parsers of text or bytes that arrive in pieces, such as from a socket.
- **Scientific** (`Data.Scientific`): exact decimal numbers that stay small however large their exponents are. Aeson now keeps every digit of a number that a float can't hold, Csv has fields of them, and an Aeson or Csv number with an enormous exponent can't use up the memory.
- **Case-insensitive strings** (`Data.CaseInsensitive`), **multisets** (`Data.MultiSet`, `Data.IntMultiSet`), and **bidirectional maps** (`Data.Bimap`).
- Changed: Megaparsec's `scientific` gives a `Scientific` rather than a `decimal.Decimal`, and an Aeson `Number` can hold one when it has more digits than a float.
- `read(s, T)` works for any type with a static `__readsPrec__`.

## Changes in 0.10.0

- **Megaparsec** (`Text.Megaparsec`), with its lexers, error messages, and error recovery, and the parser-combinators package, whose combinators work with any parser.
- **Hspec** (`Test.Hspec`): specs, expectations, hooks, and a test runner with hspec's options and output.
- **Semirings** (`Data.Semiring`), Euclidean domains, fields, and ordered rings.
- **Diffs** (`Data.Algorithm.Diff`).
- `State`, `Reader`, and `Writer` actions, such as `Control.Monad.State`'s `modify`, now work inside of transformers too, as they do in mtl.
- `many` and `some` work for any monad with `<|>`, and collecting many results takes linear time.
- QuickCheck properties can be `IO` actions, such as HUnit's and Hspec's assertions.
- pyright understands `fmap(f, p)` when `f` is a constructor and the result is given to something typed.

## Changes in 0.9.0

- **CSV** (`Data.Csv`): records decode and encode by type, as JSON does in `Data.Aeson`.
- **The extra and safe packages**: hundreds of small functions that Haskell programs tend to need, such as `breakOn`, `groupSort`, `retry`, `withTempDir`, `headMay`, and `zipExact`.
- **Selective functors** (`Control.Selective`), whose effects can be listed before they're run, and `Validation`, which collects every error rather than stopping at the first.
- **`Control.Foldl`**: folds that combine into one pass over the data.
- **`Control.Monad.Par`**, `Control.Monad.Loops`, `Witherable`, priority queues (`Data.Heap`, `Data.OrdPSQ`), and `Test.HUnit`.
- `mapAccumL` and `mapAccumR` in `Data.Traversable` keep the shape of any Traversable (a `Tree`, a dict, a `Maybe`) instead of giving a list.

## Changes in 0.8.0

- **The whole lens package**, rewritten on profunctors: isos (`iso`, `from_`, `non`, `mapping`), prisms that build as well as match (`review`, `re`, `outside`, `makePrisms`), indexed optics (`itraversed`, `<.>`, `^@..`, `%@~`), traversals of chosen elements (`partsOf`, `taking`, `singular`, `failing`), folds that stop early on infinite structures, `Plated`, `zoom`/`magnify`, and every operator. The versions of the operators that work in `State` end in `~=` (`+~=` for Haskell's `+=`), since Python already uses `+=`.
- **Optics for particular types**: JSON (`Data.Aeson.Lens`), exceptions, file paths, bits, numbers in other bases, text, and more.
- The indexed-traversable package (`Data.Functor.WithIndex`, …) and `Data.Tagged`.
- `traverse` takes linear time on long lists.
- A `@do` block that ends in a plain value rather than an action now says so, instead of failing somewhere inside the monad.

## Changes in 0.7.0

- **QuickCheck** generates and shrinks random functions, checks coverage, and tests monadic code (`Test.QuickCheck.Monadic`). `union`s and generic types (`Tree[int]`) get generators from their fields.
- **Aeson** takes `Options` (`deriveJSON`), converts the types of `Data.Time` and the prelude's containers, handles generic types and default values, and writes mappings with any key type. Newtypes now convert as what they wrap (`Sum(1)` is `1`, not `{"getSum":1}`), and `NonEmpty`, `Seq`, `Tree`, `These`, and `Version` as aeson writes them.
- `LogicT`, `FreeT`, `IterT`, free applicatives, comonad transformers, `Cofree`, and the generalized and Mendler-style recursion schemes.
- The rest of the vector, async, split, and unordered-containers packages, including `Data.Vector.Unboxed`, `.Strict`, `.Storable`, and `.Generic`.
- **optparse-applicative** is complete, and its help matches the Haskell package's own test suite: text wrapped to the terminal, groups of options and commands, suggestions for typos, options after a subcommand, abbreviations, and shell completion. Repeated options are now shown as `[FILE]` unless you ask for `multiSuffix("...")`, options without `help` are left out of the list, errors include the program's description, and `showHelpOnEmpty` exits with the failure code, all as in Haskell.
- **Prettyprinter** has a real `layoutSmart`, renderers for trees and terminals, and Unicode symbols, and **Pipes** has `Pipes.Lift` and `Pipes.Core`. `hoist` (`Control.Monad.Morph`) works on every transformer.
- `ThreadId`s are ordered, and `Data.Binary` encodes generic types by their arguments.
- Needs `coconut-develop` 3.4.0.post0.dev13 to build, which makes pattern matching about twice as fast.

## Changes in 0.6.0

- The rest of containers (up to 0.8.1), array, stm, and deepseq: `upsert`, `pop`, `symmetricDifference`, `fromListUpsert`, `Data.Set.Merge`, `Data.Map.Merge.Set`, `bcc`, `unfoldTreeM_BF`, `Data.Array.IArray`, `TArray`, ….
- `Control.Monad.Catch`, `Control.Monad.Trans.Control`, and the rest of mtl and transformers: `MonadCont`, `MonadSelect`, the `.Class` and `.CPS` modules, `runState` and the like in `Control.Monad.Trans`, `mapRWST`, `modifyError`, `label`, …. `listen`, `pass_`, `local`, and `catchError` now reach through every transformer.
- `Data.Binary` (with `Get`, `Put`, and Haskell's format), `Data.ByteString.Builder`, `Data.Text.Lazy.Builder`, `Data.Text.IO.Utf8`, decoding with error handlers and in pieces in `Data.Text.Encoding`, and most of what was missing from `Data.Text` and `Data.ByteString`.
- `Text.PrettyPrint` (the pretty package), `Text.Parsec.Perm`, Parsec's other submodules, and parsers of lists of tokens; XDG directories, process groups, pipes, and the rest of filepath, directory, and process that makes sense in Python.
- The rest of the time package (the Julian calendar, months and quarters, week calendars, TAI, calendar differences, and ISO 8601 formats) and of random (`System.Random.Stateful`, seeds, shuffling).
- More of `base`: `Control.Exception.Base`, `Data.Bifoldable1`, `Unsafe.Coerce`, `Control.Monad.ST.Strict` and `Data.STRef.Strict`/`Lazy`, `gfoldl`/`gunfold`/`gmapMp` and constructor representations in `Data.Data`, `^>>` and `>>^` in `Control.Arrow`, `threadWaitReadSTM`, and handlers for finalizers' exceptions.
- One `!` and one `!?` operator index every container, and any type that defines `__at__` and `__atMaybe__`. On a dict, `!?` now looks up a key.

## Changes in 0.5.0

Nothing was removed or renamed since 0.4.0.

- Deadlocks raise `BlockedIndefinitelyOnMVar` or `BlockedIndefinitelyOnSTM`, as in GHC, and asynchronous exceptions are never lost, even ones that arrive in a finalizer.
- `Kleisli` arrows, `Data.Fixed`'s fixed-precision types, and the rest of `System.IO` and `Control.Exception`.
- New modules: `Data.Data` and `Data.Generics`, `Data.Type.Equality`/`Coercion`, `Data.Containers.ListUtils`, `System.Mem.Weak`/`StableName`, `System.Environment.Blank`, `Control.Monad.ST.Lazy`/`Unsafe`, `Control.Monad.Writer.CPS`, `Text.Show.Functions`, and `GHC.Stack`/`Records`/`Exts`/`Float`/`Conc`.
- `printf` formats any type that defines `__formatArg__`, and `show((x,))` is now `MkSolo x`, as in GHC.

## Changes in 0.4.0

Nothing was removed or renamed since 0.3.0. The highlights:
- `@do async def` blocks (`x = await m`), which type every bind; the monads are now generic in their result (`IO[A]`, `State[S, A]`, …).
- `@instance` declares type class instances for types you don't own, and `@overloaded` defines your own type class methods.
- Asynchronous exceptions as in GHC (`throwTo`, `killThread`, `mask`), with `bracket` and friends masked as in base and a `timeout` that stops the action.
- New libraries: `Pipes`, `Options.Applicative`, `Data.Time`, `Control.Comonad`, `Data.Profunctor`, `Data.These` and `Data.Semialign`, `Data.Map.Merge`, `Control.Monad.Trans.Accum`/`Select`/`Identity`, and the rest of the stm and transformers packages.

Also new: the async package's `Async` handles, `System.IO.Error`, `System.Console.GetOpt`, `Data.Typeable`, `Data.Dynamic`, `Data.Coerce`, `Data.Functor.Classes`, `Data.Foldable1`, `Control.Monad.Fix`, `Numeric.Natural`, `QSem`/`QSemN`, mutable arrays (`Data.Array.MArray`/`ST`/`IO`), `Text.ParserCombinators.ReadPrec` and `Text.Read.Lex` (with `readPrec`, `lexP`, and `parens` in `Text.Read`), `Data.Tree`'s `leaves`/`edges`/`pathsToRoot`/`pathsFromRoot`, `Data.Semigroup`'s `Arg`/`ArgMin`/`ArgMax` and `WrappedMonoid`, `Data.Bits`' `And`/`Ior`/`Xor`/`Iff` monoids and `.^.`/`.<<.`/`.>>.` operators, `some`/`many`, the transformer types re-exported from `Control.Monad.State`/`Reader`/`Writer` as in mtl, and more of `Data.List.NonEmpty`, `Data.Map`/`Data.IntMap`, `Data.Set`, `Data.Sequence`, `Data.Traversable`, `Control.Concurrent.MVar`, and `Control.Exception`.

## Changes in 0.3.0

0.3.0 is a ground-up rewrite for modern Coconut and pyright. Breaking changes from 0.2:

- mypy support has been replaced by pyright, and Python 3.9+ is required.
- `prelude.main` is now `prelude.Prelude` (`prelude.main` still works as an alias), and non-Prelude functions moved to their Haskell modules (e.g. `sortOn` is in `prelude.Data.List`).
- `curry` and `uncurry` now have Haskell's semantics (converting between functions on pairs and functions of two arguments).
- `liftA2(f, x, y)` takes an uncurried two-argument `f`.
- `properFraction` truncates toward zero, as in Haskell.
- `undefined` is a value that raises when used, rather than a function.
- `enumFromThen` is infinite for integers, as in Haskell.
- `reverse` returns a list (or a `str` for `str`s).
- `show` and `read` now produce and accept Haskell syntax.

New in 0.3.0: most of Haskell's `base` (see the modules table above), including `Data.Map`/`Data.Set`, monad transformers, `ReadP`, `Numeric`, `Text.Printf`, `Control.Exception`, and `Control.Concurrent`.
