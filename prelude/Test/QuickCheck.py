#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa646db90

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

from prelude.base.classes import asTypeOf  #32 (line in Coconut source)
from prelude.base.classes import fmap  #32 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.show import show  #34 (line in Coconut source)
from prelude.base.io import IO  #35 (line in Coconut source)


# Generators:


class Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], T.Any]')])):  #41 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #45 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('run',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #47 (line in Coconut source)
        return _coconut_tail_call(Gen, const(x))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Gen:  #49 (line in Coconut source)
        return _coconut_tail_call(Gen, lambda n, r: func(self.run(n, r)))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __bind__(self, func: T.Any) -> Gen:  #52 (line in Coconut source)
        return _coconut_tail_call(Gen, lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return "<Gen>"  #55 (line in Coconut source)



@_coconut_tco  #58 (line in Coconut source)
def asGen(g: T.Any) -> Gen:  #58 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #62 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), g, Gen.__pure__(None))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #58 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen:  #66 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #70 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #72 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def elements(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #75 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #78 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: r.choice(xs))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def oneof(gens: _coconut.typing.Sequence[Gen]) -> Gen:  #82 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #85 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: asGen(r.choice(gens)).run(n, r))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def frequency(weighted: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Gen])]) -> Gen:  #89 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #93 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[int], Gen]) -> Gen:  #97 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #100 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: asGen(func(n)).run(n, r))  #101 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #97 (line in Coconut source)


getSize: Gen = Gen(lambda n, _: n)  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def resize(n: int, g: Gen) -> Gen:  #108 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #111 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: g.run(n, r))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def scale(func: _coconut.typing.Callable[[int], int], g: Gen) -> Gen:  #115 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #118 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: g.run(func(n), r))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def vectorOf(k: int, g: Gen) -> Gen:  #122 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #125 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: [g.run(n, r) for _ in range(k)])  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def listOf(g: Gen) -> Gen:  #129 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #133 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def listOf1(g: Gen) -> Gen:  #137 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #141 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #137 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #145 (line in Coconut source)
    return ((next)((filter)(pred, (fmap)(lambda k: g.run(k, r), iterate(lambda k: k + 1, n)))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #145 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def suchThat(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool]) -> Gen:  #154 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #158 (line in Coconut source)
    return _coconut_tail_call(Gen, _coconut_partial(_such_that, g, pred))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def suchThatMaybe(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool]) -> Gen:  #162 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #166 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: ((_coconut_complex_partial(next, {1: nothing}, 2, ()))((fmap)(Just, (filter)(pred, (fmap)(lambda k: g.run(k, r), range(n, 2 * n + 20)))))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #162 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def sublistOf(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #176 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #179 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: [x for x in xs if r.random() < 0.5])  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def shuffle(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #183 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #186 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda _, r: r.sample(list(xs), len(xs)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def generate(g: Gen) -> IO:  #190 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #194 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: g.run(30, _random.Random()))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def sample_(g: Gen) -> IO:  #198 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #202 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _sample(g, _random.Random()))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #198 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #206 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #206 (line in Coconut source)


def sample(g: Gen) -> IO:  #210 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #214 (line in Coconut source)
    return (fmap)(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #215 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #210 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #224 (line in Coconut source)
    if r.random() < 0.9:  #225 (line in Coconut source)
        return _coconut_tail_call(r.choice, _chars)  #225 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #224 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #228 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #229 (line in Coconut source)
        return _coconut_tail_call(T.get_type_hints, cls)  #229 (line in Coconut source)
    return {}  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #228 (line in Coconut source)


def _data_fields(cls: T.Any) -> T.List[T.Any]:  #232 (line in Coconut source)
    _coconut_where_hints_0 = _type_hints(cls)  #234 (line in Coconut source)


    return [_coconut_where_hints_0.get(name, T.Any) for name in cls._fields]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_fields)  #232 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _arbitrary_data(cls: T.Any) -> Gen:  #237 (line in Coconut source)
    return _coconut_tail_call(Gen, lambda n, r: cls(*(arbitrary(tp).run(n, r) for tp in _data_fields(cls))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #237 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def arbitrary(tp: T.Any=int) -> Gen:  #241 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #248 (line in Coconut source)
    origin: T.Any = T.get_origin(tp) or tp  #249 (line in Coconut source)
    args = T.get_args(tp)  #250 (line in Coconut source)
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


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #241 (line in Coconut source)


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
    origin: T.Any = T.get_origin(tp) or tp  #355 (line in Coconut source)
    args = T.get_args(tp)  #356 (line in Coconut source)
    if hasattr(x, "__shrink__"):  #357 (line in Coconut source)
        return _coconut_tail_call(x.__shrink__, *args)  #358 (line in Coconut source)
    _coconut_case_match_to_1 = origin  #359 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #360 (line in Coconut source)
    _coconut_case_match_check_1 = True  #360 (line in Coconut source)
    if _coconut_case_match_check_1 and not (origin is bool):  #360 (line in Coconut source)
        _coconut_case_match_check_1 = False  #360 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #360 (line in Coconut source)
        if TYPE_CHECKING:  #360 (line in Coconut source)
            assert origin is bool  #360 (line in Coconut source)
        return [False,] if x else []  #361 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #362 (line in Coconut source)
        _coconut_case_match_check_1 = True  #362 (line in Coconut source)
        if _coconut_case_match_check_1 and not (origin is int or origin is T.Any and (isinstance)(x, int)):  #362 (line in Coconut source)
            _coconut_case_match_check_1 = False  #362 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                assert origin is int or origin is T.Any and (isinstance)(x, int)  #362 (line in Coconut source)
            if (isinstance)(x, bool):  #363 (line in Coconut source)
                return []  #363 (line in Coconut source)
            return _coconut_tail_call(shrinkIntegral, x)  #363 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #364 (line in Coconut source)
        _coconut_case_match_check_1 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_1 and not (origin is float):  #364 (line in Coconut source)
            _coconut_case_match_check_1 = False  #364 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                assert origin is float  #364 (line in Coconut source)
            return _coconut_tail_call(_shrink_float, x)  #365 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #366 (line in Coconut source)
        _coconut_case_match_check_1 = True  #366 (line in Coconut source)
        if _coconut_case_match_check_1 and not (origin is str):  #366 (line in Coconut source)
            _coconut_case_match_check_1 = False  #366 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                assert origin is str  #366 (line in Coconut source)
            return _coconut_tail_call(shrinkList, lambda c: ["a",] if c != "a" else [], x)  #367 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #359 (line in Coconut source)
        if TYPE_CHECKING:  #359 (line in Coconut source)
            _coconut.match_must_be_total(_coconut_case_match_to_1)  #359 (line in Coconut source)
            _coconut.match_unhandled(_coconut_case_match_to_1)  #359 (line in Coconut source)

    return _coconut_tail_call(_shrink_structure, origin, args, x)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #350 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _shrink_structure(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #371 (line in Coconut source)
    _coconut_case_match_to_2 = origin  #372 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #373 (line in Coconut source)
    _coconut_case_match_check_2 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_2 and not (origin is T.Union):  #373 (line in Coconut source)
        _coconut_case_match_check_2 = False  #373 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            assert origin is T.Union  #373 (line in Coconut source)
        return next((shrink(a, x) for a in args if _matches(a, x)), [])  #374 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #375 (line in Coconut source)
        _coconut_case_match_check_2 = True  #375 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is tuple and len(args) == 2 and args[1] is Ellipsis):  #375 (line in Coconut source)
            _coconut_case_match_check_2 = False  #375 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                assert origin is tuple and len(args) == 2 and args[1] is Ellipsis  #375 (line in Coconut source)
            return _coconut_tail_call(shrinkList, _coconut_partial(shrink, args[0]), x)  #376 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #377 (line in Coconut source)
        _coconut_case_match_check_2 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is tuple):  #377 (line in Coconut source)
            _coconut_case_match_check_2 = False  #377 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                assert origin is tuple  #377 (line in Coconut source)
            return _coconut_tail_call(_shrink_tuple, [_coconut_partial(shrink, a) for a in args], x)  #378 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #379 (line in Coconut source)
        _coconut_case_match_check_2 = True  #379 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #379 (line in Coconut source)
            _coconut_case_match_check_2 = False  #379 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                assert origin in (list, _abc.Sequence, _abc.Iterable)  #379 (line in Coconut source)
            return _coconut_tail_call(shrinkList, _coconut_partial(shrink, args[0] if args else int), x)  #380 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #381 (line in Coconut source)
        _coconut_case_match_check_2 = True  #381 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in (frozenset, set, _abc.Set)):  #381 (line in Coconut source)
            _coconut_case_match_check_2 = False  #381 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #381 (line in Coconut source)
            if TYPE_CHECKING:  #381 (line in Coconut source)
                assert origin in (frozenset, set, _abc.Set)  #381 (line in Coconut source)
            return (fmap)(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #382 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #383 (line in Coconut source)
        _coconut_case_match_check_2 = True  #383 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin in (dict, _abc.Mapping)):  #383 (line in Coconut source)
            _coconut_case_match_check_2 = False  #383 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                assert origin in (dict, _abc.Mapping)  #383 (line in Coconut source)
            return (fmap)(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #384 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #385 (line in Coconut source)
        _coconut_case_match_check_2 = True  #385 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is Maybe or origin is Just):  #385 (line in Coconut source)
            _coconut_case_match_check_2 = False  #385 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                assert origin is Maybe or origin is Just  #385 (line in Coconut source)
            return [nothing,] + [Just(y) for y in shrink(args[0] if args else int, x.x)] if (isinstance)(x, Just) else []  #386 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #387 (line in Coconut source)
        _coconut_case_match_check_2 = True  #387 (line in Coconut source)
        if _coconut_case_match_check_2 and not (origin is Either):  #387 (line in Coconut source)
            _coconut_case_match_check_2 = False  #387 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                assert origin is Either  #387 (line in Coconut source)
            return ([Left(y) for y in shrink(args[0] if args else int, x.x)] if (isinstance)(x, Left) else [Right(y) for y in shrink(args[1] if len(args) > 1 else int, x.x)])  #388 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #393 (line in Coconut source)
        _coconut_case_match_check_2 = True  #393 (line in Coconut source)
        if _coconut_case_match_check_2 and not (hasattr(origin, "_fields") and (isinstance)(x, origin)):  #393 (line in Coconut source)
            _coconut_case_match_check_2 = False  #393 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                assert hasattr(origin, "_fields") and (isinstance)(x, origin)  #393 (line in Coconut source)
            return (fmap)(lambda xs: T.cast(T.Any, origin)(*xs), _shrink_tuple([_coconut_partial(shrink, a) for a in _data_fields(origin)], tuple(x)))  #394 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut.match_must_be_total(_coconut_case_match_to_2)  #372 (line in Coconut source)
            _coconut.match_unhandled(_coconut_case_match_to_2)  #372 (line in Coconut source)

    return []  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_structure)  #371 (line in Coconut source)


def _matches(tp: T.Any, x: T.Any) -> bool:  #400 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, (T.get_origin(tp) or tp))  #401 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #400 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #407 (line in Coconut source)
if TYPE_CHECKING:  #407 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #407 (line in Coconut source)
        __match_args__ = ('getPositive',)  #407 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_0'):  #407 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #407 (line in Coconut source)
        @_coconut.property  #407 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_0':  #407 (line in Coconut source)
            raise _coconut.NotImplementedError()  #407 (line in Coconut source)
else:  #407 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #407 (line in Coconut source)
        __slots__ = ()  #407 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #407 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #411 (line in Coconut source)

    __slots__ = ()  #407 (line in Coconut source)
    _coconut_is_data = True  #407 (line in Coconut source)
    __match_args__ = ('getPositive',)  #407 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #407 (line in Coconut source)
    def __eq__(self, other):  #407 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #407 (line in Coconut source)
    def __hash__(self):  #407 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #407 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #407 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #407 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #407 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #407 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #407 (line in Coconut source)

    @classmethod  #413 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #414 (line in Coconut source)
        return (fmap)(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #415 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #417 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #418 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #421 (line in Coconut source)
if TYPE_CHECKING:  #421 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #421 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #421 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_1'):  #421 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #421 (line in Coconut source)
        @_coconut.property  #421 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_1':  #421 (line in Coconut source)
            raise _coconut.NotImplementedError()  #421 (line in Coconut source)
else:  #421 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #421 (line in Coconut source)
        __slots__ = ()  #421 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #421 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #424 (line in Coconut source)

    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

    @classmethod  #426 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #427 (line in Coconut source)
        return (fmap)(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #428 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #430 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #431 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #434 (line in Coconut source)
if TYPE_CHECKING:  #434 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #434 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #434 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_2'):  #434 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #434 (line in Coconut source)
        @_coconut.property  #434 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_2':  #434 (line in Coconut source)
            raise _coconut.NotImplementedError()  #434 (line in Coconut source)
else:  #434 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #434 (line in Coconut source)
        __slots__ = ()  #434 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #434 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #437 (line in Coconut source)

    __slots__ = ()  #434 (line in Coconut source)
    _coconut_is_data = True  #434 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #434 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #434 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #434 (line in Coconut source)
    def __eq__(self, other):  #434 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #434 (line in Coconut source)
    def __hash__(self):  #434 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #434 (line in Coconut source)
    if not TYPE_CHECKING:  #434 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #434 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #434 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #434 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #434 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #434 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #434 (line in Coconut source)

    @classmethod  #439 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #440 (line in Coconut source)
        return (fmap)(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #441 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #443 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #444 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #447 (line in Coconut source)
if TYPE_CHECKING:  #447 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #447 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #447 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_3]'):  #447 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #447 (line in Coconut source)
        @_coconut.property  #447 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_3]':  #447 (line in Coconut source)
            raise _coconut.NotImplementedError()  #447 (line in Coconut source)
else:  #447 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #447 (line in Coconut source)
        __slots__ = ()  #447 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #447 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #451 (line in Coconut source)

    __slots__ = ()  #447 (line in Coconut source)
    _coconut_is_data = True  #447 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #447 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #447 (line in Coconut source)
    def __eq__(self, other):  #447 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #447 (line in Coconut source)
    def __hash__(self):  #447 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #447 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #447 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #447 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #447 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #447 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #447 (line in Coconut source)

    @classmethod  #453 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #454 (line in Coconut source)
        return (fmap)(NonEmptyList, listOf1(arbitrary(tp)))  #455 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #457 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #458 (line in Coconut source)


# Properties:



class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]')])):  #464 (line in Coconut source)
    __slots__ = ()  #464 (line in Coconut source)
    _coconut_is_data = True  #464 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error')  #464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #464 (line in Coconut source)
    def __eq__(self, other):  #464 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #464 (line in Coconut source)
    def __hash__(self):  #464 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error,) = _coconut.data_field_getters(5)  #464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #464 (line in Coconut source)
    def __new__(cls, ok: _coconut.typing.Optional[bool], args: T.Tuple[str, ...]=(), labels: T.Tuple[str, ...]=(), messages: T.Tuple[str, ...]=(), error: _coconut.typing.Optional[BaseException]=None):  #464 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error))  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #464 (line in Coconut source)



class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #473 (line in Coconut source)
    __slots__ = ()  #473 (line in Coconut source)
    _coconut_is_data = True  #473 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #473 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #473 (line in Coconut source)
    def __eq__(self, other):  #473 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #473 (line in Coconut source)
    def __hash__(self):  #473 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #473 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #473 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #473 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #473 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #473 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #473 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #473 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #473 (line in Coconut source)



class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]'), ("max_success", '_coconut.typing.Optional[int]')])):  #476 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #480 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('rose', 'max_success')  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose, max_success,) = _coconut.data_field_getters(2)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)
    def __new__(cls, rose: _coconut.typing.Callable[[int, _random.Random], _Rose], max_success: _coconut.typing.Optional[int]=None):  #476 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rose, max_success))  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #476 (line in Coconut source)

    def __repr__(self) -> str:  #481 (line in Coconut source)
        return "<Property>"  #481 (line in Coconut source)



@_coconut_tco  #484 (line in Coconut source)
def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #484 (line in Coconut source)
    return _coconut_tail_call(_Rose, _Outcome(ok))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #484 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #488 (line in Coconut source)
    try:  #489 (line in Coconut source)
        result = func()  #490 (line in Coconut source)
    except Exception as err:  #491 (line in Coconut source)
        return _coconut_tail_call(_Rose, _Outcome(False, error=err))  #492 (line in Coconut source)
    return _coconut_tail_call(property(result).rose, n, r)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #488 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #496 (line in Coconut source)
    import inspect  #497 (line in Coconut source)
    hints = T.get_type_hints(func)  #498 (line in Coconut source)
    return [hints.get(p.name, T.Any) for p in inspect.signature(func).parameters.values() if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #496 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def _function_property(func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()) -> Property:  #506 (line in Coconut source)
    if not types:  #509 (line in Coconut source)
        return _coconut_tail_call(Property, lambda n, r: _call_rose(lambda: func(*args), n, r))  #509 (line in Coconut source)
    return _coconut_tail_call(forAllShrink, arbitrary(types[0]), _coconut_partial(shrink, types[0]), lambda x: _function_property(func, types[1:], args + (x,)))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #506 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def property(prop: T.Any) -> Property:  #516 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None (success), or a function
    --  whose parameters are annotated with the types to generate; a
    --  function that raises (e.g. on a failed assert) fails
    """  #522 (line in Coconut source)
    _coconut_case_match_to_3 = prop  #523 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #524 (line in Coconut source)
    _coconut_match_temp_0 = Property  #524 (line in Coconut source)
    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #524 (line in Coconut source)
    _coconut_case_match_check_3 = True  #524 (line in Coconut source)
    if _coconut_case_match_check_3:  #524 (line in Coconut source)
        _coconut_case_match_check_3 = False  #524 (line in Coconut source)
        if not _coconut_case_match_check_3:  #524 (line in Coconut source)
            if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_3, Property)):  #524 (line in Coconut source)
                if TYPE_CHECKING:  #524 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_case_match_to_3  #524 (line in Coconut source)
                else:  #524 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #524 (line in Coconut source)
                _coconut_case_match_check_3 = True  #524 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #524 (line in Coconut source)
            if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_3, Property)):  #524 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_self_match(Property, _coconut_case_match_to_3)  # type: _coconut.bool  #524 (line in Coconut source)
                _coconut_match_temp_4 = _coconut.getattr(Property, '__match_args__', ())  #524 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.tuple(_coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_4[i]) for i in _coconut.range(0, _coconut.len(_coconut_match_temp_4)))  #524 (line in Coconut source)
                _coconut_case_match_check_3 = True  #524 (line in Coconut source)
            if _coconut_case_match_check_3:  #524 (line in Coconut source)
                _coconut_case_match_check_3 = False  #524 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #524 (line in Coconut source)
                    if _coconut_match_temp_3:  #524 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #524 (line in Coconut source)

                if not _coconut_case_match_check_3:  #524 (line in Coconut source)
                    if not _coconut_match_temp_3:  #524 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(Property, '__match_args__', ())  # type: _coconut.typing.Any  #524 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple):  #524 (line in Coconut source)
                            raise _coconut.TypeError("Property.__match_args__ must be a tuple")  #524 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_6) < 0:  #524 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Property' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #524 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #524 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #524 (line in Coconut source)
        return prop  #525 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #526 (line in Coconut source)
        _coconut_case_match_check_3 = True  #526 (line in Coconut source)
        if _coconut_case_match_check_3:  #526 (line in Coconut source)
            _coconut_case_match_check_3 = False  #526 (line in Coconut source)
            if not _coconut_case_match_check_3:  #526 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, bool):  #526 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_self_match(bool, _coconut_case_match_to_3)  # type: _coconut.bool  #526 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #526 (line in Coconut source)
                if _coconut_case_match_check_3:  #526 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #526 (line in Coconut source)
                    if not _coconut_case_match_check_3:  #526 (line in Coconut source)
                        if _coconut_match_temp_7:  #526 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #526 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #526 (line in Coconut source)
                        if not _coconut_match_temp_7:  #526 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #526 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #526 (line in Coconut source)
                                raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #526 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) < 0:  #526 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #526 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #526 (line in Coconut source)



            if not _coconut_case_match_check_3:  #526 (line in Coconut source)
                if _coconut_case_match_to_3 is None:  #526 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #526 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #526 (line in Coconut source)
            return _coconut_tail_call(Property, const(_bool_rose(prop is not False)))  #527 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #528 (line in Coconut source)
        _coconut_case_match_check_3 = True  #528 (line in Coconut source)
        if _coconut_case_match_check_3 and not (callable(prop)):  #528 (line in Coconut source)
            _coconut_case_match_check_3 = False  #528 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                assert callable(prop)  #528 (line in Coconut source)
            return _coconut_tail_call(_function_property, prop, _param_types(prop))  #529 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #523 (line in Coconut source)
        if TYPE_CHECKING:  #523 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Property):  #523 (line in Coconut source)
                _coconut.match_already_handled()  #523 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, bool):  #523 (line in Coconut source)
                _coconut.match_already_handled()  #523 (line in Coconut source)
            elif _coconut_case_match_to_3 is None:  #523 (line in Coconut source)
                _coconut.match_already_handled()  #523 (line in Coconut source)
            else:  #523 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #523 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #523 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #516 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #533 (line in Coconut source)
    return _coconut_tail_call(rose._replace, outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #533 (line in Coconut source)


def _rose_for(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, seed: int, x: T.Any,) -> _Rose:  #537 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #545 (line in Coconut source)
    _coconut_where_tagged_0 = _map_rose(_coconut_partial(_with_arg, show_arg(x)), _call_rose(lambda: func(x), n, _random.Random(seed)))  #547 (line in Coconut source)


    return _coconut_where_tagged_0._replace(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #537 (line in Coconut source)


def _for_all_rose(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, r: _random.Random) -> _Rose:  #550 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #559 (line in Coconut source)


    return _rose_for(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #550 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def forAllShrinkShow(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #562 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #570 (line in Coconut source)
    return _coconut_tail_call(Property, _coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #562 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def forAllShrink(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #574 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #579 (line in Coconut source)
    return _coconut_tail_call(forAllShrinkShow, gen, shrinker, show, func)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #574 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #583 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #587 (line in Coconut source)
    return _coconut_tail_call(forAllShrink, gen, const(()), func)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #583 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #591 (line in Coconut source)
    return _coconut_tail_call(func(rose)._replace, children=lambda: (_map_rose(func, c) for c in rose.children()))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #591 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #595 (line in Coconut source)
    return _coconut_tail_call(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))), property(prop))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #595 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #599 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #603 (line in Coconut source)
    if cond:  #604 (line in Coconut source)
        return _coconut_tail_call(property, prop)  #604 (line in Coconut source)
    return _coconut_tail_call(Property, const(_bool_rose(None)))  #604 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #599 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #610 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #614 (line in Coconut source)
    return _coconut_tail_call(implies, cond, prop)  #615 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #610 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #621 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #625 (line in Coconut source)
    return _coconut_tail_call(counterexample, show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #621 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #629 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #633 (line in Coconut source)
    return _coconut_tail_call(_map_property, lambda rose: rose._replace(outcome=rose.outcome._replace(messages=rose.outcome.messages + (msg,))), prop)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #629 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #637 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #641 (line in Coconut source)
    return _coconut_tail_call(_map_property, lambda rose: rose._replace(outcome=rose.outcome._replace(labels=rose.outcome.labels + (name,))), prop)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #637 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #645 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #648 (line in Coconut source)
    return _coconut_tail_call(label, show(x), prop)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #645 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #652 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #655 (line in Coconut source)
    if cond:  #656 (line in Coconut source)
        return _coconut_tail_call(label, name, prop)  #656 (line in Coconut source)
    return _coconut_tail_call(property, prop)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #652 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #659 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #662 (line in Coconut source)
    return _coconut_tail_call(_map_property, _coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #659 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #666 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #669 (line in Coconut source)
    return _coconut_tail_call(property(prop)._replace, max_success=n)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #666 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def once(prop: T.Any) -> Property:  #673 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #676 (line in Coconut source)
    return _coconut_tail_call(withMaxSuccess, 1, prop)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #673 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #680 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #685 (line in Coconut source)


    return (_Rose(_Outcome(None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True, labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)))) if (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #680 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #688 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #692 (line in Coconut source)
    return _coconut_tail_call(Property, _coconut_partial(_conjoin_rose, [property(p) for p in props]))  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #688 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #696 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #698 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #696 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #701 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #705 (line in Coconut source)
    return _coconut_tail_call(Property, _coconut_partial(_disjoin_rose, [property(p) for p in props]))  #706 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #701 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]')])):  #712 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000)
    """  #723 (line in Coconut source)


    __slots__ = ()  #712 (line in Coconut source)
    _coconut_is_data = True  #712 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed')  #712 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #712 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #712 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #712 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #712 (line in Coconut source)
    def __eq__(self, other):  #712 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #712 (line in Coconut source)
    def __hash__(self):  #712 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #712 (line in Coconut source)
    if not TYPE_CHECKING:  #712 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #712 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #712 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #712 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #712 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed,) = _coconut.data_field_getters(6)  #712 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #712 (line in Coconut source)
    def __new__(cls, maxSuccess: int=100, maxDiscardRatio: int=10, maxSize: int=100, maxShrinks: int=1000, chatty: bool=True, seed: _coconut.typing.Optional[int]=None):  #712 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed))  #712 (line in Coconut source)
    if not TYPE_CHECKING:  #712 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #712 (line in Coconut source)

stdArgs = Args()  #726 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #729 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #732 (line in Coconut source)
    __slots__ = ()  #729 (line in Coconut source)
    if not TYPE_CHECKING:  #729 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure')  #729 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #729 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str')]), _coconut.union_variant):  #733 (line in Coconut source)
    __slots__ = ()  #733 (line in Coconut source)
    _coconut_is_data = True  #733 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output')  #733 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output,) = _coconut.data_field_getters(3)  #733 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #733 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #734 (line in Coconut source)
    __slots__ = ()  #734 (line in Coconut source)
    _coconut_is_data = True  #734 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #734 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #734 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #734 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str')]), _coconut.union_variant):  #735 (line in Coconut source)
    __slots__ = ()  #735 (line in Coconut source)
    _coconut_is_data = True  #735 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output')  #735 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #735 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #735 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #735 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #735 (line in Coconut source)
    def __eq__(self, other):  #735 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #735 (line in Coconut source)
    def __hash__(self):  #735 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #735 (line in Coconut source)
    if not TYPE_CHECKING:  #735 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #735 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #735 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #735 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #735 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output,) = _coconut.data_field_getters(6)  #735 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #735 (line in Coconut source)



if TYPE_CHECKING:  #729 (line in Coconut source)
    Result = Success | GaveUp | Failure  #729 (line in Coconut source)
else:  #729 (line in Coconut source)
    Result = _coconut_union_Result  #729 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #745 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #748 (line in Coconut source)
    return (isinstance)(result, Success)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #745 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #752 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #752 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #756 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #758 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #756 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #761 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #761 (line in Coconut source)


@_coconut_tco  #765 (line in Coconut source)
def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #765 (line in Coconut source)
    return _coconut_tail_call("".join, ("\n" + str(round(100 * k / passed)) + "% " + name for name, k in sorted(labels.items(), key=lambda item: (-item[1], item[0]))))  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #765 (line in Coconut source)


def _failure(tests: int, rose: _Rose, args: Args) -> Result:  #772 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, args.maxShrinks)  #774 (line in Coconut source)
    _coconut_where_failed_0 = _coconut_where_final_0.outcome  #775 (line in Coconut source)
    _coconut_where_reason_0 = "Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)  #776 (line in Coconut source)
    _coconut_where_output_0 = ("*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(tests, "test") + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):" + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #777 (line in Coconut source)


    return Failure(tests, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0)  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #772 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("result", '_coconut.typing.Optional[Result]')])):  #784 (line in Coconut source)
    __slots__ = ()  #784 (line in Coconut source)
    _coconut_is_data = True  #784 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'result')  #784 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #784 (line in Coconut source)
    def __eq__(self, other):  #784 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #784 (line in Coconut source)
    def __hash__(self):  #784 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #784 (line in Coconut source)
    if not TYPE_CHECKING:  #784 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #784 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #784 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #784 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #784 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, result,) = _coconut.data_field_getters(4)  #784 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #784 (line in Coconut source)
    def __new__(cls, passed: int=0, discarded: int=0, labels: T.Dict[str, int]={}, result: _coconut.typing.Optional[Result]=None):  #784 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, result))  #784 (line in Coconut source)
    if not TYPE_CHECKING:  #784 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #784 (line in Coconut source)



@_coconut_tco  #787 (line in Coconut source)
def _test_once(args: Args, p: Property, max_success: int, rng: _random.Random, run: _Run) -> _Run:  #787 (line in Coconut source)
    """Run one more test case, returning the new state of the run."""  #788 (line in Coconut source)
    if run.passed >= max_success:  #789 (line in Coconut source)
        return _coconut_tail_call(run._replace, result=Success(run.passed, dict(run.labels), "+++ OK, passed " + _plural(run.passed, "test") + ("." if not run.labels else ":" + _label_lines(run.labels, run.passed))))  #790 (line in Coconut source)
    if run.discarded >= args.maxDiscardRatio * max_success:  #799 (line in Coconut source)
        return _coconut_tail_call(run._replace, result=GaveUp(run.passed, run.discarded, "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(run.discarded) + " discarded tests."))  #800 (line in Coconut source)
    rose = p.rose(min(args.maxSize, (run.passed * args.maxSize) // max_success + run.discarded // 10), rng)  #809 (line in Coconut source)
    if rose.outcome.ok is None:  #810 (line in Coconut source)
        return _coconut_tail_call(run._replace, discarded=run.discarded + 1)  #811 (line in Coconut source)
    if rose.outcome.ok:  #812 (line in Coconut source)
        return _coconut_tail_call(run._replace, passed=run.passed + 1, labels=reduce(lambda labels, name: labels | {name: labels.get(name, 0) + 1}, rose.outcome.labels, run.labels))  #813 (line in Coconut source)
    return _coconut_tail_call(run._replace, result=_failure(run.passed + 1, rose, args))  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test_once)  #787 (line in Coconut source)


def _check(args: Args, prop: T.Any) -> Result:  #822 (line in Coconut source)
    _coconut_where_p_0 = property(prop)  #824 (line in Coconut source)


    return (T.cast)(Result, (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None, iterate(_coconut_partial(_test_once, args, _coconut_where_p_0, (args.maxSuccess if (__coconut_none_coalesce_2__ := _coconut_where_p_0.max_success) is None else __coconut_none_coalesce_2__), _random.Random(args.seed)), _Run()))), (0))).result)  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #822 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #827 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #827 (line in Coconut source)


@_coconut_tco  #831 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO:  #831 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #834 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _report(args, _check(args, prop)))  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #831 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO:  #838 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #841 (line in Coconut source)
    return _coconut_tail_call(quickCheckWithResult, stdArgs, prop)  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #838 (line in Coconut source)


def quickCheckWith(args: Args, prop: T.Any) -> IO:  #845 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #848 (line in Coconut source)
    return (fmap)(const(()), quickCheckWithResult(args, prop))  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #845 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO:  #852 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #857 (line in Coconut source)
    return _coconut_tail_call(quickCheckWith, stdArgs, prop)  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #852 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #861 (line in Coconut source)
    result = _check(args, prop)  #862 (line in Coconut source)
    if not isSuccess(result):  #863 (line in Coconut source)
        raise AssertionError(result.output)  #864 (line in Coconut source)
    return ()  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #861 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #868 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #873 (line in Coconut source)
    return _coconut_tail_call(_assert_property, args, prop)  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #868 (line in Coconut source)


__all__ = ["Gen", "asGen", "choose", "elements", "oneof", "frequency", "sized", "getSize", "resize", "scale", "vectorOf", "listOf", "listOf1", "suchThat", "suchThatMaybe", "sublistOf", "shuffle", "generate", "sample_", "sample", "arbitrary", "vector", "shrinkIntegral", "shrinkList", "shrink", "Positive", "NonNegative", "NonZero", "NonEmptyList", "Property", "property", "forAllShrinkShow", "forAllShrink", "forAll", "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d", "counterexample", "label", "collect", "classify", "noShrinking", "withMaxSuccess", "once", "conjoin", "disjoin", "Args", "stdArgs", "Result", "Success", "GaveUp", "Failure", "isSuccess", "quickCheckWithResult", "quickCheckResult", "quickCheckWith", "quickCheck", "assertProperty"]  #877 (line in Coconut source)
