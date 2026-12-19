#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde36d1a2

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Test/QuickCheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck: property-based testing (the QuickCheck package).

A property is a bool, a function whose parameters are annotated with the
types to generate (checked for random arguments of those types), or a
Property built with forAll, (==>), label, counterexample, and so on.
quickCheck runs it on random inputs and, when it fails, shrinks the
counterexample to a minimal one:

    def prop_reverse(xs: list[int]) -> bool =
        xs[::-1][::-1] == xs

    unIO(quickCheck(prop_reverse))  # +++ OK, passed 100 tests.

Generators are values of the Gen monad (choose, elements, oneof,
frequency, listOf, sized, ...), and arbitrary(type) gives a type's
generator. A class can define its own with a classmethod
__arbitrary__(cls, *type_args) -> Gen (and a method
__shrink__(self, *type_args) -> iterable); data types without one are
generated field by field from their annotations.

Since custom operators bind more tightly than comparisons, write
(x > 0) ==> (x == 1) with parentheses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
_coconut_other_header = None
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
    #  use the header that was already loaded for this package if there is one, since running it again would give
    #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
    _coconut_other_header = _coconut_cached__coconut__
    if _coconut_other_header is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
    _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
    _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
    if _coconut_loaded_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
    else:
        _coconut_sys.modules.pop('__coconut__', None)
        _coconut_sys.path.insert(0, _coconut_file_dir)
        _coconut_pop_path = True
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
            _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
            import __coconut__ as _coconut__coconut__
            _coconut__coconut__.__name__ = _coconut_full_module_name
            for _coconut_v in vars(_coconut__coconut__).values():
                if getattr(_coconut_v, "__module__", None) == '__coconut__':
                    try:
                        _coconut_v.__module__ = _coconut_full_module_name
                    except AttributeError:
                        _coconut_v_type = type(_coconut_v)
                        if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                            _coconut_v_type.__module__ = _coconut_full_module_name
            _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
try:
    __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
except NameError:
    pass
else:
    if __file__ and '__coconut_cache__' in __file__:
        _coconut_file_comps = []
        while __file__:
            __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
            if not _coconut_file_comp:
                _coconut_file_comps.append(__file__)
                break
            if _coconut_file_comp != '__coconut_cache__':
                _coconut_file_comps.append(_coconut_file_comp)
        __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)
import random as _random  #27 (line in Coconut source)
import string as _string  #28 (line in Coconut source)
import builtins as _builtins  #29 (line in Coconut source)
import collections.abc as _abc  #30 (line in Coconut source)

from prelude.util import type_parts  #32 (line in Coconut source)
from prelude.base.classes import asTypeOf  #33 (line in Coconut source)
from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.base.types import Either  #34 (line in Coconut source)
from prelude.base.types import Left  #34 (line in Coconut source)
from prelude.base.types import Right  #34 (line in Coconut source)
from prelude.base.show import show  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)


# Generators:


class Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], T.Any]')])):  #42 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('run',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #48 (line in Coconut source)
        return _coconut_tail_call(Gen, const(x))  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Gen:  #50 (line in Coconut source)
        return _coconut_tail_call(Gen, lambda n, r: func(self.run(n, r)))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __bind__(self, func: T.Any) -> Gen:  #53 (line in Coconut source)
        return _coconut_tail_call(Gen, lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<Gen>"  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def asGen(g: T.Any) -> Gen:  #59 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #63 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), g, Gen.__pure__(None))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #59 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen:  #67 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #71 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #73 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def elements(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #76 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #79 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: r.choice(xs))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def oneof(gens: _coconut.typing.Sequence[Gen]) -> Gen:  #83 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #86 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: asGen(r.choice(gens)).run(n, r))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def frequency(weighted: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Gen])]) -> Gen:  #90 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #94 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[int], Gen]) -> Gen:  #98 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #101 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: asGen(func(n)).run(n, r))  #102 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #98 (line in Coconut source)


getSize: Gen = Gen(lambda n, _: n)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def resize(n: int, g: Gen) -> Gen:  #109 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #112 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: g.run(n, r))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def scale(func: _coconut.typing.Callable[[int], int], g: Gen) -> Gen:  #116 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #119 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: g.run(func(n), r))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def vectorOf(k: int, g: Gen) -> Gen:  #123 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #126 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: [g.run(n, r) for _ in range(k)])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def listOf(g: Gen) -> Gen:  #130 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #134 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def listOf1(g: Gen) -> Gen:  #138 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #142 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #138 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #146 (line in Coconut source)
    return ((next)((filter)(pred, (fmap)(lambda k: g.run(k, r), iterate(lambda k: k + 1, n)))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #146 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def suchThat(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool]) -> Gen:  #155 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #159 (line in Coconut source)
    return _coconut_tail_call(Gen, _coconut_partial(_such_that, g, pred))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def suchThatMaybe(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool]) -> Gen:  #163 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #167 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: ((_coconut_complex_partial(next, {1: nothing}, 2, ()))((fmap)(Just, (filter)(pred, (fmap)(lambda k: g.run(k, r), range(n, 2 * n + 20)))))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #163 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def sublistOf(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #177 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #180 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: [x for x in xs if r.random() < 0.5])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def shuffle(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #184 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #187 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: r.sample(list(xs), len(xs)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def generate(g: Gen) -> IO:  #191 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #195 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: g.run(30, _random.Random()))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def sample_(g: Gen) -> IO:  #199 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #203 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _sample(g, _random.Random()))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #199 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #207 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #207 (line in Coconut source)


def sample(g: Gen) -> IO:  #211 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #215 (line in Coconut source)
    return (fmap)(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #216 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #211 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #222 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #225 (line in Coconut source)
    if r.random() < 0.9:  #226 (line in Coconut source)
        return _coconut_tail_call(r.choice, _chars)  #226 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #225 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #229 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #230 (line in Coconut source)
        return _coconut_tail_call(T.get_type_hints, cls)  #230 (line in Coconut source)
    return {}  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #229 (line in Coconut source)


def _data_fields(cls: T.Any) -> T.List[T.Any]:  #233 (line in Coconut source)
    _coconut_where_hints_0 = _type_hints(cls)  #235 (line in Coconut source)


    return [_coconut_where_hints_0.get(name, T.Any) for name in cls._fields]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_fields)  #233 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _arbitrary_data(cls: T.Any) -> Gen:  #238 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: cls(*(arbitrary(tp).run(n, r) for tp in _data_fields(cls))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #238 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def arbitrary(tp: T.Any=int) -> Gen:  #242 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #249 (line in Coconut source)
    origin, args = type_parts(tp)  #250 (line in Coconut source)
    if hasattr(origin, "__arbitrary__"):  #251 (line in Coconut source)
        return _coconut_tail_call(origin.__arbitrary__, *args)  #252 (line in Coconut source)
    _coconut_case_match_to_0 = origin  #253 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #254 (line in Coconut source)
    _coconut_case_match_check_0 = True  #254 (line in Coconut source)
    if _coconut_case_match_check_0 and not (origin is T.Any or origin is int):  #254 (line in Coconut source)
        _coconut_case_match_check_0 = False  #254 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            assert origin is T.Any or origin is int  #254 (line in Coconut source)
        return _coconut_tail_call(Gen, lambda n, r: r.randint(-n, n))  #255 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #256 (line in Coconut source)
        _coconut_case_match_check_0 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is float):  #256 (line in Coconut source)
            _coconut_case_match_check_0 = False  #256 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                assert origin is float  #256 (line in Coconut source)
            return _coconut_tail_call(Gen, lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #257 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #258 (line in Coconut source)
        _coconut_case_match_check_0 = True  #258 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is bool):  #258 (line in Coconut source)
            _coconut_case_match_check_0 = False  #258 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                assert origin is bool  #258 (line in Coconut source)
            return _coconut_tail_call(Gen, lambda _, r: r.random() < 0.5)  #259 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #260 (line in Coconut source)
        _coconut_case_match_check_0 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is str):  #260 (line in Coconut source)
            _coconut_case_match_check_0 = False  #260 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                assert origin is str  #260 (line in Coconut source)
            return _coconut_tail_call(Gen, lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #261 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #262 (line in Coconut source)
        _coconut_case_match_check_0 = True  #262 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is type(None) or tp is None):  #262 (line in Coconut source)
            _coconut_case_match_check_0 = False  #262 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                assert origin is type(None) or tp is None  #262 (line in Coconut source)
            return _coconut_tail_call(Gen.__pure__, None)  #263 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #264 (line in Coconut source)
        _coconut_case_match_check_0 = True  #264 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is T.Union):  #264 (line in Coconut source)
            _coconut_case_match_check_0 = False  #264 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                assert origin is T.Union  #264 (line in Coconut source)
            return _coconut_tail_call(oneof, [arbitrary(a) for a in args])  #265 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
        _coconut_case_match_check_0 = True  #266 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is tuple and len(args) == 2 and args[1] is Ellipsis):  #266 (line in Coconut source)
            _coconut_case_match_check_0 = False  #266 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                assert origin is tuple and len(args) == 2 and args[1] is Ellipsis  #266 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(args[0])))  #267 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #268 (line in Coconut source)
        _coconut_case_match_check_0 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is tuple):  #268 (line in Coconut source)
            _coconut_case_match_check_0 = False  #268 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                assert origin is tuple  #268 (line in Coconut source)
            return _coconut_tail_call(Gen, lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #269 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #270 (line in Coconut source)
        _coconut_case_match_check_0 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #270 (line in Coconut source)
            _coconut_case_match_check_0 = False  #270 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                assert origin in (list, _abc.Sequence, _abc.Iterable)  #270 (line in Coconut source)
            return _coconut_tail_call(listOf, arbitrary(args[0] if args else int))  #271 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #272 (line in Coconut source)
        _coconut_case_match_check_0 = True  #272 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin in (frozenset, set, _abc.Set)):  #272 (line in Coconut source)
            _coconut_case_match_check_0 = False  #272 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                assert origin in (frozenset, set, _abc.Set)  #272 (line in Coconut source)
            return (fmap)(origin if origin in (frozenset, set) else frozenset, listOf(arbitrary(args[0] if args else int)))  #273 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #276 (line in Coconut source)
        _coconut_case_match_check_0 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin in (dict, _abc.Mapping)):  #276 (line in Coconut source)
            _coconut_case_match_check_0 = False  #276 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                assert origin in (dict, _abc.Mapping)  #276 (line in Coconut source)
            return (fmap)(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  #277 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
        _coconut_case_match_check_0 = True  #278 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is Maybe or origin is Just):  #278 (line in Coconut source)
            _coconut_case_match_check_0 = False  #278 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                assert origin is Maybe or origin is Just  #278 (line in Coconut source)
            return _coconut_tail_call(frequency, [(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #279 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
        _coconut_case_match_check_0 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_0 and not (origin is Either):  #280 (line in Coconut source)
            _coconut_case_match_check_0 = False  #280 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                assert origin is Either  #280 (line in Coconut source)
            return _coconut_tail_call(oneof, [(fmap)(Left, arbitrary(args[0] if args else int)), (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #281 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
        _coconut_case_match_check_0 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_0 and not (hasattr(origin, "_fields")):  #287 (line in Coconut source)
            _coconut_case_match_check_0 = False  #287 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                assert hasattr(origin, "_fields")  #287 (line in Coconut source)
            return _coconut_tail_call(_arbitrary_data, origin)  #288 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut.match_must_be_total(_coconut_case_match_to_0)  #253 (line in Coconut source)
            _coconut.match_unhandled(_coconut_case_match_to_0)  #253 (line in Coconut source)

    raise TypeError("no Arbitrary instance for " + repr(tp))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #242 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen:  #292 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #295 (line in Coconut source)
    return _coconut_tail_call(vectorOf, k, arbitrary(tp))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #292 (line in Coconut source)


def _quot2(i: int) -> int:  #299 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #299 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #303 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #307 (line in Coconut source)
    return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #303 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #311 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)), lambda: (x / 2**k for k in range(1, 8))))))  #313 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #311 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #320 (line in Coconut source)
    if (isinstance)(xs, str):  #321 (line in Coconut source)
        return y  #321 (line in Coconut source)
    return _coconut_tail_call(type(xs), (y,))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #320 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #324 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #329 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #331 (line in Coconut source)
    _coconut_where_removals_0 = (xs[:i] + xs[i + k:] for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0)) for i in range(0, _coconut_where_n_0 - k + 1, k))  #332 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (xs[:i] + _single(xs, y) + xs[i + 1:] for i, x in enumerate(xs) for y in shrink_elem(x))  #337 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #324 (line in Coconut source)


def _shrink_tuple(shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]) -> T.Iterator[T.Any]:  #344 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #344 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #350 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #354 (line in Coconut source)
    origin, args = type_parts(tp)  #355 (line in Coconut source)
    if hasattr(x, "__shrink__"):  #356 (line in Coconut source)
        return _coconut_tail_call(x.__shrink__, *args)  #357 (line in Coconut source)
    _coconut_case_match_to_1 = origin  #358 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #359 (line in Coconut source)
    _coconut_case_match_check_1 = True  #359 (line in Coconut source)
    if _coconut_case_match_check_1 and not (origin is bool):  #359 (line in Coconut source)
        _coconut_case_match_check_1 = False  #359 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #359 (line in Coconut source)
        if TYPE_CHECKING:  #359 (line in Coconut source)
            assert origin is bool  #359 (line in Coconut source)
        return [False,] if x else []  #360 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #361 (line in Coconut source)
        _coconut_case_match_check_1 = True  #361 (line in Coconut source)
        if _coconut_case_match_check_1 and not (origin is int or origin is T.Any and (isinstance)(x, int)):  #361 (line in Coconut source)
            _coconut_case_match_check_1 = False  #361 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                assert origin is int or origin is T.Any and (isinstance)(x, int)  #361 (line in Coconut source)
            if (isinstance)(x, bool):  #362 (line in Coconut source)
                return []  #362 (line in Coconut source)
            return _coconut_tail_call(shrinkIntegral, x)  #362 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #363 (line in Coconut source)
        _coconut_case_match_check_1 = True  #363 (line in Coconut source)
        if _coconut_case_match_check_1 and not (origin is float):  #363 (line in Coconut source)
            _coconut_case_match_check_1 = False  #363 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                assert origin is float  #363 (line in Coconut source)
            return _coconut_tail_call(_shrink_float, x)  #364 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #365 (line in Coconut source)
        _coconut_case_match_check_1 = True  #365 (line in Coconut source)
        if _coconut_case_match_check_1 and not (origin is str):  #365 (line in Coconut source)
            _coconut_case_match_check_1 = False  #365 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                assert origin is str  #365 (line in Coconut source)
            return _coconut_tail_call(shrinkList, lambda c: ["a",] if c != "a" else [], x)  #366 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut.match_must_be_total(_coconut_case_match_to_1)  #358 (line in Coconut source)
            _coconut.match_unhandled(_coconut_case_match_to_1)  #358 (line in Coconut source)

    return _coconut_tail_call(_shrink_structure, origin, args, x)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #350 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _shrink_structure(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #370 (line in Coconut source)
    _coconut_case_match_to_2 = origin  #371 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #372 (line in Coconut source)
    _coconut_case_match_check_2 = True  #372 (line in Coconut source)
    if _coconut_case_match_check_2 and not (origin is T.Union):  #372 (line in Coconut source)
        _coconut_case_match_check_2 = False  #372 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            assert origin is T.Union  #372 (line in Coconut source)
        return next((shrink(a, x) for a in args if _matches(a, x)), [])  #373 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #374 (line in Coconut source)
        _coconut_case_match_check_2 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is tuple and len(args) == 2 and args[1] is Ellipsis):  #374 (line in Coconut source)
            _coconut_case_match_check_2 = False  #374 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                assert origin is tuple and len(args) == 2 and args[1] is Ellipsis  #374 (line in Coconut source)
            return _coconut_tail_call(shrinkList, _coconut_partial(shrink, args[0]), x)  #375 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #376 (line in Coconut source)
        _coconut_case_match_check_2 = True  #376 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is tuple):  #376 (line in Coconut source)
            _coconut_case_match_check_2 = False  #376 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #376 (line in Coconut source)
            if TYPE_CHECKING:  #376 (line in Coconut source)
                assert origin is tuple  #376 (line in Coconut source)
            return _coconut_tail_call(_shrink_tuple, [_coconut_partial(shrink, a) for a in args], x)  #377 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #378 (line in Coconut source)
        _coconut_case_match_check_2 = True  #378 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #378 (line in Coconut source)
            _coconut_case_match_check_2 = False  #378 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                assert origin in (list, _abc.Sequence, _abc.Iterable)  #378 (line in Coconut source)
            return _coconut_tail_call(shrinkList, _coconut_partial(shrink, args[0] if args else int), x)  #379 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #380 (line in Coconut source)
        _coconut_case_match_check_2 = True  #380 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in (frozenset, set, _abc.Set)):  #380 (line in Coconut source)
            _coconut_case_match_check_2 = False  #380 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                assert origin in (frozenset, set, _abc.Set)  #380 (line in Coconut source)
            return (fmap)(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #381 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #382 (line in Coconut source)
        _coconut_case_match_check_2 = True  #382 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in (dict, _abc.Mapping)):  #382 (line in Coconut source)
            _coconut_case_match_check_2 = False  #382 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                assert origin in (dict, _abc.Mapping)  #382 (line in Coconut source)
            return (fmap)(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #383 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #384 (line in Coconut source)
        _coconut_case_match_check_2 = True  #384 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is Maybe or origin is Just):  #384 (line in Coconut source)
            _coconut_case_match_check_2 = False  #384 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                assert origin is Maybe or origin is Just  #384 (line in Coconut source)
            return [nothing,] + [Just(y) for y in shrink(args[0] if args else int, x.x)] if (isinstance)(x, Just) else []  #385 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #386 (line in Coconut source)
        _coconut_case_match_check_2 = True  #386 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is Either):  #386 (line in Coconut source)
            _coconut_case_match_check_2 = False  #386 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #386 (line in Coconut source)
            if TYPE_CHECKING:  #386 (line in Coconut source)
                assert origin is Either  #386 (line in Coconut source)
            return ([Left(y) for y in shrink(args[0] if args else int, x.x)] if (isinstance)(x, Left) else [Right(y) for y in shrink(args[1] if len(args) > 1 else int, x.x)])  #387 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #392 (line in Coconut source)
        _coconut_case_match_check_2 = True  #392 (line in Coconut source)
        if _coconut_case_match_check_2 and not (hasattr(origin, "_fields") and (isinstance)(x, origin)):  #392 (line in Coconut source)
            _coconut_case_match_check_2 = False  #392 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                assert hasattr(origin, "_fields") and (isinstance)(x, origin)  #392 (line in Coconut source)
            return (fmap)(lambda xs: T.cast(T.Any, origin)(*xs), _shrink_tuple([_coconut_partial(shrink, a) for a in _data_fields(origin)], tuple(x)))  #393 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut.match_must_be_total(_coconut_case_match_to_2)  #371 (line in Coconut source)
            _coconut.match_unhandled(_coconut_case_match_to_2)  #371 (line in Coconut source)

    return []  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_structure)  #370 (line in Coconut source)


def _matches(tp: T.Any, x: T.Any) -> bool:  #399 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #400 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #399 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #406 (line in Coconut source)
if TYPE_CHECKING:  #406 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #406 (line in Coconut source)
        __match_args__ = ('getPositive',)  #406 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_0'):  #406 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #406 (line in Coconut source)
        @_coconut.property  #406 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_0':  #406 (line in Coconut source)
            raise _coconut.NotImplementedError()  #406 (line in Coconut source)
else:  #406 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #406 (line in Coconut source)
        __slots__ = ()  #406 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #406 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #410 (line in Coconut source)

    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ('getPositive',)  #406 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)

    @classmethod  #412 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #413 (line in Coconut source)
        return (fmap)(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #414 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #416 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #417 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #420 (line in Coconut source)
if TYPE_CHECKING:  #420 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #420 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #420 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_1'):  #420 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #420 (line in Coconut source)
        @_coconut.property  #420 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_1':  #420 (line in Coconut source)
            raise _coconut.NotImplementedError()  #420 (line in Coconut source)
else:  #420 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #420 (line in Coconut source)
        __slots__ = ()  #420 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #420 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #423 (line in Coconut source)

    __slots__ = ()  #420 (line in Coconut source)
    _coconut_is_data = True  #420 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #420 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #420 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #420 (line in Coconut source)
    def __eq__(self, other):  #420 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #420 (line in Coconut source)
    def __hash__(self):  #420 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #420 (line in Coconut source)
    if not TYPE_CHECKING:  #420 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #420 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #420 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #420 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #420 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #420 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #420 (line in Coconut source)

    @classmethod  #425 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #426 (line in Coconut source)
        return (fmap)(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #427 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #429 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #430 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #433 (line in Coconut source)
if TYPE_CHECKING:  #433 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #433 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #433 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_2'):  #433 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #433 (line in Coconut source)
        @_coconut.property  #433 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_2':  #433 (line in Coconut source)
            raise _coconut.NotImplementedError()  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #433 (line in Coconut source)
        __slots__ = ()  #433 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #433 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #436 (line in Coconut source)

    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)

    @classmethod  #438 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #439 (line in Coconut source)
        return (fmap)(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #440 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #442 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #443 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #446 (line in Coconut source)
if TYPE_CHECKING:  #446 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #446 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #446 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_3]'):  #446 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #446 (line in Coconut source)
        @_coconut.property  #446 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_3]':  #446 (line in Coconut source)
            raise _coconut.NotImplementedError()  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #446 (line in Coconut source)
        __slots__ = ()  #446 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #446 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #450 (line in Coconut source)

    __slots__ = ()  #446 (line in Coconut source)
    _coconut_is_data = True  #446 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #446 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #446 (line in Coconut source)
    def __eq__(self, other):  #446 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #446 (line in Coconut source)
    def __hash__(self):  #446 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #446 (line in Coconut source)
    if not TYPE_CHECKING:  #446 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #446 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #446 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #446 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #446 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #446 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #446 (line in Coconut source)

    @classmethod  #452 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #453 (line in Coconut source)
        return (fmap)(NonEmptyList, listOf1(arbitrary(tp)))  #454 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #456 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #457 (line in Coconut source)


# Properties:



class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]')])):  #463 (line in Coconut source)
    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error')  #463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error,) = _coconut.data_field_getters(5)  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)
    def __new__(cls, ok: _coconut.typing.Optional[bool], args: T.Tuple[str, ...]=(), labels: T.Tuple[str, ...]=(), messages: T.Tuple[str, ...]=(), error: _coconut.typing.Optional[BaseException]=None):  #463 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error))  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #463 (line in Coconut source)



class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #472 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
    _coconut_is_data = True  #472 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #472 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #472 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #472 (line in Coconut source)
    def __eq__(self, other):  #472 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #472 (line in Coconut source)
    def __hash__(self):  #472 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #472 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #472 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #472 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #472 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #472 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #472 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #472 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #472 (line in Coconut source)
    if not TYPE_CHECKING:  #472 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #472 (line in Coconut source)



class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]'), ("max_success", '_coconut.typing.Optional[int]')])):  #475 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #479 (line in Coconut source)
    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ('rose', 'max_success')  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose, max_success,) = _coconut.data_field_getters(2)  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)
    def __new__(cls, rose: _coconut.typing.Callable[[int, _random.Random], _Rose], max_success: _coconut.typing.Optional[int]=None):  #475 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rose, max_success))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #475 (line in Coconut source)

    def __repr__(self) -> str:  #480 (line in Coconut source)
        return "<Property>"  #480 (line in Coconut source)



@_coconut_tco  #483 (line in Coconut source)
def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #483 (line in Coconut source)
    return _coconut_tail_call(_Rose, _Outcome(ok))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #483 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #487 (line in Coconut source)
    try:  #488 (line in Coconut source)
        result = func()  #489 (line in Coconut source)
    except Exception as err:  #490 (line in Coconut source)
        return _coconut_tail_call(_Rose, _Outcome(False, error=err))  #491 (line in Coconut source)
    return _coconut_tail_call(property(result).rose, n, r)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #487 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #495 (line in Coconut source)
    import inspect  #496 (line in Coconut source)
    hints = T.get_type_hints(func)  #497 (line in Coconut source)
    return [hints.get(p.name, T.Any) for p in inspect.signature(func).parameters.values() if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #495 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def _function_property(func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()) -> Property:  #505 (line in Coconut source)
    if not types:  #508 (line in Coconut source)
        return _coconut_tail_call(Property, lambda n, r: _call_rose(lambda: func(*args), n, r))  #508 (line in Coconut source)
    return _coconut_tail_call(forAllShrink, arbitrary(types[0]), _coconut_partial(shrink, types[0]), lambda x: _function_property(func, types[1:], args + (x,)))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #505 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def property(prop: T.Any) -> Property:  #515 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None (success), or a function
    --  whose parameters are annotated with the types to generate; a
    --  function that raises (e.g. on a failed assert) fails
    """  #521 (line in Coconut source)
    _coconut_case_match_to_3 = prop  #522 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #523 (line in Coconut source)
    _coconut_match_temp_0 = Property  #523 (line in Coconut source)
    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #523 (line in Coconut source)
    _coconut_case_match_check_3 = True  #523 (line in Coconut source)
    if _coconut_case_match_check_3:  #523 (line in Coconut source)
        _coconut_case_match_check_3 = False  #523 (line in Coconut source)
        if not _coconut_case_match_check_3:  #523 (line in Coconut source)
            if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_3, Property)):  #523 (line in Coconut source)
                if TYPE_CHECKING:  #523 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_case_match_to_3  #523 (line in Coconut source)
                else:  #523 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #523 (line in Coconut source)
                _coconut_case_match_check_3 = True  #523 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #523 (line in Coconut source)
            if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_3, Property)):  #523 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_self_match(Property, _coconut_case_match_to_3)  # type: _coconut.bool  #523 (line in Coconut source)
                _coconut_match_temp_4 = _coconut.getattr(Property, '__match_args__', ())  #523 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.tuple(_coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_4[i]) for i in _coconut.range(0, _coconut.len(_coconut_match_temp_4)))  #523 (line in Coconut source)
                _coconut_case_match_check_3 = True  #523 (line in Coconut source)
            if _coconut_case_match_check_3:  #523 (line in Coconut source)
                _coconut_case_match_check_3 = False  #523 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #523 (line in Coconut source)
                    if _coconut_match_temp_3:  #523 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #523 (line in Coconut source)

                if not _coconut_case_match_check_3:  #523 (line in Coconut source)
                    if not _coconut_match_temp_3:  #523 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(Property, '__match_args__', ())  # type: _coconut.typing.Any  #523 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple):  #523 (line in Coconut source)
                            raise _coconut.TypeError("Property.__match_args__ must be a tuple")  #523 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_6) < 0:  #523 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Property' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #523 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #523 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #523 (line in Coconut source)
        return prop  #524 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #525 (line in Coconut source)
        _coconut_case_match_check_3 = True  #525 (line in Coconut source)
        if _coconut_case_match_check_3:  #525 (line in Coconut source)
            _coconut_case_match_check_3 = False  #525 (line in Coconut source)
            if not _coconut_case_match_check_3:  #525 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, bool):  #525 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_self_match(bool, _coconut_case_match_to_3)  # type: _coconut.bool  #525 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #525 (line in Coconut source)
                if _coconut_case_match_check_3:  #525 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #525 (line in Coconut source)
                    if not _coconut_case_match_check_3:  #525 (line in Coconut source)
                        if _coconut_match_temp_7:  #525 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #525 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #525 (line in Coconut source)
                        if not _coconut_match_temp_7:  #525 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #525 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #525 (line in Coconut source)
                                raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #525 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) < 0:  #525 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #525 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #525 (line in Coconut source)



            if not _coconut_case_match_check_3:  #525 (line in Coconut source)
                if _coconut_case_match_to_3 is None:  #525 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #525 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #525 (line in Coconut source)
            return _coconut_tail_call(Property, const(_bool_rose(prop is not False)))  #526 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #527 (line in Coconut source)
        _coconut_case_match_check_3 = True  #527 (line in Coconut source)
        if _coconut_case_match_check_3 and not (callable(prop)):  #527 (line in Coconut source)
            _coconut_case_match_check_3 = False  #527 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #527 (line in Coconut source)
            if TYPE_CHECKING:  #527 (line in Coconut source)
                assert callable(prop)  #527 (line in Coconut source)
            return _coconut_tail_call(_function_property, prop, _param_types(prop))  #528 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #522 (line in Coconut source)
        if TYPE_CHECKING:  #522 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Property):  #522 (line in Coconut source)
                _coconut.match_already_handled()  #522 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, bool):  #522 (line in Coconut source)
                _coconut.match_already_handled()  #522 (line in Coconut source)
            elif _coconut_case_match_to_3 is None:  #522 (line in Coconut source)
                _coconut.match_already_handled()  #522 (line in Coconut source)
            else:  #522 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #522 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #522 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #515 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #532 (line in Coconut source)
    return _coconut_tail_call(rose._replace, outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #532 (line in Coconut source)


def _rose_for(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, seed: int, x: T.Any,) -> _Rose:  #536 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #544 (line in Coconut source)
    _coconut_where_tagged_0 = _map_rose(_coconut_partial(_with_arg, show_arg(x)), _call_rose(lambda: func(x), n, _random.Random(seed)))  #546 (line in Coconut source)


    return _coconut_where_tagged_0._replace(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #536 (line in Coconut source)


def _for_all_rose(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, r: _random.Random) -> _Rose:  #549 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #558 (line in Coconut source)


    return _rose_for(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #549 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def forAllShrinkShow(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #561 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #569 (line in Coconut source)
    return _coconut_tail_call(Property, _coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #561 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def forAllShrink(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #573 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #578 (line in Coconut source)
    return _coconut_tail_call(forAllShrinkShow, gen, shrinker, show, func)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #573 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #582 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #586 (line in Coconut source)
    return _coconut_tail_call(forAllShrink, gen, const(()), func)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #582 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #590 (line in Coconut source)
    return _coconut_tail_call(func(rose)._replace, children=lambda: (_map_rose(func, c) for c in rose.children()))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #590 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #594 (line in Coconut source)
    return _coconut_tail_call(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))), property(prop))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #594 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #598 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #602 (line in Coconut source)
    if cond:  #603 (line in Coconut source)
        return _coconut_tail_call(property, prop)  #603 (line in Coconut source)
    return _coconut_tail_call(Property, const(_bool_rose(None)))  #603 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #598 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #609 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #613 (line in Coconut source)
    return _coconut_tail_call(implies, cond, prop)  #614 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #609 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #620 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #624 (line in Coconut source)
    return _coconut_tail_call(counterexample, show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #620 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #628 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #632 (line in Coconut source)
    return _coconut_tail_call(_map_property, lambda rose: rose._replace(outcome=rose.outcome._replace(messages=rose.outcome.messages + (msg,))), prop)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #628 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #636 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #640 (line in Coconut source)
    return _coconut_tail_call(_map_property, lambda rose: rose._replace(outcome=rose.outcome._replace(labels=rose.outcome.labels + (name,))), prop)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #636 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #644 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #647 (line in Coconut source)
    return _coconut_tail_call(label, show(x), prop)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #651 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #654 (line in Coconut source)
    if cond:  #655 (line in Coconut source)
        return _coconut_tail_call(label, name, prop)  #655 (line in Coconut source)
    return _coconut_tail_call(property, prop)  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #651 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #658 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #661 (line in Coconut source)
    return _coconut_tail_call(_map_property, _coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #658 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #665 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #668 (line in Coconut source)
    return _coconut_tail_call(property(prop)._replace, max_success=n)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #665 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def once(prop: T.Any) -> Property:  #672 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #675 (line in Coconut source)
    return _coconut_tail_call(withMaxSuccess, 1, prop)  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #672 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #679 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #684 (line in Coconut source)


    return (_Rose(_Outcome(None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True, labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)))) if (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #679 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #687 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #691 (line in Coconut source)
    return _coconut_tail_call(Property, _coconut_partial(_conjoin_rose, [property(p) for p in props]))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #687 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #695 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #697 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #695 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #700 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #704 (line in Coconut source)
    return _coconut_tail_call(Property, _coconut_partial(_disjoin_rose, [property(p) for p in props]))  #705 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #700 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]')])):  #711 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000)
    """  #722 (line in Coconut source)


    __slots__ = ()  #711 (line in Coconut source)
    _coconut_is_data = True  #711 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed')  #711 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #711 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #711 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #711 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #711 (line in Coconut source)
    def __eq__(self, other):  #711 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #711 (line in Coconut source)
    def __hash__(self):  #711 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #711 (line in Coconut source)
    if not TYPE_CHECKING:  #711 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #711 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #711 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #711 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #711 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed,) = _coconut.data_field_getters(6)  #711 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #711 (line in Coconut source)
    def __new__(cls, maxSuccess: int=100, maxDiscardRatio: int=10, maxSize: int=100, maxShrinks: int=1000, chatty: bool=True, seed: _coconut.typing.Optional[int]=None):  #711 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed))  #711 (line in Coconut source)
    if not TYPE_CHECKING:  #711 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #711 (line in Coconut source)

stdArgs = Args()  #725 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #728 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #731 (line in Coconut source)
    __slots__ = ()  #728 (line in Coconut source)
    if not TYPE_CHECKING:  #728 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure')  #728 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #728 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str')]), _coconut.union_variant):  #732 (line in Coconut source)
    __slots__ = ()  #732 (line in Coconut source)
    _coconut_is_data = True  #732 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output')  #732 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #732 (line in Coconut source)
    def __eq__(self, other):  #732 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #732 (line in Coconut source)
    def __hash__(self):  #732 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #732 (line in Coconut source)
    if not TYPE_CHECKING:  #732 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #732 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #732 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #732 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #732 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output,) = _coconut.data_field_getters(3)  #732 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #732 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #733 (line in Coconut source)
    __slots__ = ()  #733 (line in Coconut source)
    _coconut_is_data = True  #733 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #733 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #733 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #733 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #733 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #733 (line in Coconut source)
    def __eq__(self, other):  #733 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #733 (line in Coconut source)
    def __hash__(self):  #733 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #733 (line in Coconut source)
    if not TYPE_CHECKING:  #733 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #733 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #733 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #733 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #733 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #733 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #733 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str')]), _coconut.union_variant):  #734 (line in Coconut source)
    __slots__ = ()  #734 (line in Coconut source)
    _coconut_is_data = True  #734 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output')  #734 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #734 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #734 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #734 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #734 (line in Coconut source)
    def __eq__(self, other):  #734 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #734 (line in Coconut source)
    def __hash__(self):  #734 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #734 (line in Coconut source)
    if not TYPE_CHECKING:  #734 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #734 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #734 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #734 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #734 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output,) = _coconut.data_field_getters(6)  #734 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #734 (line in Coconut source)



if TYPE_CHECKING:  #728 (line in Coconut source)
    Result = Success | GaveUp | Failure  #728 (line in Coconut source)
else:  #728 (line in Coconut source)
    Result = _coconut_union_Result  #728 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #744 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #747 (line in Coconut source)
    return (isinstance)(result, Success)  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #744 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #751 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #751 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #755 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #757 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #755 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #760 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #760 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #764 (line in Coconut source)
    return _coconut_tail_call("".join, ("\n" + str(round(100 * k / passed)) + "% " + name for name, k in sorted(labels.items(), key=lambda item: (-item[1], item[0]))))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #764 (line in Coconut source)


def _failure(tests: int, rose: _Rose, args: Args) -> Result:  #771 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, args.maxShrinks)  #773 (line in Coconut source)
    _coconut_where_failed_0 = _coconut_where_final_0.outcome  #774 (line in Coconut source)
    _coconut_where_reason_0 = "Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)  #775 (line in Coconut source)
    _coconut_where_output_0 = ("*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(tests, "test") + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):" + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #776 (line in Coconut source)


    return Failure(tests, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0)  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #771 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("result", '_coconut.typing.Optional[Result]')])):  #783 (line in Coconut source)
    __slots__ = ()  #783 (line in Coconut source)
    _coconut_is_data = True  #783 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'result')  #783 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #783 (line in Coconut source)
    def __eq__(self, other):  #783 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #783 (line in Coconut source)
    def __hash__(self):  #783 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #783 (line in Coconut source)
    if not TYPE_CHECKING:  #783 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #783 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #783 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #783 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #783 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, result,) = _coconut.data_field_getters(4)  #783 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #783 (line in Coconut source)
    def __new__(cls, passed: int=0, discarded: int=0, labels: T.Dict[str, int]={}, result: _coconut.typing.Optional[Result]=None):  #783 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, result))  #783 (line in Coconut source)
    if not TYPE_CHECKING:  #783 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #783 (line in Coconut source)



@_coconut_tco  #786 (line in Coconut source)
def _test_once(args: Args, p: Property, max_success: int, rng: _random.Random, run: _Run) -> _Run:  #786 (line in Coconut source)
    """Run one more test case, returning the new state of the run."""  #787 (line in Coconut source)
    if run.passed >= max_success:  #788 (line in Coconut source)
        return _coconut_tail_call(run._replace, result=Success(run.passed, dict(run.labels), "+++ OK, passed " + _plural(run.passed, "test") + ("." if not run.labels else ":" + _label_lines(run.labels, run.passed))))  #789 (line in Coconut source)
    if run.discarded >= args.maxDiscardRatio * max_success:  #798 (line in Coconut source)
        return _coconut_tail_call(run._replace, result=GaveUp(run.passed, run.discarded, "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(run.discarded) + " discarded tests."))  #799 (line in Coconut source)
    rose = p.rose(min(args.maxSize, (run.passed * args.maxSize) // max_success + run.discarded // 10), rng)  #808 (line in Coconut source)
    if rose.outcome.ok is None:  #809 (line in Coconut source)
        return _coconut_tail_call(run._replace, discarded=run.discarded + 1)  #810 (line in Coconut source)
    if rose.outcome.ok:  #811 (line in Coconut source)
        return _coconut_tail_call(run._replace, passed=run.passed + 1, labels=reduce(lambda labels, name: labels | {name: labels.get(name, 0) + 1}, rose.outcome.labels, run.labels))  #812 (line in Coconut source)
    return _coconut_tail_call(run._replace, result=_failure(run.passed + 1, rose, args))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_once)  #786 (line in Coconut source)


def _check(args: Args, prop: T.Any) -> Result:  #821 (line in Coconut source)
    _coconut_where_p_0 = property(prop)  #823 (line in Coconut source)


    return (T.cast)(Result, (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None, iterate(_coconut_partial(_test_once, args, _coconut_where_p_0, (args.maxSuccess if (__coconut_none_coalesce_2__ := _coconut_where_p_0.max_success) is None else __coconut_none_coalesce_2__), _random.Random(args.seed)), _Run()))), (0))).result)  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #821 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #826 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #826 (line in Coconut source)


@_coconut_tco  #830 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO:  #830 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #833 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _report(args, _check(args, prop)))  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #830 (line in Coconut source)


@_coconut_tco  #837 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO:  #837 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #840 (line in Coconut source)
    return _coconut_tail_call(quickCheckWithResult, stdArgs, prop)  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #837 (line in Coconut source)


def quickCheckWith(args: Args, prop: T.Any) -> IO:  #844 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #847 (line in Coconut source)
    return (fmap)(const(()), quickCheckWithResult(args, prop))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #844 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO:  #851 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #856 (line in Coconut source)
    return _coconut_tail_call(quickCheckWith, stdArgs, prop)  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #851 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #860 (line in Coconut source)
    result = _check(args, prop)  #861 (line in Coconut source)
    if not isSuccess(result):  #862 (line in Coconut source)
        raise AssertionError(result.output)  #863 (line in Coconut source)
    return ()  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #860 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #867 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #872 (line in Coconut source)
    return _coconut_tail_call(_assert_property, args, prop)  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #867 (line in Coconut source)


__all__ = ["Gen", "asGen", "choose", "elements", "oneof", "frequency", "sized", "getSize", "resize", "scale", "vectorOf", "listOf", "listOf1", "suchThat", "suchThatMaybe", "sublistOf", "shuffle", "generate", "sample_", "sample", "arbitrary", "vector", "shrinkIntegral", "shrinkList", "shrink", "Positive", "NonNegative", "NonZero", "NonEmptyList", "Property", "property", "forAllShrinkShow", "forAllShrink", "forAll", "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d", "counterexample", "label", "collect", "classify", "noShrinking", "withMaxSuccess", "once", "conjoin", "disjoin", "Args", "stdArgs", "Result", "Success", "GaveUp", "Failure", "isSuccess", "quickCheckWithResult", "quickCheckResult", "quickCheckWith", "quickCheck", "assertProperty"]  #876 (line in Coconut source)
