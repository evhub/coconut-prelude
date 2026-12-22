#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e339ea5

# Compiled with Coconut version 3.4.0-post_dev6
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
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.instances import defines  #32 (line in Coconut source)
from prelude.base.instances import method  #32 (line in Coconut source)
from prelude.util import type_parts  #33 (line in Coconut source)
from prelude.base.classes import Monadic  #34 (line in Coconut source)
from prelude.base.classes import asTypeOf  #34 (line in Coconut source)
from prelude.base.classes import fmap  #34 (line in Coconut source)
from prelude.base.types import Unit  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.base.types import Either  #35 (line in Coconut source)
from prelude.base.types import Left  #35 (line in Coconut source)
from prelude.base.types import Right  #35 (line in Coconut source)
from prelude.base.show import show  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)


# Generators:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.Tuple['_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('run',)  #43 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Gen(_coconut_data_fields_Gen[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #47 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('run',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(const(x))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Gen:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: func(self.run(n, r)))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Gen[_coconut_typevar_B_0]]) -> Gen[_coconut_typevar_B_0]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return "<Gen>"  #57 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def asGen(g: Gen[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #60 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(g, Gen.__pure__(None))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #60 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #68 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #72 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #74 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #68 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #77 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: r.choice(xs))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #77 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #84 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: asGen(r.choice(gens)).run(n, r))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #84 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #91 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #91 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #99 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: asGen(func(n)).run(n, r))  #103 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #99 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #110 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: g.run(n, r))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #110 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #117 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: g.run(func(n), r))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #117 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #124 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: [g.run(n, r) for _ in range(k)])  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #124 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #131 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #131 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #139 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #139 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #147 (line in Coconut source)
    return ((next)((filter)(pred, (fmap)(lambda k: g.run(k, r), iterate(lambda k: k + 1, n)))))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #147 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #156 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(_coconut_partial(_such_that, g, pred))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #156 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #164 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: ((_coconut_complex_partial(next, {1: nothing}, 2, ()))((fmap)(Just, (filter)(pred, (fmap)(lambda k: g.run(k, r), range(n, 2 * n + 20)))))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #164 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #178 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: [x for x in xs if r.random() < 0.5])  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #178 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #185 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: r.sample(list(xs), len(xs)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #185 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def generate(g: Gen[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #192 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #192 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def sample_(g: Gen[_coconut_typevar_A_16]) -> IO[T.List[_coconut_typevar_A_16]]:  #200 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #200 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #208 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #208 (line in Coconut source)


def sample(g: Gen[T.Any]) -> IO[Unit]:  #212 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #216 (line in Coconut source)
    return (fmap)(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #217 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #212 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #223 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #226 (line in Coconut source)
    if r.random() < 0.9:  #227 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #227 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #226 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #230 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #231 (line in Coconut source)
        return _coconut_tail_call_of(T.get_type_hints)(cls)  #231 (line in Coconut source)
    return {}  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #230 (line in Coconut source)


def _data_fields(cls: T.Any) -> T.List[T.Any]:  #234 (line in Coconut source)
    _coconut_where_hints_0 = _type_hints(cls)  #236 (line in Coconut source)


    return [_coconut_where_hints_0.get(name, T.Any) for name in cls._fields]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_fields)  #234 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _arbitrary_data(cls: T.Any) -> Gen:  #239 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: cls(*(arbitrary(tp).run(n, r) for tp in _data_fields(cls))))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #239 (line in Coconut source)


def arbitrary(tp: T.Any=int) -> Gen[T.Any]:  #243 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #250 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #252 (line in Coconut source)


    return _arbitrary_as(_coconut_where_origin_0, _coconut_where_args_0, tp)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #243 (line in Coconut source)


if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #255 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #255 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_mark_as_match  #256 (line in Coconut source)
    def _arbitrary_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #255 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #255 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #255 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #255 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #255 (line in Coconut source)
        if not _coconut_match_check_0:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #258 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #258 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                origin = _coconut_sentinel  #258 (line in Coconut source)
                args = _coconut_sentinel  #258 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #258 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_0  #258 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_0 = True  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #258 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #258 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #258 (line in Coconut source)
                    args = _coconut_match_set_name_args  #258 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(origin, "__arbitrary__")):  #258 (line in Coconut source)
                _coconut_match_check_0 = False  #258 (line in Coconut source)

            if _coconut_match_check_0:  #258 (line in Coconut source)

                    if TYPE_CHECKING:  #258 (line in Coconut source)
                        assert (defines)(origin, "__arbitrary__")  #258 (line in Coconut source)
                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #258 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #259 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                origin = _coconut_sentinel  #259 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #259 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #259 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #259 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #259 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is T.Any or origin is int):  #259 (line in Coconut source)
                _coconut_match_check_0 = False  #259 (line in Coconut source)

            if _coconut_match_check_0:  #259 (line in Coconut source)

                    if TYPE_CHECKING:  #259 (line in Coconut source)
                        assert origin is T.Any or origin is int  #259 (line in Coconut source)
                    return _coconut_tail_call_of(Gen)(lambda n, r: r.randint(-n, n))  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
            if _coconut_match_args_len == 3:  #260 (line in Coconut source)
                if _coconut_match_args[0] == float:  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_0 = True  #260 (line in Coconut source)

            if _coconut_match_check_0:  #260 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #260 (line in Coconut source)

        if not _coconut_match_check_0:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
            if _coconut_match_args_len == 3:  #261 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_0 = True  #261 (line in Coconut source)

            if _coconut_match_check_0:  #261 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda _, r: r.random() < 0.5)  #261 (line in Coconut source)

        if not _coconut_match_check_0:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
            if _coconut_match_args_len == 3:  #262 (line in Coconut source)
                if _coconut_match_args[0] == str:  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_0 = True  #262 (line in Coconut source)

            if _coconut_match_check_0:  #262 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #262 (line in Coconut source)

        if not _coconut_match_check_0:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #263 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                origin = _coconut_sentinel  #263 (line in Coconut source)
                tp = _coconut_sentinel  #263 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #263 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #263 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_3  #263 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_0 = True  #263 (line in Coconut source)
            if _coconut_match_check_0:  #263 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #263 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #263 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #263 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #263 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is type(None) or tp is None):  #263 (line in Coconut source)
                _coconut_match_check_0 = False  #263 (line in Coconut source)

            if _coconut_match_check_0:  #263 (line in Coconut source)

                    if TYPE_CHECKING:  #263 (line in Coconut source)
                        assert origin is type(None) or tp is None  #263 (line in Coconut source)
                    return _coconut_tail_call_of(Gen.__pure__)(None)  #263 (line in Coconut source)

        if not _coconut_match_check_0:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #264 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                args = _coconut_sentinel  #264 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #264 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #264 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_5  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_0 = True  #264 (line in Coconut source)
            if _coconut_match_check_0:  #264 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #264 (line in Coconut source)
                    args = _coconut_match_set_name_args  #264 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
            if _coconut_match_check_0:  #264 (line in Coconut source)

                    return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #264 (line in Coconut source)


        if not _coconut_match_check_0:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            _coconut_match_temp_6 = False  #266 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                elem_tp = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut_match_args_len == 3:  #266 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #266 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #266 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  #266 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)  #266 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_0 = True  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #266 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #266 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_6):  #266 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)

            if _coconut_match_check_0:  #266 (line in Coconut source)

                    return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #267 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
                args = _coconut_sentinel  #267 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #267 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #267 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_8  #267 (line in Coconut source)
                    if not _coconut_match_kwargs:  #267 (line in Coconut source)
                        _coconut_match_check_0 = True  #267 (line in Coconut source)
            if _coconut_match_check_0:  #267 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #267 (line in Coconut source)
                    args = _coconut_match_set_name_args  #267 (line in Coconut source)

            if _coconut_match_check_0:  #267 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #267 (line in Coconut source)

        if not _coconut_match_check_0:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #268 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #268 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #268 (line in Coconut source)
                origin = _coconut_sentinel  #268 (line in Coconut source)
                args = _coconut_sentinel  #268 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #268 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_9  #268 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #268 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #268 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #268 (line in Coconut source)
                    args = _coconut_match_set_name_args  #268 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #268 (line in Coconut source)
                _coconut_match_check_0 = False  #268 (line in Coconut source)

            if _coconut_match_check_0:  #268 (line in Coconut source)

                    if TYPE_CHECKING:  #268 (line in Coconut source)
                        assert origin in (list, _abc.Sequence, _abc.Iterable)  #268 (line in Coconut source)
                    return _coconut_tail_call_of(listOf)(arbitrary(args[0] if args else int))  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #271 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                origin = _coconut_sentinel  #271 (line in Coconut source)
                args = _coconut_sentinel  #271 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #271 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #271 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #271 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_11  #271 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_12  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #271 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #271 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #271 (line in Coconut source)
                    args = _coconut_match_set_name_args  #271 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (frozenset, set, _abc.Set)):  #271 (line in Coconut source)
                _coconut_match_check_0 = False  #271 (line in Coconut source)

            if _coconut_match_check_0:  #271 (line in Coconut source)

                    if TYPE_CHECKING:  #271 (line in Coconut source)
                        assert origin in (frozenset, set, _abc.Set)  #271 (line in Coconut source)
                    return (fmap)(origin if origin in (frozenset, set) else frozenset, listOf(arbitrary(args[0] if args else int)))  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #274 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                origin = _coconut_sentinel  #274 (line in Coconut source)
                args = _coconut_sentinel  #274 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #274 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #274 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #274 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #274 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #274 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #274 (line in Coconut source)
                    args = _coconut_match_set_name_args  #274 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (dict, _abc.Mapping)):  #274 (line in Coconut source)
                _coconut_match_check_0 = False  #274 (line in Coconut source)

            if _coconut_match_check_0:  #274 (line in Coconut source)

                    if TYPE_CHECKING:  #274 (line in Coconut source)
                        assert origin in (dict, _abc.Mapping)  #274 (line in Coconut source)
                    return ((fmap)(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int]))))  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #277 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                origin = _coconut_sentinel  #277 (line in Coconut source)
                args = _coconut_sentinel  #277 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #277 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #277 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #277 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #277 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #277 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #277 (line in Coconut source)
                    args = _coconut_match_set_name_args  #277 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is Maybe or origin is Just):  #277 (line in Coconut source)
                _coconut_match_check_0 = False  #277 (line in Coconut source)

            if _coconut_match_check_0:  #277 (line in Coconut source)

                    if TYPE_CHECKING:  #277 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #277 (line in Coconut source)
                    return _coconut_tail_call_of(frequency)([(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #280 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                args = _coconut_sentinel  #280 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #280 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #280 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_17  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #280 (line in Coconut source)
                    args = _coconut_match_set_name_args  #280 (line in Coconut source)

            if _coconut_match_check_0:  #280 (line in Coconut source)

                    return _coconut_tail_call_of(oneof)([(fmap)(Left, arbitrary(args[0] if args else int)), (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #280 (line in Coconut source)

        if not _coconut_match_check_0:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #286 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                origin = _coconut_sentinel  #286 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #286 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_0 = True  #286 (line in Coconut source)
            if _coconut_match_check_0:  #286 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #286 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #286 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(origin, "_fields")):  #286 (line in Coconut source)
                _coconut_match_check_0 = False  #286 (line in Coconut source)

            if _coconut_match_check_0:  #286 (line in Coconut source)

                    if TYPE_CHECKING:  #286 (line in Coconut source)
                        assert (hasattr)(origin, "_fields")  #286 (line in Coconut source)
                    return _coconut_tail_call_of(_arbitrary_data)(origin)  #286 (line in Coconut source)

        if not _coconut_match_check_0:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                tp = _coconut_sentinel  #287 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #287 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_19  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_0 = True  #287 (line in Coconut source)
            if _coconut_match_check_0:  #287 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #287 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #287 (line in Coconut source)

            if _coconut_match_check_0:  #287 (line in Coconut source)

                    raise TypeError("no Arbitrary instance for " + repr(tp))  #288 (line in Coconut source)



        if _coconut_match_check_0 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args)  #255 (line in Coconut source)




@_coconut_tco  #291 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen[T.List[T.Any]]:  #291 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #291 (line in Coconut source)


def _quot2(i: int) -> int:  #298 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #298 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #302 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #306 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #302 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #310 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)), lambda: (x / 2**k for k in range(1, 8))))))  #312 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #310 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #319 (line in Coconut source)
    if (isinstance)(xs, str):  #320 (line in Coconut source)
        return y  #320 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #319 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #323 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #328 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #330 (line in Coconut source)
    _coconut_where_removals_0 = (xs[:i] + xs[i + k:] for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0)) for i in range(0, _coconut_where_n_0 - k + 1, k))  #331 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (xs[:i] + _single(xs, y) + xs[i + 1:] for i, x in enumerate(xs) for y in shrink_elem(x))  #336 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #323 (line in Coconut source)


def _shrink_tuple(shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]) -> T.Iterator[T.Any]:  #343 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #343 (line in Coconut source)


def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #349 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #353 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #355 (line in Coconut source)


    return _shrink_as(_coconut_where_origin_1, _coconut_where_args_1, x)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #349 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #358 (line in Coconut source)
        """shrink, given tp's origin and args."""  #358 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #358 (line in Coconut source)
else:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    @_coconut_mark_as_match  #359 (line in Coconut source)
    def _shrink_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
        """shrink, given tp's origin and args."""  #358 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #358 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #358 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #358 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #358 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #358 (line in Coconut source)
        if not _coconut_match_check_1:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #361 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #361 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                args = _coconut_sentinel  #361 (line in Coconut source)
                x = _coconut_sentinel  #361 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #361 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #361 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_20  #361 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #361 (line in Coconut source)
                if not _coconut_match_kwargs:  #361 (line in Coconut source)
                    _coconut_match_check_1 = True  #361 (line in Coconut source)
            if _coconut_match_check_1:  #361 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #361 (line in Coconut source)
                    args = _coconut_match_set_name_args  #361 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #361 (line in Coconut source)
                    x = _coconut_match_set_name_x  #361 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(x, "__shrink__")):  #361 (line in Coconut source)
                _coconut_match_check_1 = False  #361 (line in Coconut source)

            if _coconut_match_check_1:  #361 (line in Coconut source)

                    if TYPE_CHECKING:  #361 (line in Coconut source)
                        assert (defines)(x, "__shrink__")  #361 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #361 (line in Coconut source)

        if not _coconut_match_check_1:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #362 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #362 (line in Coconut source)
                x = _coconut_sentinel  #362 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #362 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #362 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #362 (line in Coconut source)
                    if not _coconut_match_kwargs:  #362 (line in Coconut source)
                        _coconut_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_match_check_1:  #362 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #362 (line in Coconut source)
                    x = _coconut_match_set_name_x  #362 (line in Coconut source)

            if _coconut_match_check_1:  #362 (line in Coconut source)

                    return [False,] if x else []  #362 (line in Coconut source)

        if not _coconut_match_check_1:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #363 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #363 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                origin = _coconut_sentinel  #363 (line in Coconut source)
                x = _coconut_sentinel  #363 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #363 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #363 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_23  #363 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_1 = True  #363 (line in Coconut source)
            if _coconut_match_check_1:  #363 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #363 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #363 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #363 (line in Coconut source)
                    x = _coconut_match_set_name_x  #363 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is int or origin is T.Any and (isinstance)(x, int)):  #363 (line in Coconut source)
                _coconut_match_check_1 = False  #363 (line in Coconut source)

            if _coconut_match_check_1:  #363 (line in Coconut source)

                    if TYPE_CHECKING:  #363 (line in Coconut source)
                        assert origin is int or origin is T.Any and (isinstance)(x, int)  #363 (line in Coconut source)
                    if (isinstance)(x, bool):  #363 (line in Coconut source)
                        return []  #363 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #363 (line in Coconut source)

        if not _coconut_match_check_1:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #366 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                x = _coconut_sentinel  #366 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                if _coconut_match_args[0] == float:  #366 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #366 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #366 (line in Coconut source)
                    if not _coconut_match_kwargs:  #366 (line in Coconut source)
                        _coconut_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_match_check_1:  #366 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #366 (line in Coconut source)
                    x = _coconut_match_set_name_x  #366 (line in Coconut source)

            if _coconut_match_check_1:  #366 (line in Coconut source)

                    return _coconut_tail_call_of(_shrink_float)(x)  #366 (line in Coconut source)

        if not _coconut_match_check_1:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #367 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                x = _coconut_sentinel  #367 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                if _coconut_match_args[0] == str:  #367 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #367 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                        _coconut_match_check_1 = True  #367 (line in Coconut source)
            if _coconut_match_check_1:  #367 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #367 (line in Coconut source)
                    x = _coconut_match_set_name_x  #367 (line in Coconut source)

            if _coconut_match_check_1:  #367 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #367 (line in Coconut source)

        if not _coconut_match_check_1:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #368 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #368 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                args = _coconut_sentinel  #368 (line in Coconut source)
                x = _coconut_sentinel  #368 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #368 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #368 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #368 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_27  #368 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                        _coconut_match_check_1 = True  #368 (line in Coconut source)
            if _coconut_match_check_1:  #368 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #368 (line in Coconut source)
                    args = _coconut_match_set_name_args  #368 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #368 (line in Coconut source)
                    x = _coconut_match_set_name_x  #368 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
            if _coconut_match_check_1:  #368 (line in Coconut source)

                    return next((shrink(a, x) for a in args if _matches(a, x)), [])  #368 (line in Coconut source)


        if not _coconut_match_check_1:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #370 (line in Coconut source)
            _coconut_match_temp_29 = False  #370 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #370 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #370 (line in Coconut source)
            if TYPE_CHECKING:  #370 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                elem_tp = _coconut_sentinel  #370 (line in Coconut source)
                x = _coconut_sentinel  #370 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #370 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #370 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #370 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2) and (_coconut_match_temp_30[1] == Ellipsis):  #370 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)  #370 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_30[0]  #370 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_1 = True  #370 (line in Coconut source)
            if _coconut_match_check_1:  #370 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #370 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #370 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #370 (line in Coconut source)
                    x = _coconut_match_set_name_x  #370 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_29):  #370 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #370 (line in Coconut source)

            if _coconut_match_check_1:  #370 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #370 (line in Coconut source)

        if not _coconut_match_check_1:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #371 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                args = _coconut_sentinel  #371 (line in Coconut source)
                x = _coconut_sentinel  #371 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #371 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #371 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #371 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_32  #371 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #371 (line in Coconut source)
                    if not _coconut_match_kwargs:  #371 (line in Coconut source)
                        _coconut_match_check_1 = True  #371 (line in Coconut source)
            if _coconut_match_check_1:  #371 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #371 (line in Coconut source)
                    args = _coconut_match_set_name_args  #371 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #371 (line in Coconut source)
                    x = _coconut_match_set_name_x  #371 (line in Coconut source)

            if _coconut_match_check_1:  #371 (line in Coconut source)

                    return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #371 (line in Coconut source)

        if not _coconut_match_check_1:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #372 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #372 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #372 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #372 (line in Coconut source)
                origin = _coconut_sentinel  #372 (line in Coconut source)
                args = _coconut_sentinel  #372 (line in Coconut source)
                x = _coconut_sentinel  #372 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #372 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #372 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #372 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_34  #372 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_35  #372 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_1 = True  #372 (line in Coconut source)
            if _coconut_match_check_1:  #372 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #372 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #372 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #372 (line in Coconut source)
                    args = _coconut_match_set_name_args  #372 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #372 (line in Coconut source)
                    x = _coconut_match_set_name_x  #372 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #372 (line in Coconut source)
                _coconut_match_check_1 = False  #372 (line in Coconut source)

            if _coconut_match_check_1:  #372 (line in Coconut source)

                    if TYPE_CHECKING:  #372 (line in Coconut source)
                        assert origin in (list, _abc.Sequence, _abc.Iterable)  #372 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, args[0] if args else int), x)  #372 (line in Coconut source)

        if not _coconut_match_check_1:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #375 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #375 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #375 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                origin = _coconut_sentinel  #375 (line in Coconut source)
                args = _coconut_sentinel  #375 (line in Coconut source)
                x = _coconut_sentinel  #375 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #375 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #375 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #375 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #375 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #375 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_1 = True  #375 (line in Coconut source)
            if _coconut_match_check_1:  #375 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #375 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #375 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #375 (line in Coconut source)
                    args = _coconut_match_set_name_args  #375 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #375 (line in Coconut source)
                    x = _coconut_match_set_name_x  #375 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (frozenset, set, _abc.Set)):  #375 (line in Coconut source)
                _coconut_match_check_1 = False  #375 (line in Coconut source)

            if _coconut_match_check_1:  #375 (line in Coconut source)

                    if TYPE_CHECKING:  #375 (line in Coconut source)
                        assert origin in (frozenset, set, _abc.Set)  #375 (line in Coconut source)
                    return ((fmap)(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr))))  #375 (line in Coconut source)

        if not _coconut_match_check_1:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #378 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #378 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #378 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #378 (line in Coconut source)
                origin = _coconut_sentinel  #378 (line in Coconut source)
                args = _coconut_sentinel  #378 (line in Coconut source)
                x = _coconut_sentinel  #378 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #378 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #378 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #378 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #378 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #378 (line in Coconut source)
                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                    _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #378 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #378 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #378 (line in Coconut source)
                    args = _coconut_match_set_name_args  #378 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #378 (line in Coconut source)
                    x = _coconut_match_set_name_x  #378 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (dict, _abc.Mapping)):  #378 (line in Coconut source)
                _coconut_match_check_1 = False  #378 (line in Coconut source)

            if _coconut_match_check_1:  #378 (line in Coconut source)

                    if TYPE_CHECKING:  #378 (line in Coconut source)
                        assert origin in (dict, _abc.Mapping)  #378 (line in Coconut source)
                    return ((fmap)(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items()))))  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #381 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs_store) and ("args" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Just)):  #381 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #381 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #381 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #381 (line in Coconut source)
                if TYPE_CHECKING:  #381 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #381 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_sentinel  #381 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_sentinel  #381 (line in Coconut source)
                    _coconut_match_temp_45 = False  # type: _coconut.bool  #381 (line in Coconut source)
                    origin = _coconut_sentinel  #381 (line in Coconut source)
                    args = _coconut_sentinel  #381 (line in Coconut source)
                    y = _coconut_sentinel  #381 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #381 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #381 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2]  #381 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_46  #381 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_47  #381 (line in Coconut source)
                    _coconut_match_temp_48 = Just  #381 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, _coconut_match_temp_48)):  #381 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_48, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_48)  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_1 = True  #381 (line in Coconut source)
                if _coconut_match_check_1:  #381 (line in Coconut source)
                    _coconut_match_check_1 = False  #381 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #381 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #381 (line in Coconut source)
                        if _coconut_match_temp_44:  #381 (line in Coconut source)
                            if TYPE_CHECKING:  #381 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_43  #381 (line in Coconut source)
                            else:  #381 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_tuple_getitem(_coconut_match_temp_43, _coconut_all_fields)  #381 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_49) >= 1:  #381 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_49[0]  #381 (line in Coconut source)
                                _coconut_match_temp_50 = (_coconut.len(_coconut_match_temp_49) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_49) <= _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {}) and _coconut_match_temp_49[i] == _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_43, "__match_args__") else _coconut.len(_coconut_match_temp_49) == 1  #381 (line in Coconut source)
                                if _coconut_match_temp_50:  #381 (line in Coconut source)
                                    _coconut_match_check_1 = True  #381 (line in Coconut source)
                        if _coconut_match_check_1:  #381 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #381 (line in Coconut source)
                                y = _coconut_match_set_name_y  #381 (line in Coconut source)

                    if not _coconut_match_check_1:  #381 (line in Coconut source)
                        if not _coconut_match_temp_44:  #381 (line in Coconut source)
                            if TYPE_CHECKING:  #381 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_43, Just)  #381 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_self_match(Just, _coconut_match_temp_43)  #381 (line in Coconut source)
                            else:  #381 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_self_match(Just, _coconut_match_temp_43)  #381 (line in Coconut source)
                            _coconut_match_check_1 = True  #381 (line in Coconut source)
                        if _coconut_match_check_1:  #381 (line in Coconut source)
                            _coconut_match_check_1 = False  #381 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #381 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #381 (line in Coconut source)
                                if _coconut_match_temp_45:  #381 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_43  #381 (line in Coconut source)
                                    _coconut_match_check_1 = True  #381 (line in Coconut source)
                                if _coconut_match_check_1:  #381 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #381 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #381 (line in Coconut source)

                            if not _coconut_match_check_1:  #381 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #381 (line in Coconut source)
                                if not _coconut_match_temp_45:  #381 (line in Coconut source)
                                    _coconut_match_temp_51 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #381 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_51) is not _coconut.tuple:  #381 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #381 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_51) < 1:  #381 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #381 (line in Coconut source)
                                    _coconut_match_temp_52 = _coconut.getattr(_coconut_match_temp_43, _coconut_match_temp_51[0], _coconut_sentinel)  #381 (line in Coconut source)
                                    if _coconut_match_temp_52 is not _coconut_sentinel:  #381 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_52  #381 (line in Coconut source)
                                        _coconut_match_check_1 = True  #381 (line in Coconut source)
                                if _coconut_match_check_1:  #381 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #381 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #381 (line in Coconut source)




                if _coconut_match_check_1:  #381 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #381 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #381 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #381 (line in Coconut source)
                        args = _coconut_match_set_name_args  #381 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #381 (line in Coconut source)
                    _coconut_match_check_1 = False  #381 (line in Coconut source)

            if _coconut_match_check_1:  #381 (line in Coconut source)

                    if TYPE_CHECKING:  #381 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #381 (line in Coconut source)
                    return [nothing,] + [Just(z) for z in shrink(args[0] if args else int, y)]  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #384 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_temp_55 = False  # type: _coconut.bool  #384 (line in Coconut source)
                args = _coconut_sentinel  #384 (line in Coconut source)
                l = _coconut_sentinel  #384 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #384 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #384 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2]  #384 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_56  #384 (line in Coconut source)
                    _coconut_match_temp_57 = Left  #384 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_53, _coconut_match_temp_57)):  #384 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                _coconut_match_check_1 = False  #384 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #384 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #384 (line in Coconut source)
                    if _coconut_match_temp_54:  #384 (line in Coconut source)
                        if TYPE_CHECKING:  #384 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_53  #384 (line in Coconut source)
                        else:  #384 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_tuple_getitem(_coconut_match_temp_53, _coconut_all_fields)  #384 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_58) >= 1:  #384 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_58[0]  #384 (line in Coconut source)
                            _coconut_match_temp_59 = (_coconut.len(_coconut_match_temp_58) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_53, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_58) <= _coconut.len(_coconut.getattr(_coconut_match_temp_53, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_53, "_coconut_data_defaults", {}) and _coconut_match_temp_58[i] == _coconut.getattr(_coconut_match_temp_53, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_53, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_53, "__match_args__") else _coconut.len(_coconut_match_temp_58) == 1  #384 (line in Coconut source)
                            if _coconut_match_temp_59:  #384 (line in Coconut source)
                                _coconut_match_check_1 = True  #384 (line in Coconut source)
                    if _coconut_match_check_1:  #384 (line in Coconut source)
                        if _coconut_match_set_name_l is not _coconut_sentinel:  #384 (line in Coconut source)
                            l = _coconut_match_set_name_l  #384 (line in Coconut source)

                if not _coconut_match_check_1:  #384 (line in Coconut source)
                    if not _coconut_match_temp_54:  #384 (line in Coconut source)
                        if TYPE_CHECKING:  #384 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_53, Left)  #384 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_self_match(Left, _coconut_match_temp_53)  #384 (line in Coconut source)
                        else:  #384 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_self_match(Left, _coconut_match_temp_53)  #384 (line in Coconut source)
                        _coconut_match_check_1 = True  #384 (line in Coconut source)
                    if _coconut_match_check_1:  #384 (line in Coconut source)
                        _coconut_match_check_1 = False  #384 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #384 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #384 (line in Coconut source)
                            if _coconut_match_temp_55:  #384 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_53  #384 (line in Coconut source)
                                _coconut_match_check_1 = True  #384 (line in Coconut source)
                            if _coconut_match_check_1:  #384 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #384 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #384 (line in Coconut source)

                        if not _coconut_match_check_1:  #384 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #384 (line in Coconut source)
                            if not _coconut_match_temp_55:  #384 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #384 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_60) is not _coconut.tuple:  #384 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #384 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_60) < 1:  #384 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_60),))  #384 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_53, _coconut_match_temp_60[0], _coconut_sentinel)  #384 (line in Coconut source)
                                if _coconut_match_temp_61 is not _coconut_sentinel:  #384 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_61  #384 (line in Coconut source)
                                    _coconut_match_check_1 = True  #384 (line in Coconut source)
                            if _coconut_match_check_1:  #384 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #384 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #384 (line in Coconut source)




            if _coconut_match_check_1:  #384 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #384 (line in Coconut source)
                    args = _coconut_match_set_name_args  #384 (line in Coconut source)

            if _coconut_match_check_1:  #384 (line in Coconut source)

                    return [Left(z) for z in shrink(args[0] if args else int, l)]  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #385 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_temp_64 = False  # type: _coconut.bool  #385 (line in Coconut source)
                args = _coconut_sentinel  #385 (line in Coconut source)
                r = _coconut_sentinel  #385 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #385 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #385 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #385 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2]  #385 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_65  #385 (line in Coconut source)
                    _coconut_match_temp_66 = Right  #385 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_62, _coconut_match_temp_66)):  #385 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_66, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_66)  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_1 = True  #385 (line in Coconut source)
            if _coconut_match_check_1:  #385 (line in Coconut source)
                _coconut_match_check_1 = False  #385 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #385 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #385 (line in Coconut source)
                    if _coconut_match_temp_63:  #385 (line in Coconut source)
                        if TYPE_CHECKING:  #385 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_temp_62  #385 (line in Coconut source)
                        else:  #385 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_tuple_getitem(_coconut_match_temp_62, _coconut_all_fields)  #385 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_67) >= 1:  #385 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_67[0]  #385 (line in Coconut source)
                            _coconut_match_temp_68 = (_coconut.len(_coconut_match_temp_67) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_62, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_67) <= _coconut.len(_coconut.getattr(_coconut_match_temp_62, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_62, "_coconut_data_defaults", {}) and _coconut_match_temp_67[i] == _coconut.getattr(_coconut_match_temp_62, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_62, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_62, "__match_args__") else _coconut.len(_coconut_match_temp_67) == 1  #385 (line in Coconut source)
                            if _coconut_match_temp_68:  #385 (line in Coconut source)
                                _coconut_match_check_1 = True  #385 (line in Coconut source)
                    if _coconut_match_check_1:  #385 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #385 (line in Coconut source)
                            r = _coconut_match_set_name_r  #385 (line in Coconut source)

                if not _coconut_match_check_1:  #385 (line in Coconut source)
                    if not _coconut_match_temp_63:  #385 (line in Coconut source)
                        if TYPE_CHECKING:  #385 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_62, Right)  #385 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_self_match(Right, _coconut_match_temp_62)  #385 (line in Coconut source)
                        else:  #385 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_self_match(Right, _coconut_match_temp_62)  #385 (line in Coconut source)
                        _coconut_match_check_1 = True  #385 (line in Coconut source)
                    if _coconut_match_check_1:  #385 (line in Coconut source)
                        _coconut_match_check_1 = False  #385 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #385 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #385 (line in Coconut source)
                            if _coconut_match_temp_64:  #385 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_62  #385 (line in Coconut source)
                                _coconut_match_check_1 = True  #385 (line in Coconut source)
                            if _coconut_match_check_1:  #385 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #385 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #385 (line in Coconut source)

                        if not _coconut_match_check_1:  #385 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #385 (line in Coconut source)
                            if not _coconut_match_temp_64:  #385 (line in Coconut source)
                                _coconut_match_temp_69 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #385 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_69) is not _coconut.tuple:  #385 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #385 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_69) < 1:  #385 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #385 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut.getattr(_coconut_match_temp_62, _coconut_match_temp_69[0], _coconut_sentinel)  #385 (line in Coconut source)
                                if _coconut_match_temp_70 is not _coconut_sentinel:  #385 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_70  #385 (line in Coconut source)
                                    _coconut_match_check_1 = True  #385 (line in Coconut source)
                            if _coconut_match_check_1:  #385 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #385 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #385 (line in Coconut source)




            if _coconut_match_check_1:  #385 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #385 (line in Coconut source)
                    args = _coconut_match_set_name_args  #385 (line in Coconut source)

            if _coconut_match_check_1:  #385 (line in Coconut source)

                    return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #385 (line in Coconut source)

        if not _coconut_match_check_1:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #386 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #386 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #386 (line in Coconut source)
            if TYPE_CHECKING:  #386 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #386 (line in Coconut source)
                origin = _coconut_sentinel  #386 (line in Coconut source)
                x = _coconut_sentinel  #386 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #386 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #386 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_71  #386 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_1 = True  #386 (line in Coconut source)
            if _coconut_match_check_1:  #386 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #386 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #386 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #386 (line in Coconut source)
                    x = _coconut_match_set_name_x  #386 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "_fields") and (isinstance)(x, origin)):  #386 (line in Coconut source)
                _coconut_match_check_1 = False  #386 (line in Coconut source)

            if _coconut_match_check_1:  #386 (line in Coconut source)

                    if TYPE_CHECKING:  #386 (line in Coconut source)
                        assert (hasattr)(origin, "_fields") and (isinstance)(x, origin)  #386 (line in Coconut source)
                    return ((fmap)(lambda xs: T.cast(T.Any, origin)(*xs), _shrink_tuple([_coconut_partial(shrink, a) for a in _data_fields(origin)], tuple(x))))  #386 (line in Coconut source)

        if not _coconut_match_check_1:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #389 (line in Coconut source)
            if _coconut_match_args_len == 3:  #389 (line in Coconut source)
                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                    _coconut_match_check_1 = True  #389 (line in Coconut source)

            if _coconut_match_check_1:  #389 (line in Coconut source)

                    return []  #389 (line in Coconut source)



        if _coconut_match_check_1 is False:  #358 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args)  #358 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #392 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #393 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #392 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #399 (line in Coconut source)
if TYPE_CHECKING:  #399 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_17'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_17]):  #399 (line in Coconut source)
        __match_args__ = ('getPositive',)  #399 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_17'):  #399 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #399 (line in Coconut source)
        @_coconut.property  #399 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_17':  #399 (line in Coconut source)
            raise _coconut.NotImplementedError()  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_17')]), _coconut.typing.Generic[_coconut_typevar_A_17]):  #399 (line in Coconut source)
        __slots__ = ()  #399 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_17], _coconut.typing.Generic[_coconut_typevar_A_17]):  #399 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #403 (line in Coconut source)

    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ('getPositive',)  #399 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #399 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)

    @classmethod  #405 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #406 (line in Coconut source)
        return (fmap)(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #407 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #409 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #410 (line in Coconut source)



_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #413 (line in Coconut source)
if TYPE_CHECKING:  #413 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_18'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #413 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #413 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_18'):  #413 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #413 (line in Coconut source)
        @_coconut.property  #413 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_18':  #413 (line in Coconut source)
            raise _coconut.NotImplementedError()  #413 (line in Coconut source)
else:  #413 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_18')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #413 (line in Coconut source)
        __slots__ = ()  #413 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #413 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #416 (line in Coconut source)

    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)

    @classmethod  #418 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #419 (line in Coconut source)
        return (fmap)(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #420 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #422 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #423 (line in Coconut source)



_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #426 (line in Coconut source)
if TYPE_CHECKING:  #426 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #426 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #426 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_19'):  #426 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #426 (line in Coconut source)
        @_coconut.property  #426 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_19':  #426 (line in Coconut source)
            raise _coconut.NotImplementedError()  #426 (line in Coconut source)
else:  #426 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #426 (line in Coconut source)
        __slots__ = ()  #426 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #426 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #429 (line in Coconut source)

    __slots__ = ()  #426 (line in Coconut source)
    _coconut_is_data = True  #426 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #426 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #426 (line in Coconut source)
    def __eq__(self, other):  #426 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #426 (line in Coconut source)
    def __hash__(self):  #426 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #426 (line in Coconut source)
    if not TYPE_CHECKING:  #426 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #426 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #426 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #426 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #426 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #426 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #426 (line in Coconut source)

    @classmethod  #431 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #432 (line in Coconut source)
        return (fmap)(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #433 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #435 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #436 (line in Coconut source)



_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #439 (line in Coconut source)
if TYPE_CHECKING:  #439 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #439 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #439 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_20]'):  #439 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #439 (line in Coconut source)
        @_coconut.property  #439 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_20]':  #439 (line in Coconut source)
            raise _coconut.NotImplementedError()  #439 (line in Coconut source)
else:  #439 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #439 (line in Coconut source)
        __slots__ = ()  #439 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #439 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #443 (line in Coconut source)

    __slots__ = ()  #439 (line in Coconut source)
    _coconut_is_data = True  #439 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #439 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #439 (line in Coconut source)
    def __eq__(self, other):  #439 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #439 (line in Coconut source)
    def __hash__(self):  #439 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #439 (line in Coconut source)
    if not TYPE_CHECKING:  #439 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #439 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #439 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #439 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #439 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #439 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #439 (line in Coconut source)

    @classmethod  #445 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #446 (line in Coconut source)
        return (fmap)(NonEmptyList, listOf1(arbitrary(tp)))  #447 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #449 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #450 (line in Coconut source)


# Properties:



class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]')])):  #456 (line in Coconut source)
    __slots__ = ()  #456 (line in Coconut source)
    _coconut_is_data = True  #456 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error')  #456 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #456 (line in Coconut source)
    def __eq__(self, other):  #456 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #456 (line in Coconut source)
    def __hash__(self):  #456 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #456 (line in Coconut source)
    if not TYPE_CHECKING:  #456 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #456 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #456 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #456 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #456 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error,) = _coconut.data_field_getters(5)  #456 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #456 (line in Coconut source)
    def __new__(cls, ok: _coconut.typing.Optional[bool], args: T.Tuple[str, ...]=(), labels: T.Tuple[str, ...]=(), messages: T.Tuple[str, ...]=(), error: _coconut.typing.Optional[BaseException]=None):  #456 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error))  #456 (line in Coconut source)
    if not TYPE_CHECKING:  #456 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #456 (line in Coconut source)



class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #465 (line in Coconut source)
    __slots__ = ()  #465 (line in Coconut source)
    _coconut_is_data = True  #465 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #465 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #465 (line in Coconut source)
    def __eq__(self, other):  #465 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #465 (line in Coconut source)
    def __hash__(self):  #465 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #465 (line in Coconut source)
    if not TYPE_CHECKING:  #465 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #465 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #465 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #465 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #465 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #465 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #465 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #465 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #465 (line in Coconut source)
    if not TYPE_CHECKING:  #465 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #465 (line in Coconut source)



class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]'), ("max_success", '_coconut.typing.Optional[int]')])):  #468 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #472 (line in Coconut source)
    __slots__ = ()  #468 (line in Coconut source)
    _coconut_is_data = True  #468 (line in Coconut source)
    __match_args__ = ('rose', 'max_success')  #468 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
    def __eq__(self, other):  #468 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #468 (line in Coconut source)
    def __hash__(self):  #468 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose, max_success,) = _coconut.data_field_getters(2)  #468 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)
    def __new__(cls, rose: _coconut.typing.Callable[[int, _random.Random], _Rose], max_success: _coconut.typing.Optional[int]=None):  #468 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rose, max_success))  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #468 (line in Coconut source)

    def __repr__(self) -> str:  #473 (line in Coconut source)
        return "<Property>"  #473 (line in Coconut source)



@_coconut_tco  #476 (line in Coconut source)
def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #476 (line in Coconut source)
    return _coconut_tail_call_of(_Rose)(_Outcome(ok))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #476 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #480 (line in Coconut source)
    try:  #481 (line in Coconut source)
        result = func()  #482 (line in Coconut source)
    except Exception as err:  #483 (line in Coconut source)
        return _coconut_tail_call_of(_Rose)(_Outcome(False, error=err))  #484 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #480 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #488 (line in Coconut source)
    import inspect  #489 (line in Coconut source)
    hints = T.get_type_hints(func)  #490 (line in Coconut source)
    return [hints.get(p.name, T.Any) for p in inspect.signature(func).parameters.values() if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #488 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def _function_property(func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()) -> Property:  #498 (line in Coconut source)
    if not types:  #501 (line in Coconut source)
        return _coconut_tail_call_of(Property)(lambda n, r: _call_rose(lambda: func(*args), n, r))  #501 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(arbitrary(types[0]), _coconut_partial(shrink, types[0]), lambda x: _function_property(func, types[1:], args + (x,)))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #498 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def property(prop: T.Any) -> Property:  #508 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None (success), or a function
    --  whose parameters are annotated with the types to generate; a
    --  function that raises (e.g. on a failed assert) fails
    """  #514 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #515 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #516 (line in Coconut source)
    if TYPE_CHECKING:  #516 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #516 (line in Coconut source)
    _coconut_match_temp_73 = Property  #516 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_73)):  #516 (line in Coconut source)
        _coconut_match_temp_74 = _coconut.getattr(_coconut_match_temp_73, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_73)  #516 (line in Coconut source)
        _coconut_case_match_check_0 = True  #516 (line in Coconut source)
    if _coconut_case_match_check_0:  #516 (line in Coconut source)
        _coconut_case_match_check_0 = False  #516 (line in Coconut source)
        if not _coconut_case_match_check_0:  #516 (line in Coconut source)
            if _coconut_match_temp_74:  #516 (line in Coconut source)
                if TYPE_CHECKING:  #516 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Property)  #516 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_case_match_to_0  #516 (line in Coconut source)
                else:  #516 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #516 (line in Coconut source)
                _coconut_case_match_check_0 = True  #516 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #516 (line in Coconut source)
            if not _coconut_match_temp_74:  #516 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_self_match(Property, _coconut_case_match_to_0)  #516 (line in Coconut source)
                _coconut_match_temp_77 = _coconut.getattr(Property, '__match_args__', ())  #516 (line in Coconut source)
                _coconut_match_temp_78 = _coconut.tuple(_coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_77[i]) for i in _coconut.range(0, _coconut.len(_coconut_match_temp_77)))  #516 (line in Coconut source)
                _coconut_case_match_check_0 = True  #516 (line in Coconut source)
            if _coconut_case_match_check_0:  #516 (line in Coconut source)
                _coconut_case_match_check_0 = False  #516 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #516 (line in Coconut source)
                    if _coconut_match_temp_76:  #516 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #516 (line in Coconut source)

                if not _coconut_case_match_check_0:  #516 (line in Coconut source)
                    if not _coconut_match_temp_76:  #516 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut.getattr(Property, '__match_args__', ())  # type: _coconut.typing.Any  #516 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_79) is not _coconut.tuple:  #516 (line in Coconut source)
                            raise _coconut.TypeError("Property.__match_args__ must be a tuple")  #516 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_79) < 0:  #516 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Property' only supports %s)" % (_coconut.len(_coconut_match_temp_79),))  #516 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #516 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #516 (line in Coconut source)
        return prop  #517 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #518 (line in Coconut source)
        if TYPE_CHECKING:  #518 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #518 (line in Coconut source)
            _coconut_match_temp_80 = False  # type: _coconut.bool  #518 (line in Coconut source)
        _coconut_case_match_check_0 = True  #518 (line in Coconut source)
        if _coconut_case_match_check_0:  #518 (line in Coconut source)
            _coconut_case_match_check_0 = False  #518 (line in Coconut source)
            if not _coconut_case_match_check_0:  #518 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, bool):  #518 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_self_match(bool, _coconut_case_match_to_0)  #518 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #518 (line in Coconut source)
                if _coconut_case_match_check_0:  #518 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #518 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #518 (line in Coconut source)
                        if _coconut_match_temp_80:  #518 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #518 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #518 (line in Coconut source)
                        if not _coconut_match_temp_80:  #518 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #518 (line in Coconut source)



            if not _coconut_case_match_check_0:  #518 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #518 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #518 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #518 (line in Coconut source)
            return _coconut_tail_call_of(Property)(const(_bool_rose(prop is not False)))  #519 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #520 (line in Coconut source)
        if TYPE_CHECKING:  #520 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #520 (line in Coconut source)
        _coconut_case_match_check_0 = True  #520 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #520 (line in Coconut source)
            _coconut_case_match_check_0 = False  #520 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #520 (line in Coconut source)
            if TYPE_CHECKING:  #520 (line in Coconut source)
                assert callable(prop)  #520 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #521 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #515 (line in Coconut source)
        if TYPE_CHECKING:  #515 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #515 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property):  #515 (line in Coconut source)
                _coconut.match_already_handled()  #515 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, bool):  #515 (line in Coconut source)
                _coconut.match_already_handled()  #515 (line in Coconut source)
            elif _coconut_case_match_to_0 is None:  #515 (line in Coconut source)
                _coconut.match_already_handled()  #515 (line in Coconut source)
            else:  #515 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #515 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #515 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #508 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #525 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #525 (line in Coconut source)


def _rose_for(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, seed: int, x: T.Any,) -> _Rose:  #529 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #537 (line in Coconut source)
    _coconut_where_tagged_0 = _map_rose(_coconut_partial(_with_arg, show_arg(x)), _call_rose(lambda: func(x), n, _random.Random(seed)))  #539 (line in Coconut source)


    return _coconut_where_tagged_0._replace(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #529 (line in Coconut source)


def _for_all_rose(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, r: _random.Random) -> _Rose:  #542 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #551 (line in Coconut source)


    return _rose_for(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #542 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def forAllShrinkShow(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #554 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(Property)(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #554 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def forAllShrink(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #566 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #566 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #575 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #575 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #583 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #583 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #587 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #587 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #591 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #595 (line in Coconut source)
    if cond:  #596 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #596 (line in Coconut source)
    return _coconut_tail_call_of(Property)(const(_bool_rose(None)))  #596 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #591 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #602 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #607 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #602 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #613 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #621 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=rose.outcome._replace(messages=rose.outcome.messages + (msg,))), prop)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #621 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #629 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=rose.outcome._replace(labels=rose.outcome.labels + (name,))), prop)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #629 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #637 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #644 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #647 (line in Coconut source)
    if cond:  #648 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #648 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #651 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #651 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #658 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(property(prop)._replace)(max_success=n)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #658 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def once(prop: T.Any) -> Property:  #665 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #665 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #672 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #677 (line in Coconut source)


    return (_Rose(_Outcome(None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True, labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)))) if (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #672 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #680 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(Property)(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #680 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #688 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #690 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #688 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #693 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(Property)(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #698 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #693 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]')])):  #704 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000)
    """  #715 (line in Coconut source)


    __slots__ = ()  #704 (line in Coconut source)
    _coconut_is_data = True  #704 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed')  #704 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #704 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #704 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #704 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #704 (line in Coconut source)
    def __eq__(self, other):  #704 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #704 (line in Coconut source)
    def __hash__(self):  #704 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #704 (line in Coconut source)
    if not TYPE_CHECKING:  #704 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #704 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #704 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #704 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #704 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed,) = _coconut.data_field_getters(6)  #704 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #704 (line in Coconut source)
    def __new__(cls, maxSuccess: int=100, maxDiscardRatio: int=10, maxSize: int=100, maxShrinks: int=1000, chatty: bool=True, seed: _coconut.typing.Optional[int]=None):  #704 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed))  #704 (line in Coconut source)
    if not TYPE_CHECKING:  #704 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #704 (line in Coconut source)

stdArgs = Args()  #718 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #721 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #724 (line in Coconut source)
    __slots__ = ()  #721 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure]], ...]]'  #721 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #721 (line in Coconut source)
    else:  #721 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure')  #721 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #721 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str')]), _coconut.union_variant):  #725 (line in Coconut source)
    __slots__ = ()  #725 (line in Coconut source)
    _coconut_is_data = True  #725 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output')  #725 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #725 (line in Coconut source)
    def __eq__(self, other):  #725 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #725 (line in Coconut source)
    def __hash__(self):  #725 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #725 (line in Coconut source)
    if not TYPE_CHECKING:  #725 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #725 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #725 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #725 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #725 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output,) = _coconut.data_field_getters(3)  #725 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #725 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #726 (line in Coconut source)
    __slots__ = ()  #726 (line in Coconut source)
    _coconut_is_data = True  #726 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #726 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #726 (line in Coconut source)
    def __eq__(self, other):  #726 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #726 (line in Coconut source)
    def __hash__(self):  #726 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #726 (line in Coconut source)
    if not TYPE_CHECKING:  #726 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #726 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #726 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #726 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #726 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #726 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #726 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str')]), _coconut.union_variant):  #727 (line in Coconut source)
    __slots__ = ()  #727 (line in Coconut source)
    _coconut_is_data = True  #727 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output')  #727 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #727 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #727 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #727 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #727 (line in Coconut source)
    def __eq__(self, other):  #727 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #727 (line in Coconut source)
    def __hash__(self):  #727 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #727 (line in Coconut source)
    if not TYPE_CHECKING:  #727 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #727 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #727 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #727 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #727 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output,) = _coconut.data_field_getters(6)  #727 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #727 (line in Coconut source)



if TYPE_CHECKING:  #721 (line in Coconut source)
    Result = Success | GaveUp | Failure  #721 (line in Coconut source)
else:  #721 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure)  #721 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #721 (line in Coconut source)
    Result = _coconut_union_Result  #721 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #737 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #740 (line in Coconut source)
    return (isinstance)(result, Success)  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #737 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #744 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #744 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #748 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #750 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #748 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #753 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #753 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #757 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in sorted(labels.items(), key=lambda item: (-item[1], item[0]))))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #757 (line in Coconut source)


def _failure(tests: int, rose: _Rose, args: Args) -> Result:  #764 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, args.maxShrinks)  #766 (line in Coconut source)
    _coconut_where_failed_0 = _coconut_where_final_0.outcome  #767 (line in Coconut source)
    _coconut_where_reason_0 = "Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)  #768 (line in Coconut source)
    _coconut_where_output_0 = ("*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(tests, "test") + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):" + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #769 (line in Coconut source)


    return Failure(tests, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #764 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("result", '_coconut.typing.Optional[Result]')])):  #776 (line in Coconut source)
    __slots__ = ()  #776 (line in Coconut source)
    _coconut_is_data = True  #776 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'result')  #776 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #776 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #776 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #776 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #776 (line in Coconut source)
    def __eq__(self, other):  #776 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #776 (line in Coconut source)
    def __hash__(self):  #776 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #776 (line in Coconut source)
    if not TYPE_CHECKING:  #776 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #776 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #776 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #776 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #776 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, result,) = _coconut.data_field_getters(4)  #776 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #776 (line in Coconut source)
    def __new__(cls, passed: int=0, discarded: int=0, labels: T.Dict[str, int]={}, result: _coconut.typing.Optional[Result]=None):  #776 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, result))  #776 (line in Coconut source)
    if not TYPE_CHECKING:  #776 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #776 (line in Coconut source)



if TYPE_CHECKING:  #779 (line in Coconut source)
    @_coconut_tco  #779 (line in Coconut source)
    def _test_once(args: Args, p: Property, max_success: int, rng: _random.Random, run: _Run) -> _Run:  #779 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #779 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #779 (line in Coconut source)
else:  #779 (line in Coconut source)
    @_coconut_tco  #779 (line in Coconut source)
    @_coconut_mark_as_match  #780 (line in Coconut source)
    def _test_once(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #779 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #779 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #779 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #779 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #779 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #779 (line in Coconut source)
        if TYPE_CHECKING:  #779 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #779 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #779 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #779 (line in Coconut source)
        if not _coconut_match_check_2:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #782 (line in Coconut source)
            _coconut_match_set_name_max_success = _coconut_sentinel  #782 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #782 (line in Coconut source)
            if TYPE_CHECKING:  #782 (line in Coconut source)
                max_success = _coconut_sentinel  #782 (line in Coconut source)
                run = _coconut_sentinel  #782 (line in Coconut source)
            if (4 <= _coconut_match_args_len <= 5) and ("max_success" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("run" in _coconut_match_kwargs)):  #782 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("max_success")  #782 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("run")  #782 (line in Coconut source)
                _coconut_match_set_name_max_success = _coconut_match_temp_81  #782 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_82  #782 (line in Coconut source)
                if not _coconut_match_kwargs:  #782 (line in Coconut source)
                    _coconut_match_check_2 = True  #782 (line in Coconut source)
            if _coconut_match_check_2:  #782 (line in Coconut source)
                if _coconut_match_set_name_max_success is not _coconut_sentinel:  #782 (line in Coconut source)
                    max_success = _coconut_match_set_name_max_success  #782 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #782 (line in Coconut source)
                    run = _coconut_match_set_name_run  #782 (line in Coconut source)
            if _coconut_match_check_2 and not (run.passed >= max_success):  #782 (line in Coconut source)
                _coconut_match_check_2 = False  #782 (line in Coconut source)

            if _coconut_match_check_2:  #782 (line in Coconut source)

                    if TYPE_CHECKING:  #782 (line in Coconut source)
                        assert run.passed >= max_success  #782 (line in Coconut source)
                    return _coconut_tail_call_of(run._replace)(result=Success(run.passed, dict(run.labels), "+++ OK, passed " + _plural(run.passed, "test") + ("." if not run.labels else ":" + _label_lines(run.labels, run.passed))))  #782 (line in Coconut source)

        if not _coconut_match_check_2:  #791 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #791 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #791 (line in Coconut source)
            _coconut_match_set_name_max_success = _coconut_sentinel  #791 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #791 (line in Coconut source)
            if TYPE_CHECKING:  #791 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #791 (line in Coconut source)
                args = _coconut_sentinel  #791 (line in Coconut source)
                max_success = _coconut_sentinel  #791 (line in Coconut source)
                run = _coconut_sentinel  #791 (line in Coconut source)
            if (4 <= _coconut_match_args_len <= 5) and ("args" not in _coconut_match_kwargs) and ("max_success" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("run" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #791 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("max_success")  #791 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("run")  #791 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_83  #791 (line in Coconut source)
                _coconut_match_set_name_max_success = _coconut_match_temp_84  #791 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_85  #791 (line in Coconut source)
                if not _coconut_match_kwargs:  #791 (line in Coconut source)
                    _coconut_match_check_2 = True  #791 (line in Coconut source)
            if _coconut_match_check_2:  #791 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #791 (line in Coconut source)
                    args = _coconut_match_set_name_args  #791 (line in Coconut source)
                if _coconut_match_set_name_max_success is not _coconut_sentinel:  #791 (line in Coconut source)
                    max_success = _coconut_match_set_name_max_success  #791 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #791 (line in Coconut source)
                    run = _coconut_match_set_name_run  #791 (line in Coconut source)
            if _coconut_match_check_2 and not (run.discarded >= args.maxDiscardRatio * max_success):  #791 (line in Coconut source)
                _coconut_match_check_2 = False  #791 (line in Coconut source)

            if _coconut_match_check_2:  #791 (line in Coconut source)

                    if TYPE_CHECKING:  #791 (line in Coconut source)
                        assert run.discarded >= args.maxDiscardRatio * max_success  #791 (line in Coconut source)
                    return _coconut_tail_call_of(run._replace)(result=GaveUp(run.passed, run.discarded, "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(run.discarded) + " discarded tests."))  #791 (line in Coconut source)

        if not _coconut_match_check_2:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #800 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #800 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #800 (line in Coconut source)
            _coconut_match_set_name_max_success = _coconut_sentinel  #800 (line in Coconut source)
            _coconut_match_set_name_rng = _coconut_sentinel  #800 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #800 (line in Coconut source)
            if TYPE_CHECKING:  #800 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #800 (line in Coconut source)
                args = _coconut_sentinel  #800 (line in Coconut source)
                p = _coconut_sentinel  #800 (line in Coconut source)
                max_success = _coconut_sentinel  #800 (line in Coconut source)
                rng = _coconut_sentinel  #800 (line in Coconut source)
                run = _coconut_sentinel  #800 (line in Coconut source)
            if (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("max_success" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("run" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #800 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #800 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("max_success")  #800 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rng")  #800 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("run")  #800 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_86  #800 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_87  #800 (line in Coconut source)
                _coconut_match_set_name_max_success = _coconut_match_temp_88  #800 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_89  #800 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_90  #800 (line in Coconut source)
                if not _coconut_match_kwargs:  #800 (line in Coconut source)
                    _coconut_match_check_2 = True  #800 (line in Coconut source)
            if _coconut_match_check_2:  #800 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #800 (line in Coconut source)
                    args = _coconut_match_set_name_args  #800 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #800 (line in Coconut source)
                    p = _coconut_match_set_name_p  #800 (line in Coconut source)
                if _coconut_match_set_name_max_success is not _coconut_sentinel:  #800 (line in Coconut source)
                    max_success = _coconut_match_set_name_max_success  #800 (line in Coconut source)
                if _coconut_match_set_name_rng is not _coconut_sentinel:  #800 (line in Coconut source)
                    rng = _coconut_match_set_name_rng  #800 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #800 (line in Coconut source)
                    run = _coconut_match_set_name_run  #800 (line in Coconut source)

            if _coconut_match_check_2:  #800 (line in Coconut source)

                    rose = p.rose(min(args.maxSize, (run.passed * args.maxSize) // max_success + run.discarded // 10), rng)  #801 (line in Coconut source)
                    _coconut_case_match_to_1 = rose.outcome.ok  #802 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #803 (line in Coconut source)
                    if TYPE_CHECKING:  #803 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #803 (line in Coconut source)
                    if _coconut_case_match_to_1 is None:  #803 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #803 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #803 (line in Coconut source)
                        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #803 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #804 (line in Coconut source)
                        if TYPE_CHECKING:  #804 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #804 (line in Coconut source)
                        if _coconut_case_match_to_1 is True:  #804 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #804 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #804 (line in Coconut source)
                            return _coconut_tail_call_of(run._replace)(passed=run.passed + 1, labels=reduce(lambda labels, name: labels | {name: labels.get(name, 0) + 1}, rose.outcome.labels, run.labels))  #804 (line in Coconut source)
                    return _coconut_tail_call_of(run._replace)(result=_failure(run.passed + 1, rose, args))  #808 (line in Coconut source)



        if _coconut_match_check_2 is False:  #779 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args)  #779 (line in Coconut source)




def _check(args: Args, prop: T.Any) -> Result:  #811 (line in Coconut source)
    _coconut_where_p_0 = property(prop)  #813 (line in Coconut source)


    return (T.cast)(Result, (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None, iterate(_coconut_partial(_test_once, args, _coconut_where_p_0, (args.maxSuccess if (__coconut_none_coalesce_2__ := _coconut_where_p_0.max_success) is None else __coconut_none_coalesce_2__), _random.Random(args.seed)), _Run()))), (0))).result)  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #811 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #816 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #816 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #820 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #820 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #827 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #830 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #827 (line in Coconut source)


def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #834 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #837 (line in Coconut source)
    return (fmap)(const(()), quickCheckWithResult(args, prop))  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #834 (line in Coconut source)


@_coconut_tco  #841 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #841 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #846 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #841 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #850 (line in Coconut source)
    result = _check(args, prop)  #851 (line in Coconut source)
    if not isSuccess(result):  #852 (line in Coconut source)
        raise AssertionError(result.output)  #853 (line in Coconut source)
    return ()  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #850 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #857 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #862 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #857 (line in Coconut source)


__all__ = ["Gen", "asGen", "choose", "elements", "oneof", "frequency", "sized", "getSize", "resize", "scale", "vectorOf", "listOf", "listOf1", "suchThat", "suchThatMaybe", "sublistOf", "shuffle", "generate", "sample_", "sample", "arbitrary", "vector", "shrinkIntegral", "shrinkList", "shrink", "Positive", "NonNegative", "NonZero", "NonEmptyList", "Property", "property", "forAllShrinkShow", "forAllShrink", "forAll", "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d", "counterexample", "label", "collect", "classify", "noShrinking", "withMaxSuccess", "once", "conjoin", "disjoin", "Args", "stdArgs", "Result", "Success", "GaveUp", "Failure", "isSuccess", "quickCheckWithResult", "quickCheckResult", "quickCheckWith", "quickCheck", "assertProperty"]  #866 (line in Coconut source)
