#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfe9409d

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Test/QuickCheck/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
generated field by field from their annotations. A function type (int -> str,
or Fun[int, str]) generates a random function, which shows what it gave for
the arguments it was called with.

Since custom operators bind more tightly than comparisons, write
(x > 0) ==> (x == 1) with parentheses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #28 (line in Coconut source)
import statistics as _statistics  #29 (line in Coconut source)
import random as _random  #30 (line in Coconut source)
import string as _string  #31 (line in Coconut source)
import builtins as _builtins  #32 (line in Coconut source)
import collections.abc as _abc  #33 (line in Coconut source)

from prelude.base.instances import defines  #35 (line in Coconut source)
from prelude.base.instances import method  #35 (line in Coconut source)
from prelude.util import type_parts  #36 (line in Coconut source)
from prelude.util import field_types  #36 (line in Coconut source)
from prelude.util import _union_variants  #36 (line in Coconut source)
from prelude.base.classes import Monadic  #37 (line in Coconut source)
from prelude.base.classes import asActionOf  #37 (line in Coconut source)
from prelude.base.classes import fmap  #37 (line in Coconut source)
from prelude.base.types import Unit  #38 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import Just  #38 (line in Coconut source)
from prelude.base.types import nothing  #38 (line in Coconut source)
from prelude.base.types import Either  #38 (line in Coconut source)
from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Right  #38 (line in Coconut source)
from prelude.base.types import maybe  #38 (line in Coconut source)
from prelude.base.show import show  #39 (line in Coconut source)
from prelude.base.io import IO  #40 (line in Coconut source)
from prelude.base.io import unIO  #40 (line in Coconut source)
from prelude.base.enum import minBound  #41 (line in Coconut source)
from prelude.base.enum import maxBound  #41 (line in Coconut source)
from prelude.base.enum import enumFrom  #41 (line in Coconut source)
from prelude.base.foldable import find  #42 (line in Coconut source)
from prelude.System.Timeout import timeout as _timeout  #43 (line in Coconut source)


# Generators:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.Tuple['_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('run',)  #49 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class Gen(_coconut_data_fields_Gen[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #53 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('run',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        run: _coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @staticmethod  #54 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #55 (line in Coconut source)
        return Gen(const(x))  #55 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Gen:  #57 (line in Coconut source)
        return Gen(lambda n, r: func(self.run(n, r)))  #58 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Gen[_coconut_typevar_B_0]]) -> Gen[_coconut_typevar_B_0]:  #60 (line in Coconut source)
        return Gen(lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #61 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return "<Gen>"  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #63 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def asGen(g: Gen[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #66 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, Gen.__pure__(None))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #66 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #74 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #78 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #80 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #74 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #83 (line in Coconut source)

def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #83 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #86 (line in Coconut source)
    return Gen(lambda _, r: r.choice(xs))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #83 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #90 (line in Coconut source)

def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #90 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #93 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choice(gens)).run(n, r))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #90 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #97 (line in Coconut source)

def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #97 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #101 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #97 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #105 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #105 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #108 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #109 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #105 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #116 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #116 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #119 (line in Coconut source)
    return Gen(lambda _, r: g.run(n, r))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #116 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #123 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #123 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #126 (line in Coconut source)
    return Gen(lambda n, r: g.run(func(n), r))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #123 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #130 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #130 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #133 (line in Coconut source)
    return Gen(lambda n, r: [g.run(n, r) for _ in range(k)])  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #130 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #137 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #137 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #141 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #137 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #145 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #145 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #149 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #145 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #153 (line in Coconut source)
    return (  #154 (line in Coconut source)
        (next)(  #158 (line in Coconut source)
        (filter)(pred,  #157 (line in Coconut source)
        (fmap)(lambda k: g.run(k, r),  #156 (line in Coconut source)
        iterate(lambda k: k + 1, n)))))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #153 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #162 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #162 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #166 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #162 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #170 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #170 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #174 (line in Coconut source)
    return Gen(lambda n, r: find(pred, map(lambda k: g.run(k, r), range(n, 2 * n + 20))))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #170 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #178 (line in Coconut source)

def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #178 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #181 (line in Coconut source)
    return Gen(lambda _, r: [x for x in xs if r.random() < 0.5])  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #178 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #185 (line in Coconut source)

def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #185 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #188 (line in Coconut source)
    return Gen(lambda _, r: r.sample(list(xs), len(xs)))  #189 (line in Coconut source)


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


@_coconut_tco  #212 (line in Coconut source)
def sample(g: Gen[T.Any]) -> IO[Unit]:  #212 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #217 (line in Coconut source)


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
def _mentions(tp: T.Any, owner: T.Any) -> bool:  #230 (line in Coconut source)
    """Whether a field of type tp can hold an owner."""  #231 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #233 (line in Coconut source)


    if _coconut_where_origin_0 is owner:  #232 (line in Coconut source)
        return True  #232 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(((_mentions)(arg, owner) for arg in _coconut_where_args_0))  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #230 (line in Coconut source)


def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #236 (line in Coconut source)
    """A cls, which is owner or a variant of it, halving the size for the fields that are (or contain) owners."""  #237 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #239 (line in Coconut source)


    return Gen(lambda n, r: cls(*(arbitrary(tp).run(n // 2 if (_mentions)(tp, owner) else n, r) for tp in _coconut_where_types_0)))  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #236 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #242 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #243 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #245 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #246 (line in Coconut source)
    _coconut_where_simple_0 = [  #247 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #248 (line in Coconut source)
        if not _builtins.any(((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #249 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #242 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def arbitrary(tp: T.Any=int) -> Gen[T.Any]:  #253 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #260 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #262 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_1, _coconut_where_args_1, tp)  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #253 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #265 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #265 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #266 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #265 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #265 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
        if not _coconut_match_check_0:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #268 (line in Coconut source)
                origin = _coconut_sentinel  #268 (line in Coconut source)
                args = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #268 (line in Coconut source)
                args = _coconut_match_set_name_args  #268 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #268 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_0 = False  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #269 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #269 (line in Coconut source)
                origin = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #269 (line in Coconut source)
                if origin is T.Any or origin is int:  #269 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #269 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_0 = False  #269 (line in Coconut source)

        if not _coconut_match_check_0:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
            if _coconut_match_args_len == 3:  #270 (line in Coconut source)
                if _coconut_match_args[0] == float:  #270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                        _coconut_match_check_0 = True  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)

                return Gen(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #270 (line in Coconut source)

        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
            if _coconut_match_args_len == 3:  #271 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
            if _coconut_match_args_len == 3:  #272 (line in Coconut source)
                if _coconut_match_args[0] == str:  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)

                return Gen(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #272 (line in Coconut source)

        if not _coconut_match_check_0:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #273 (line in Coconut source)
                origin = _coconut_sentinel  #273 (line in Coconut source)
                tp = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #273 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #273 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #273 (line in Coconut source)
                if origin is type(None) or tp is None:  #273 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #273 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_0 = False  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #274 (line in Coconut source)
                args = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #274 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                args = _coconut_match_set_name_args  #274 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #274 (line in Coconut source)


        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #276 (line in Coconut source)
                elem_tp = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 3:  #276 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #276 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #276 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #276 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_1[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #276 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #276 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #276 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #277 (line in Coconut source)
                args = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #277 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                args = _coconut_match_set_name_args  #277 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #278 (line in Coconut source)
                origin = _coconut_sentinel  #278 (line in Coconut source)
                args = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #278 (line in Coconut source)
                args = _coconut_match_set_name_args  #278 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #278 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #278 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #279 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_0 = False  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #281 (line in Coconut source)
                origin = _coconut_sentinel  #281 (line in Coconut source)
                args = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #281 (line in Coconut source)
                args = _coconut_match_set_name_args  #281 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #281 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #281 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #282 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #281 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    _coconut_match_check_0 = False  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #284 (line in Coconut source)
                origin = _coconut_sentinel  #284 (line in Coconut source)
                args = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_0 = True  #284 (line in Coconut source)
            if _coconut_match_check_0:  #284 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #284 (line in Coconut source)
                args = _coconut_match_set_name_args  #284 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #284 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  #285 (line in Coconut source)
                else:  #284 (line in Coconut source)
                    _coconut_match_check_0 = False  #284 (line in Coconut source)

        if not _coconut_match_check_0:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #287 (line in Coconut source)
                origin = _coconut_sentinel  #287 (line in Coconut source)
                args = _coconut_sentinel  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #287 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_0 = True  #287 (line in Coconut source)
            if _coconut_match_check_0:  #287 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #287 (line in Coconut source)
                args = _coconut_match_set_name_args  #287 (line in Coconut source)
                if origin is Maybe or origin is Just:  #287 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)(  #287 (line in Coconut source)
                        [(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #288 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_0 = False  #287 (line in Coconut source)

        if not _coconut_match_check_0:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #290 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #290 (line in Coconut source)
                args = _coconut_sentinel  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #290 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #290 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_0 = True  #290 (line in Coconut source)
            if _coconut_match_check_0:  #290 (line in Coconut source)
                args = _coconut_match_set_name_args  #290 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #290 (line in Coconut source)
                        [(fmap)(Left,  #292 (line in Coconut source)
                        arbitrary(args[  #293 (line in Coconut source)
                        0] if args else int)),  #292 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #293 (line in Coconut source)

        if not _coconut_match_check_0:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #296 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #296 (line in Coconut source)
                args = _coconut_sentinel  #296 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #296 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #296 (line in Coconut source)
                    if not _coconut_match_kwargs:  #296 (line in Coconut source)
                        _coconut_match_check_0 = True  #296 (line in Coconut source)
            if _coconut_match_check_0:  #296 (line in Coconut source)
                args = _coconut_match_set_name_args  #296 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #296 (line in Coconut source)

        if not _coconut_match_check_0:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #297 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #297 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #297 (line in Coconut source)
                origin = _coconut_sentinel  #297 (line in Coconut source)
                args = _coconut_sentinel  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #297 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #297 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_0 = True  #297 (line in Coconut source)
            if _coconut_match_check_0:  #297 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #297 (line in Coconut source)
                args = _coconut_match_set_name_args  #297 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #297 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #297 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_0 = False  #297 (line in Coconut source)

        if not _coconut_match_check_0:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #298 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #298 (line in Coconut source)
                origin = _coconut_sentinel  #298 (line in Coconut source)
                args = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #298 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_0 = True  #298 (line in Coconut source)
            if _coconut_match_check_0:  #298 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #298 (line in Coconut source)
                args = _coconut_match_set_name_args  #298 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #298 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #298 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    _coconut_match_check_0 = False  #298 (line in Coconut source)

        if not _coconut_match_check_0:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #299 (line in Coconut source)
                tp = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #299 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_0 = True  #299 (line in Coconut source)
            if _coconut_match_check_0:  #299 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #299 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #300 (line in Coconut source)



        if _coconut_match_check_0 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args)  #265 (line in Coconut source)




@_coconut_tco  #303 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen[T.List[T.Any]]:  #303 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #303 (line in Coconut source)


def _quot2(i: int) -> int:  #310 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #310 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #314 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #318 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #314 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #322 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #324 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #325 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #326 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #327 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #323 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #322 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #331 (line in Coconut source)
    if (isinstance)(xs, str):  #332 (line in Coconut source)
        return y  #332 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #331 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #335 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #340 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #342 (line in Coconut source)
    _coconut_where_removals_0 = (  #343 (line in Coconut source)
        xs[:i] + xs[i + k:]  #344 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #345 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #346 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #348 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #349 (line in Coconut source)
        for i, x in enumerate(xs)  #350 (line in Coconut source)
        for y in shrink_elem(x))  #351 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #335 (line in Coconut source)


def _shrink_tuple(  #355 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]  #356 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #357 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #355 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #361 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #365 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #367 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_2, _coconut_where_args_2, x)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #361 (line in Coconut source)


if TYPE_CHECKING:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #370 (line in Coconut source)
        """shrink, given tp's origin and args."""  #370 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #371 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)
        """shrink, given tp's origin and args."""  #370 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #370 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #370 (line in Coconut source)
        if not _coconut_match_check_1:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #373 (line in Coconut source)
                args = _coconut_sentinel  #373 (line in Coconut source)
                x = _coconut_sentinel  #373 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #373 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #373 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #373 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_1 = True  #373 (line in Coconut source)
            if _coconut_match_check_1:  #373 (line in Coconut source)
                args = _coconut_match_set_name_args  #373 (line in Coconut source)
                x = _coconut_match_set_name_x  #373 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #373 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #373 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_1 = False  #373 (line in Coconut source)

        if not _coconut_match_check_1:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #374 (line in Coconut source)
                x = _coconut_sentinel  #374 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #374 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #374 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #374 (line in Coconut source)
                    if not _coconut_match_kwargs:  #374 (line in Coconut source)
                        _coconut_match_check_1 = True  #374 (line in Coconut source)
            if _coconut_match_check_1:  #374 (line in Coconut source)
                x = _coconut_match_set_name_x  #374 (line in Coconut source)

                return [False,] if x else []  #374 (line in Coconut source)

        if not _coconut_match_check_1:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #375 (line in Coconut source)
                origin = _coconut_sentinel  #375 (line in Coconut source)
                x = _coconut_sentinel  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #375 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_1 = True  #375 (line in Coconut source)
            if _coconut_match_check_1:  #375 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #375 (line in Coconut source)

                    if (isinstance)(x, bool):  #376 (line in Coconut source)
                        return []  #376 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #376 (line in Coconut source)
                else:  #375 (line in Coconut source)
                    _coconut_match_check_1 = False  #375 (line in Coconut source)

        if not _coconut_match_check_1:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
                x = _coconut_sentinel  #378 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                if _coconut_match_args[0] == float:  #378 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #378 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                        _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                x = _coconut_match_set_name_x  #378 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #379 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #379 (line in Coconut source)
                x = _coconut_sentinel  #379 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                if _coconut_match_args[0] == str:  #379 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #379 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                        _coconut_match_check_1 = True  #379 (line in Coconut source)
            if _coconut_match_check_1:  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  #379 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #379 (line in Coconut source)

        if not _coconut_match_check_1:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #380 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #380 (line in Coconut source)
                args = _coconut_sentinel  #380 (line in Coconut source)
                x = _coconut_sentinel  #380 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #380 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #380 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #380 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_9  #380 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #380 (line in Coconut source)
                    if not _coconut_match_kwargs:  #380 (line in Coconut source)
                        _coconut_match_check_1 = True  #380 (line in Coconut source)
            if _coconut_match_check_1:  #380 (line in Coconut source)
                args = _coconut_match_set_name_args  #380 (line in Coconut source)
                x = _coconut_match_set_name_x  #380 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #380 (line in Coconut source)


        if not _coconut_match_check_1:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #382 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #382 (line in Coconut source)
                elem_tp = _coconut_sentinel  #382 (line in Coconut source)
                x = _coconut_sentinel  #382 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #382 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #382 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #382 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut_match_temp_11[1] == Ellipsis):  #382 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_11[0]  #382 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #382 (line in Coconut source)
                x = _coconut_match_set_name_x  #382 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #382 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #382 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #382 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #383 (line in Coconut source)
                args = _coconut_sentinel  #383 (line in Coconut source)
                x = _coconut_sentinel  #383 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #383 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #383 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #383 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_13  #383 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                args = _coconut_match_set_name_args  #383 (line in Coconut source)
                x = _coconut_match_set_name_x  #383 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #383 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                origin = _coconut_sentinel  #384 (line in Coconut source)
                args = _coconut_sentinel  #384 (line in Coconut source)
                x = _coconut_sentinel  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #384 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #384 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #384 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                args = _coconut_match_set_name_args  #384 (line in Coconut source)
                x = _coconut_match_set_name_x  #384 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #384 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #384 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #385 (line in Coconut source)
                else:  #384 (line in Coconut source)
                    _coconut_match_check_1 = False  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #387 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #387 (line in Coconut source)
                origin = _coconut_sentinel  #387 (line in Coconut source)
                args = _coconut_sentinel  #387 (line in Coconut source)
                x = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #387 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #387 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #387 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #387 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #387 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_1 = True  #387 (line in Coconut source)
            if _coconut_match_check_1:  #387 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #387 (line in Coconut source)
                args = _coconut_match_set_name_args  #387 (line in Coconut source)
                x = _coconut_match_set_name_x  #387 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #387 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #388 (line in Coconut source)
                else:  #387 (line in Coconut source)
                    _coconut_match_check_1 = False  #387 (line in Coconut source)

        if not _coconut_match_check_1:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #390 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #390 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #390 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #390 (line in Coconut source)
                origin = _coconut_sentinel  #390 (line in Coconut source)
                args = _coconut_sentinel  #390 (line in Coconut source)
                x = _coconut_sentinel  #390 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #390 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #390 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #390 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_21  #390 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_22  #390 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_1 = True  #390 (line in Coconut source)
            if _coconut_match_check_1:  #390 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #390 (line in Coconut source)
                args = _coconut_match_set_name_args  #390 (line in Coconut source)
                x = _coconut_match_set_name_x  #390 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #390 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #391 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut_match_check_1 = False  #390 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #393 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #393 (line in Coconut source)
                origin = _coconut_sentinel  #393 (line in Coconut source)
                args = _coconut_sentinel  #393 (line in Coconut source)
                y = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #393 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just):  #393 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  #393 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #393 (line in Coconut source)
                args = _coconut_match_set_name_args  #393 (line in Coconut source)
                y = _coconut_match_set_name_y  #393 (line in Coconut source)
                if origin is Maybe or origin is Just:  #393 (line in Coconut source)

                    return [nothing,] + [  #393 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #394 (line in Coconut source)
                else:  #393 (line in Coconut source)
                    _coconut_match_check_1 = False  #393 (line in Coconut source)

        if not _coconut_match_check_1:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
            if TYPE_CHECKING:  #396 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #396 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #396 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #396 (line in Coconut source)
                args = _coconut_sentinel  #396 (line in Coconut source)
                l = _coconut_sentinel  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #396 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #396 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #396 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2]  #396 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Left):  #396 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  #396 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #396 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_27[0]  #396 (line in Coconut source)
                            if not _coconut_match_kwargs:  #396 (line in Coconut source)
                                _coconut_match_check_1 = True  #396 (line in Coconut source)
            if _coconut_match_check_1:  #396 (line in Coconut source)
                args = _coconut_match_set_name_args  #396 (line in Coconut source)
                l = _coconut_match_set_name_l  #396 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #396 (line in Coconut source)

        if not _coconut_match_check_1:  #397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #397 (line in Coconut source)
            if TYPE_CHECKING:  #397 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #397 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #397 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #397 (line in Coconut source)
                args = _coconut_sentinel  #397 (line in Coconut source)
                r = _coconut_sentinel  #397 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #397 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #397 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2]  #397 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Right):  #397 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1)  #397 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #397 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_29[0]  #397 (line in Coconut source)
                            if not _coconut_match_kwargs:  #397 (line in Coconut source)
                                _coconut_match_check_1 = True  #397 (line in Coconut source)
            if _coconut_match_check_1:  #397 (line in Coconut source)
                args = _coconut_match_set_name_args  #397 (line in Coconut source)
                r = _coconut_match_set_name_r  #397 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #397 (line in Coconut source)

        if not _coconut_match_check_1:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #398 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #398 (line in Coconut source)
                origin = _coconut_sentinel  #398 (line in Coconut source)
                args = _coconut_sentinel  #398 (line in Coconut source)
                x = _coconut_sentinel  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #398 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #398 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #398 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_30  #398 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_31  #398 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_1 = True  #398 (line in Coconut source)
            if _coconut_match_check_1:  #398 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #398 (line in Coconut source)
                args = _coconut_match_set_name_args  #398 (line in Coconut source)
                x = _coconut_match_set_name_x  #398 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #398 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #402 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #403 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #399 (line in Coconut source)
                        lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #400 (line in Coconut source)

                else:  #398 (line in Coconut source)
                    _coconut_match_check_1 = False  #398 (line in Coconut source)

        if not _coconut_match_check_1:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #404 (line in Coconut source)
            if _coconut_match_args_len == 3:  #404 (line in Coconut source)
                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                    _coconut_match_check_1 = True  #404 (line in Coconut source)
            if _coconut_match_check_1:  #404 (line in Coconut source)

                return []  #404 (line in Coconut source)



        if _coconut_match_check_1 is False:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args)  #370 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #407 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #408 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #407 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #414 (line in Coconut source)
if TYPE_CHECKING:  #414 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_17'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_17]):  #414 (line in Coconut source)
        __match_args__ = ('getPositive',)  #414 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_17'):  #414 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #414 (line in Coconut source)
        @_coconut.property  #414 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_17':  #414 (line in Coconut source)
            raise _coconut.NotImplementedError()  #414 (line in Coconut source)
else:  #414 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_17')]), _coconut.typing.Generic[_coconut_typevar_A_17]):  #414 (line in Coconut source)
        __slots__ = ()  #414 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_17], _coconut.typing.Generic[_coconut_typevar_A_17]):  #414 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #418 (line in Coconut source)

    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ('getPositive',)  #414 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        getPositive: _coconut_typevar_A_17  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)

    @classmethod  #420 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #421 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #422 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #424 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #425 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #425 (line in Coconut source)

_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #428 (line in Coconut source)
if TYPE_CHECKING:  #428 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_18'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #428 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #428 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_18'):  #428 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_18':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_18')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #428 (line in Coconut source)
        __slots__ = ()  #428 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #428 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #431 (line in Coconut source)

    __slots__ = ()  #428 (line in Coconut source)
    _coconut_is_data = True  #428 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #428 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #428 (line in Coconut source)
    def __eq__(self, other):  #428 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #428 (line in Coconut source)
    def __hash__(self):  #428 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #428 (line in Coconut source)
    if not TYPE_CHECKING:  #428 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_18  #428 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #428 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #428 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #428 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #428 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #428 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #428 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #428 (line in Coconut source)

    @classmethod  #433 (line in Coconut source)
    @_coconut_tco  #434 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #434 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #435 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #437 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #438 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #438 (line in Coconut source)

_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #441 (line in Coconut source)
if TYPE_CHECKING:  #441 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #441 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #441 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_19'):  #441 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #441 (line in Coconut source)
        @_coconut.property  #441 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_19':  #441 (line in Coconut source)
            raise _coconut.NotImplementedError()  #441 (line in Coconut source)
else:  #441 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #441 (line in Coconut source)
        __slots__ = ()  #441 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #441 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #444 (line in Coconut source)

    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        getNonZero: _coconut_typevar_A_19  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)

    @classmethod  #446 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #447 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #448 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #450 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #451 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #451 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #454 (line in Coconut source)
if TYPE_CHECKING:  #454 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #454 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #454 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_20]'):  #454 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #454 (line in Coconut source)
        @_coconut.property  #454 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_20]':  #454 (line in Coconut source)
            raise _coconut.NotImplementedError()  #454 (line in Coconut source)
else:  #454 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #454 (line in Coconut source)
        __slots__ = ()  #454 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #454 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #458 (line in Coconut source)

    __slots__ = ()  #454 (line in Coconut source)
    _coconut_is_data = True  #454 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #454 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #454 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #454 (line in Coconut source)
    def __eq__(self, other):  #454 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #454 (line in Coconut source)
    def __hash__(self):  #454 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_20]  #454 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #454 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #454 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #454 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #454 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #454 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #454 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #454 (line in Coconut source)

    @classmethod  #460 (line in Coconut source)
    @_coconut_tco  #461 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #461 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #462 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #464 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #465 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #465 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #471 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #485 (line in Coconut source)


    __slots__ = ()  #471 (line in Coconut source)
    _coconut_is_data = True  #471 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #471 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #471 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #471 (line in Coconut source)
    def __eq__(self, other):  #471 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #471 (line in Coconut source)
    def __hash__(self):  #471 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #471 (line in Coconut source)
    if not TYPE_CHECKING:  #471 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #471 (line in Coconut source)
        args: T.Tuple[str, ...]  #471 (line in Coconut source)
        labels: T.Tuple[str, ...]  #471 (line in Coconut source)
        messages: T.Tuple[str, ...]  #471 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #471 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #471 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #471 (line in Coconut source)
        options: T.Dict[str, T.Any]  #471 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #471 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #471 (line in Coconut source)
    def __new__(cls,  #471 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #472 (line in Coconut source)
        args: T.Tuple[str, ...]=(),  #473 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #474 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #475 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #476 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #477 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #478 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #479 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #480 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #471 (line in Coconut source)
    if not TYPE_CHECKING:  #471 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #471 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #471 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #471 (line in Coconut source)

class Discard(Exception):  #488 (line in Coconut source)
    """What discard raises."""  #489 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #492 (line in Coconut source)
    __slots__ = ()  #492 (line in Coconut source)
    _coconut_is_data = True  #492 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #492 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #492 (line in Coconut source)
    def __eq__(self, other):  #492 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #492 (line in Coconut source)
    def __hash__(self):  #492 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #492 (line in Coconut source)
    if not TYPE_CHECKING:  #492 (line in Coconut source)
        outcome: _Outcome  #492 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #492 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #492 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #492 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #492 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #492 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #492 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #492 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #492 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #492 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #492 (line in Coconut source)
    if not TYPE_CHECKING:  #492 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #492 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #492 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #492 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #495 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #499 (line in Coconut source)
    __slots__ = ()  #495 (line in Coconut source)
    _coconut_is_data = True  #495 (line in Coconut source)
    __match_args__ = ('rose',)  #495 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #495 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #495 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #495 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #495 (line in Coconut source)
    def __eq__(self, other):  #495 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #495 (line in Coconut source)
    def __hash__(self):  #495 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #495 (line in Coconut source)
    if not TYPE_CHECKING:  #495 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #495 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #495 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #495 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #495 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #495 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #495 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #495 (line in Coconut source)

    def __repr__(self) -> str:  #500 (line in Coconut source)
        return "<Property>"  #500 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #500 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #503 (line in Coconut source)
    return _Rose(_Outcome(ok))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #503 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #507 (line in Coconut source)
    try:  #508 (line in Coconut source)
        result = func()  #509 (line in Coconut source)
    except Discard:  #510 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #511 (line in Coconut source)
    except Exception as err:  #512 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #513 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #507 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #517 (line in Coconut source)
    import inspect  #518 (line in Coconut source)
    hints = T.get_type_hints(func)  #519 (line in Coconut source)
    return [  #520 (line in Coconut source)
        hints.get(p.name, T.Any)  #521 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #522 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #517 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def _function_property(  #527 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()  #528 (line in Coconut source)
    ) -> Property:  #529 (line in Coconut source)
    if not types:  #530 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #530 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #530 (line in Coconut source)
        arbitrary(types[0]),  #531 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #532 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #527 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def property(prop: T.Any) -> Property:  #537 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #544 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #545 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #546 (line in Coconut source)
    if TYPE_CHECKING:  #546 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #546 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #546 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #546 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #546 (line in Coconut source)
            _coconut_case_match_check_0 = True  #546 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #546 (line in Coconut source)
        return prop  #547 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #548 (line in Coconut source)
        if TYPE_CHECKING:  #548 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #548 (line in Coconut source)
        _coconut_case_match_check_0 = True  #548 (line in Coconut source)
        if _coconut_case_match_check_0:  #548 (line in Coconut source)
            _coconut_case_match_check_0 = False  #548 (line in Coconut source)
            if not _coconut_case_match_check_0:  #548 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #548 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #548 (line in Coconut source)

            if not _coconut_case_match_check_0:  #548 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #548 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #548 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #548 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #549 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #550 (line in Coconut source)
        if TYPE_CHECKING:  #550 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #550 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #550 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  #550 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #550 (line in Coconut source)
                _coconut_case_match_check_0 = True  #550 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #550 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #551 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #552 (line in Coconut source)
        if TYPE_CHECKING:  #552 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #552 (line in Coconut source)
        _coconut_case_match_check_0 = True  #552 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #552 (line in Coconut source)
            _coconut_case_match_check_0 = False  #552 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #552 (line in Coconut source)
            if TYPE_CHECKING:  #552 (line in Coconut source)
                assert type(prop) is tuple and not prop  #552 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #553 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #554 (line in Coconut source)
        if TYPE_CHECKING:  #554 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #554 (line in Coconut source)
        _coconut_case_match_check_0 = True  #554 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #554 (line in Coconut source)
            _coconut_case_match_check_0 = False  #554 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                assert callable(prop)  #554 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #555 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #545 (line in Coconut source)
        if TYPE_CHECKING:  #545 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #545 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, IO):  #545 (line in Coconut source)
                _coconut.match_already_handled()  #545 (line in Coconut source)
            else:  #545 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #545 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #545 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #537 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #559 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #559 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def _rose_for(  #563 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #564 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #565 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #566 (line in Coconut source)
    n: int,  #567 (line in Coconut source)
    seed: int,  #568 (line in Coconut source)
    x: T.Any,  #569 (line in Coconut source)
    ) -> _Rose:  #570 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #571 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #573 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(show_arg(x), rose), _coconut_where_rose_0)  #575 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #572 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #563 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def _for_all_rose(  #578 (line in Coconut source)
    gen: Gen,  #579 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #580 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #581 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #582 (line in Coconut source)
    n: int,  #583 (line in Coconut source)
    r: _random.Random  #584 (line in Coconut source)
    ) -> _Rose:  #585 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #587 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #586 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #578 (line in Coconut source)


def forAllShrinkShow(  #590 (line in Coconut source)
    gen: Gen,  #591 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #592 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #593 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #594 (line in Coconut source)
    ) -> Property:  #595 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #598 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #590 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def forAllShrink(  #602 (line in Coconut source)
    gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]  #603 (line in Coconut source)
    ) -> Property:  #604 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #602 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #611 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #615 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #611 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #619 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #619 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #623 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #623 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #627 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #627 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #631 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #631 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #635 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #639 (line in Coconut source)
    if cond:  #640 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #640 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #640 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #635 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #646 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #651 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #646 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #657 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #657 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #665 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #665 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #673 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #673 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #681 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #681 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #688 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #691 (line in Coconut source)
    if cond:  #692 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #692 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #688 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #695 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #695 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #702 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #705 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def once(prop: T.Any) -> Property:  #709 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #709 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #716 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #723 (line in Coconut source)


    return (_Rose(_Outcome(  #717 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #718 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #719 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #720 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #721 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #717 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #716 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #726 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #730 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #726 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #734 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #736 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #735 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #734 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #739 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #743 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #744 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #739 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #750 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #763 (line in Coconut source)


    __slots__ = ()  #750 (line in Coconut source)
    _coconut_is_data = True  #750 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #750 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #750 (line in Coconut source)
    def __eq__(self, other):  #750 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #750 (line in Coconut source)
    def __hash__(self):  #750 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #750 (line in Coconut source)
    if not TYPE_CHECKING:  #750 (line in Coconut source)
        maxSuccess: int  #750 (line in Coconut source)
        maxDiscardRatio: int  #750 (line in Coconut source)
        maxSize: int  #750 (line in Coconut source)
        maxShrinks: int  #750 (line in Coconut source)
        chatty: bool  #750 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #750 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #750 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #750 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #750 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #750 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #750 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #750 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #750 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #750 (line in Coconut source)
    def __new__(cls,  #750 (line in Coconut source)
        maxSuccess: int=100,  #751 (line in Coconut source)
        maxDiscardRatio: int=10,  #752 (line in Coconut source)
        maxSize: int=100,  #753 (line in Coconut source)
        maxShrinks: int=1000,  #754 (line in Coconut source)
        chatty: bool=True,  #755 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #756 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #757 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #750 (line in Coconut source)
    if not TYPE_CHECKING:  #750 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #750 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #750 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #750 (line in Coconut source)

stdArgs = Args()  #766 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #769 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #772 (line in Coconut source)
    __slots__ = ()  #769 (line in Coconut source)
    if TYPE_CHECKING:  #769 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #769 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #769 (line in Coconut source)
    else:  #769 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #769 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #769 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #773 (line in Coconut source)
    __slots__ = ()  #773 (line in Coconut source)
    _coconut_is_data = True  #773 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #773 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #773 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #773 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #773 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #773 (line in Coconut source)
    def __eq__(self, other):  #773 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #773 (line in Coconut source)
    def __hash__(self):  #773 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #773 (line in Coconut source)
    if not TYPE_CHECKING:  #773 (line in Coconut source)
        numTests: int  #773 (line in Coconut source)
        labels: T.Dict[str, int]  #773 (line in Coconut source)
        output: str  #773 (line in Coconut source)
        numDiscarded: int  #773 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #773 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #773 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #773 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #773 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #773 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #773 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #773 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #773 (line in Coconut source)
    def __new__(cls,  #773 (line in Coconut source)
        numTests: int,  #774 (line in Coconut source)
        labels: T.Dict[str, int],  #775 (line in Coconut source)
        output: str,  #776 (line in Coconut source)
        numDiscarded: int=0,  #777 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #778 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #773 (line in Coconut source)
    if not TYPE_CHECKING:  #773 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #773 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #773 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #773 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #780 (line in Coconut source)
    __slots__ = ()  #780 (line in Coconut source)
    _coconut_is_data = True  #780 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #780 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #780 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #780 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #780 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #780 (line in Coconut source)
    def __eq__(self, other):  #780 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #780 (line in Coconut source)
    def __hash__(self):  #780 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #780 (line in Coconut source)
    if not TYPE_CHECKING:  #780 (line in Coconut source)
        numTests: int  #780 (line in Coconut source)
        numDiscarded: int  #780 (line in Coconut source)
        output: str  #780 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #780 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #780 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #780 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #780 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #780 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #780 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #780 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #780 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #781 (line in Coconut source)
    __slots__ = ()  #781 (line in Coconut source)
    _coconut_is_data = True  #781 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #781 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #781 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #781 (line in Coconut source)
    def __eq__(self, other):  #781 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #781 (line in Coconut source)
    def __hash__(self):  #781 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #781 (line in Coconut source)
    if not TYPE_CHECKING:  #781 (line in Coconut source)
        numTests: int  #781 (line in Coconut source)
        numShrinks: int  #781 (line in Coconut source)
        failingTestCase: T.List[str]  #781 (line in Coconut source)
        reason: str  #781 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #781 (line in Coconut source)
        output: str  #781 (line in Coconut source)
        usedSeed: int  #781 (line in Coconut source)
        usedSize: int  #781 (line in Coconut source)
        numDiscarded: int  #781 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #781 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #781 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #781 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #781 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #781 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #781 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #781 (line in Coconut source)
    def __new__(cls,  #781 (line in Coconut source)
        numTests: int,  #782 (line in Coconut source)
        numShrinks: int,  #783 (line in Coconut source)
        failingTestCase: T.List[str],  #784 (line in Coconut source)
        reason: str,  #785 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #786 (line in Coconut source)
        output: str,  #787 (line in Coconut source)
        usedSeed: int=0,  #788 (line in Coconut source)
        usedSize: int=0,  #789 (line in Coconut source)
        numDiscarded: int=0):  #790 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #781 (line in Coconut source)
    if not TYPE_CHECKING:  #781 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #781 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #781 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #781 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #792 (line in Coconut source)
    __slots__ = ()  #792 (line in Coconut source)
    _coconut_is_data = True  #792 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #792 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #792 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #792 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #792 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #792 (line in Coconut source)
    def __eq__(self, other):  #792 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #792 (line in Coconut source)
    def __hash__(self):  #792 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #792 (line in Coconut source)
    if not TYPE_CHECKING:  #792 (line in Coconut source)
        numTests: int  #792 (line in Coconut source)
        output: str  #792 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #792 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #792 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #792 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #792 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #792 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #792 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #792 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #792 (line in Coconut source)


if TYPE_CHECKING:  #769 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #769 (line in Coconut source)
else:  #769 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #769 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #769 (line in Coconut source)
    Result = _coconut_union_Result  #769 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #795 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #798 (line in Coconut source)
    return (isinstance)(result, Success)  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #795 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #802 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #802 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #806 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #808 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #807 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #806 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #811 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #811 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #815 (line in Coconut source)
    return "{_coconut_format_0:.4g}%".format(_coconut_format_0=(100 * k / max(n, 1)))  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #815 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #818 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #818 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #822 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in _by_frequency(labels)))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #822 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #826 (line in Coconut source)
    return "".join(  #827 (line in Coconut source)
        ("\n\n{_coconut_format_0} ({_coconut_format_1} in total):".format(_coconut_format_0=(name), _coconut_format_1=(total)) + "".join(  #828 (line in Coconut source)
            ("\n{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(_percent(k, total)), _coconut_format_1=(value)) for value, k in _by_frequency(counts)))  #829 (line in Coconut source)
        for name, counts in tables.items()  #831 (line in Coconut source)
        for total in [sum(counts.values()),]))  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #826 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #836 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #844 (line in Coconut source)

    __slots__ = ()  #836 (line in Coconut source)
    _coconut_is_data = True  #836 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #836 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #836 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #836 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #836 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #836 (line in Coconut source)
    def __eq__(self, other):  #836 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #836 (line in Coconut source)
    def __hash__(self):  #836 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #836 (line in Coconut source)
    if not TYPE_CHECKING:  #836 (line in Coconut source)
        passed: int  #836 (line in Coconut source)
        discarded: int  #836 (line in Coconut source)
        labels: T.Dict[str, int]  #836 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #836 (line in Coconut source)
        options: T.Dict[str, T.Any]  #836 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #836 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #836 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #836 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #836 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #836 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #836 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #836 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #836 (line in Coconut source)
    def __new__(cls,  #836 (line in Coconut source)
        passed: int=0,  #837 (line in Coconut source)
        discarded: int=0,  #838 (line in Coconut source)
        labels: T.Dict[str, int]={},  #839 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #840 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #841 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #842 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #836 (line in Coconut source)
    if not TYPE_CHECKING:  #836 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #836 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #836 (line in Coconut source)

    @_coconut_tco  #846 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #846 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #846 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #846 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #849 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #849 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #853 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #857 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #858 (line in Coconut source)
    _coconut_where_failed_0 = ident(_coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #859 (line in Coconut source)
    _coconut_where_reason_0 = (("Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #860 (line in Coconut source)
    _coconut_where_output_0 = (  #861 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #862 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #863 (line in Coconut source)
        + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #864 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #854 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #855 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #853 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #871 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #876 (line in Coconut source)


    __slots__ = ()  #871 (line in Coconut source)
    _coconut_is_data = True  #871 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #871 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #871 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #871 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #871 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #871 (line in Coconut source)
    def __eq__(self, other):  #871 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #871 (line in Coconut source)
    def __hash__(self):  #871 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #871 (line in Coconut source)
    if not TYPE_CHECKING:  #871 (line in Coconut source)
        certainty: int  #871 (line in Coconut source)
        tolerance: float  #871 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #871 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #871 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #871 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #871 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #871 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #871 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #871 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #871 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #879 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #882 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #883 (line in Coconut source)

    __slots__ = ()  #882 (line in Coconut source)
    _coconut_is_data = True  #882 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #882 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #882 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #882 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #882 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #882 (line in Coconut source)
    def __eq__(self, other):  #882 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #882 (line in Coconut source)
    def __hash__(self):  #882 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #882 (line in Coconut source)
    if not TYPE_CHECKING:  #882 (line in Coconut source)
        what: str  #882 (line in Coconut source)
        count: int  #882 (line in Coconut source)
        total: int  #882 (line in Coconut source)
        wanted: float  #882 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #882 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #882 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #882 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #882 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #882 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #882 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #882 (line in Coconut source)

    def bound(self, p: float) -> float:  #885 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #886 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #888 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #889 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #890 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #887 (line in Coconut source)


    def warning(self) -> str:  #892 (line in Coconut source)
        return "Only {_coconut_format_0} {_coconut_format_1}, but expected {_coconut_format_2:.4g}%".format(_coconut_format_0=(_percent(self.count, self.total)), _coconut_format_1=(self.what), _coconut_format_2=(self.wanted))  #892 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #892 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #895 (line in Coconut source)
    return [  #896 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #897 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #898 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #899 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #895 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #904 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #905 (line in Coconut source)
    return "".join(  #906 (line in Coconut source)
        ("\n" + c.warning()  #907 (line in Coconut source)
        for c in _coverage(run)  #908 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #904 (line in Coconut source)


@_coconut_tco  #913 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #913 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #916 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #913 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #914 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #913 (line in Coconut source)


def _passed(run: _Run) -> Result:  #919 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #920 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(("\n" + c.warning() for c in _coverage(run) if c.count < c.total * c.wanted / 100))  #930 (line in Coconut source)


    return Success(  #921 (line in Coconut source)
        run.passed,  #922 (line in Coconut source)
        dict(run.labels),  #923 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #924 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #925 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #926 (line in Coconut source)
        run.discarded,  #927 (line in Coconut source)
        run.tables)  #928 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #919 (line in Coconut source)


if TYPE_CHECKING:  #933 (line in Coconut source)
    @_coconut_tco  #933 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #933 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #933 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #933 (line in Coconut source)
else:  #933 (line in Coconut source)
    @_coconut_tco  #933 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #934 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #933 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #933 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #933 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #933 (line in Coconut source)

        if TYPE_CHECKING:  #933 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #933 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #933 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #933 (line in Coconut source)
        if not _coconut_match_check_2:  #936 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #936 (line in Coconut source)
            if TYPE_CHECKING:  #936 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #936 (line in Coconut source)
                run = _coconut_sentinel  #936 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #936 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #936 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_35  #936 (line in Coconut source)
                if not _coconut_match_kwargs:  #936 (line in Coconut source)
                    _coconut_match_check_2 = True  #936 (line in Coconut source)
            if _coconut_match_check_2:  #936 (line in Coconut source)
                run = _coconut_match_set_name_run  #936 (line in Coconut source)
                if not run.options.get("expect", True):  #936 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #936 (line in Coconut source)
                        NoExpectedFailure(run.passed, "*** Failed! Passed {_coconut_format_0} (expected failure).".format(_coconut_format_0=(_plural(run.passed, 'test')))))  #937 (line in Coconut source)
                else:  #936 (line in Coconut source)
                    _coconut_match_check_2 = False  #936 (line in Coconut source)

        if not _coconut_match_check_2:  #939 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #939 (line in Coconut source)
            if TYPE_CHECKING:  #939 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #939 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #939 (line in Coconut source)
                run = _coconut_sentinel  #939 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #939 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #939 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_36  #939 (line in Coconut source)
                if not _coconut_match_kwargs:  #939 (line in Coconut source)
                    _coconut_match_check_2 = True  #939 (line in Coconut source)
            if _coconut_match_check_2:  #939 (line in Coconut source)
                run = _coconut_match_set_name_run  #939 (line in Coconut source)
                if "checkCoverage" not in run.options:  #939 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #939 (line in Coconut source)
                else:  #939 (line in Coconut source)
                    _coconut_match_check_2 = False  #939 (line in Coconut source)

        if not _coconut_match_check_2:  #940 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #940 (line in Coconut source)
            if TYPE_CHECKING:  #940 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #940 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #940 (line in Coconut source)
                run = _coconut_sentinel  #940 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #940 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #940 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37  #940 (line in Coconut source)
                if not _coconut_match_kwargs:  #940 (line in Coconut source)
                    _coconut_match_check_2 = True  #940 (line in Coconut source)
            if _coconut_match_check_2:  #940 (line in Coconut source)
                run = _coconut_match_set_name_run  #940 (line in Coconut source)
                if _not_covered(run):  #940 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #940 (line in Coconut source)
                        Failure(  #941 (line in Coconut source)
                            run.passed,  #942 (line in Coconut source)
                            0, [],  #943 (line in Coconut source)
                            "Insufficient coverage",  #945 (line in Coconut source)
                            None,  #946 (line in Coconut source)
                            "*** Failed! Insufficient coverage (after {_coconut_format_0}):".format(_coconut_format_0=(_plural(run.passed, 'test'))) + _not_covered(run)))  #947 (line in Coconut source)
                else:  #940 (line in Coconut source)
                    _coconut_match_check_2 = False  #940 (line in Coconut source)

        if not _coconut_match_check_2:  #950 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #950 (line in Coconut source)
            if TYPE_CHECKING:  #950 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #950 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #950 (line in Coconut source)
                run = _coconut_sentinel  #950 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #950 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #950 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_38  #950 (line in Coconut source)
                if not _coconut_match_kwargs:  #950 (line in Coconut source)
                    _coconut_match_check_2 = True  #950 (line in Coconut source)
            if _coconut_match_check_2:  #950 (line in Coconut source)
                run = _coconut_match_set_name_run  #950 (line in Coconut source)
                if _surely_covered(run):  #950 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
                    return _coconut_tail_call_of(run.finish)(_passed(run))  #950 (line in Coconut source)

                else:  #950 (line in Coconut source)
                    _coconut_match_check_2 = False  #950 (line in Coconut source)

        if not _coconut_match_check_2:  #952 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #952 (line in Coconut source)
            if TYPE_CHECKING:  #952 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #952 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #952 (line in Coconut source)
                run = _coconut_sentinel  #952 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #952 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #952 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_39  #952 (line in Coconut source)
                if not _coconut_match_kwargs:  #952 (line in Coconut source)
                    _coconut_match_check_2 = True  #952 (line in Coconut source)
            if _coconut_match_check_2:  #952 (line in Coconut source)
                run = _coconut_match_set_name_run  #952 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #952 (line in Coconut source)



        if _coconut_match_check_2 is False:  #933 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args)  #933 (line in Coconut source)




if TYPE_CHECKING:  #955 (line in Coconut source)
    @_coconut_tco  #955 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #955 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #955 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #955 (line in Coconut source)
else:  #955 (line in Coconut source)
    @_coconut_tco  #955 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #956 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #955 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #955 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #955 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #955 (line in Coconut source)

        if TYPE_CHECKING:  #955 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #955 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #955 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #955 (line in Coconut source)
        if not _coconut_match_check_3:  #958 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #958 (line in Coconut source)
            if TYPE_CHECKING:  #958 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #958 (line in Coconut source)
                run = _coconut_sentinel  #958 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #958 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #958 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_40  #958 (line in Coconut source)
                if not _coconut_match_kwargs:  #958 (line in Coconut source)
                    _coconut_match_check_3 = True  #958 (line in Coconut source)
            if _coconut_match_check_3:  #958 (line in Coconut source)
                run = _coconut_match_set_name_run  #958 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #958 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #958 (line in Coconut source)
                else:  #958 (line in Coconut source)
                    _coconut_match_check_3 = False  #958 (line in Coconut source)

        if not _coconut_match_check_3:  #959 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #959 (line in Coconut source)
            if TYPE_CHECKING:  #959 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #959 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #959 (line in Coconut source)
                run = _coconut_sentinel  #959 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #959 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #959 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_41  #959 (line in Coconut source)
                if not _coconut_match_kwargs:  #959 (line in Coconut source)
                    _coconut_match_check_3 = True  #959 (line in Coconut source)
            if _coconut_match_check_3:  #959 (line in Coconut source)
                run = _coconut_match_set_name_run  #959 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #959 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #959 (line in Coconut source)
                        GaveUp(  #960 (line in Coconut source)
                            run.passed,  #961 (line in Coconut source)
                            run.discarded,  #962 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #963 (line in Coconut source)
                                run.discarded  #964 (line in Coconut source)
                            ) + " discarded tests."))  #965 (line in Coconut source)
                else:  #959 (line in Coconut source)
                    _coconut_match_check_3 = False  #959 (line in Coconut source)

        if not _coconut_match_check_3:  #968 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #968 (line in Coconut source)
            if TYPE_CHECKING:  #968 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #968 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_sentinel  #968 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #968 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #968 (line in Coconut source)
                rng = _coconut_sentinel  #968 (line in Coconut source)
                p = _coconut_sentinel  #968 (line in Coconut source)
                run = _coconut_sentinel  #968 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #968 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #968 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #968 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #968 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_42  #968 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_43  #968 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #968 (line in Coconut source)
                if not _coconut_match_kwargs:  #968 (line in Coconut source)
                    _coconut_match_check_3 = True  #968 (line in Coconut source)
            if _coconut_match_check_3:  #968 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #968 (line in Coconut source)
                p = _coconut_match_set_name_p  #968 (line in Coconut source)
                run = _coconut_match_set_name_run  #968 (line in Coconut source)

                max_size = run.options["maxSize"]  #969 (line in Coconut source)
                size = min(max_size, (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #970 (line in Coconut source)
                first = run.passed == run.discarded == 0  #971 (line in Coconut source)
                used_seed, used_size = (  #972 (line in Coconut source)
                    run.options["replay"] if first and run.options["replay"] else (rng.getrandbits(64), size))  #973 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #975 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(rose, used_seed, used_size, run._replace(options=run.options | rose.outcome.options))  #976 (line in Coconut source)



        if _coconut_match_check_3 is False:  #955 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args)  #955 (line in Coconut source)




@_coconut_tco  #979 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #979 (line in Coconut source)
    outcome = rose.outcome  #980 (line in Coconut source)
    if run.options.get("verbose"):  #981 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[outcome.ok]  #982 (line in Coconut source)
        _builtins.print(shown + ":" + "".join(("\n" + line for line in outcome.args)) + "\n")  #983 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #984 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #985 (line in Coconut source)
    if TYPE_CHECKING:  #985 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #985 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #985 (line in Coconut source)
        _coconut_case_match_check_1 = True  #985 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #985 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #985 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #986 (line in Coconut source)
        if TYPE_CHECKING:  #986 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #986 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #986 (line in Coconut source)
            _coconut_case_match_check_1 = True  #986 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #986 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #986 (line in Coconut source)
                passed=run.passed + 1,  #987 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #988 (line in Coconut source)
                tables=reduce(  #989 (line in Coconut source)
                    lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])},  #990 (line in Coconut source)
                    outcome.tables,  #991 (line in Coconut source)
                    run.tables))  #992 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #995 (line in Coconut source)
        if TYPE_CHECKING:  #995 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #995 (line in Coconut source)
        _coconut_case_match_check_1 = True  #995 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #995 (line in Coconut source)
            _coconut_case_match_check_1 = False  #995 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #995 (line in Coconut source)
            if TYPE_CHECKING:  #995 (line in Coconut source)
                assert not run.options.get("expect", True)  #995 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #995 (line in Coconut source)
                Success(run.passed + 1, {}, "+++ OK, failed as expected (after {_coconut_format_0}).".format(_coconut_format_0=(_plural(run.passed + 1, 'test'))), run.discarded))  #996 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #979 (line in Coconut source)


@_coconut_tco  #1001 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #1001 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result,  #1002 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1004 (line in Coconut source)
        iterate(_coconut_partial(_test_once, _random.Random(args.seed), property(prop)), _Run(options=args._asdict())))), (0)))  #1003 (line in Coconut source)
        .result)  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1001 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1011 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1012 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1011 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1015 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1018 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1015 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1022 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1025 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1022 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1029 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1032 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1033 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1029 (line in Coconut source)


@_coconut_tco  #1036 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1036 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1041 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1036 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #1045 (line in Coconut source)
    result = _check(args, prop)  #1046 (line in Coconut source)
    if not isSuccess(result):  #1047 (line in Coconut source)
        raise AssertionError(result.output)  #1048 (line in Coconut source)
    return ()  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1045 (line in Coconut source)


@_coconut_tco  #1052 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #1052 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1057 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1058 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1052 (line in Coconut source)


chooseInt = choose  #1065 (line in Coconut source)
chooseInteger = choose  #1066 (line in Coconut source)
chooseBoundedIntegral = choose  #1067 (line in Coconut source)


@_coconut_tco  #1070 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1070 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1073 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1074 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1075 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1070 (line in Coconut source)


def chooseAny(tp: T.Any) -> Gen[T.Any]:  #1078 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1082 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1083 (line in Coconut source)
    from prelude.System.Random import random  #1083 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1084 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1078 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1087 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_21]) -> Gen[_coconut_typevar_A_21]:  #1087 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1092 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1087 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1096 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1096 (line in Coconut source)

@_coconut_tco  #1096 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_22], func: _coconut.typing.Callable[[_coconut_typevar_A_22], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1096 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1100 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1101 (line in Coconut source)
        return bool(m)  #1101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1101 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(lambda m: T.cast(T.Any, m).x, suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1096 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1104 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1104 (line in Coconut source)


@_coconut_tco  #1108 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1108 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1112 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1108 (line in Coconut source)


@_coconut_tco  #1116 (line in Coconut source)
def applyArbitrary3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any) -> Gen[T.Any]:  #1116 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1119 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1116 (line in Coconut source)


@_coconut_tco  #1123 (line in Coconut source)
def applyArbitrary4(  #1123 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any, d: T.Any  #1124 (line in Coconut source)
    ) -> Gen[T.Any]:  #1125 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1128 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1123 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1132 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_23]]:  #1132 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1136 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1132 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1140 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_24], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #1140 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1142 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1140 (line in Coconut source)


@_coconut_tco  #1145 (line in Coconut source)
def infiniteList(tp: T.Any=int) -> Gen[_coconut.typing.Iterable[T.Any]]:  #1145 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1148 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1145 (line in Coconut source)


@_coconut_tco  #1152 (line in Coconut source)
def orderedList(tp: T.Any=int) -> Gen[T.List[T.Any]]:  #1152 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1155 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1156 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1152 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1160 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1163 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1166 (line in Coconut source)


@_coconut_tco  #1169 (line in Coconut source)
def arbitraryBoundedEnum(tp: T.Any) -> Gen[T.Any]:  #1169 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1172 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1169 (line in Coconut source)


@_coconut_tco  #1176 (line in Coconut source)
def arbitraryBoundedIntegral(tp: T.Any) -> Gen[T.Any]:  #1176 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1180 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1176 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1184 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1184 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1184 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat((fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1188 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1191 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1194 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1200 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1203 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1206 (line in Coconut source)
    return []  #1207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1203 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1210 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1210 (line in Coconut source)

@_coconut_tco  #1210 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_25], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut.typing.Iterable[_coconut_typevar_A_25]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1210 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1214 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1210 (line in Coconut source)


@_coconut_tco  #1218 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1218 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1222 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1218 (line in Coconut source)


@_coconut_tco  #1226 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1226 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1229 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1226 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1233 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1237 (line in Coconut source)
    return (  #1238 (line in Coconut source)
        (list)(  #1241 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1240 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1239 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1233 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1248 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1248 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_26, _coconut_typevar_B_3]):  #1248 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1255 (line in Coconut source)

    def __init__(  #1257 (line in Coconut source)
        self,  #1258 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1259 (line in Coconut source)
        default: T.Any,  #1260 (line in Coconut source)
        result_type: T.Any,  #1261 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None,  #1262 (line in Coconut source)
        ) -> None:  #1263 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1264 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1265 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1266 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1267 (line in Coconut source)


    @classmethod  #1269 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1270 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1272 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1271 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1274 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1275 (line in Coconut source)
        if key not in self._known:  #1276 (line in Coconut source)
            if self._choose is None:  #1277 (line in Coconut source)
                return self._default  #1278 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1279 (line in Coconut source)
        return self._known[key][1]  #1280 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]]:  #1282 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1283 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #1284 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1285 (line in Coconut source)
            lambda: (  #1286 (line in Coconut source)
                self._with(dict(entries), self._default)  #1287 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1288 (line in Coconut source)
            lambda: (  #1290 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1291 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1292 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1293 (line in Coconut source)
            lambda: (self._with(self._known, z) for z in shrink(self._result_type, self._default))))))  #1295 (line in Coconut source)


    def _with(self, known: T.Mapping[str, T.Any], default: T.Any) -> Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]:  #1298 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1298 (line in Coconut source)


    def __show__(self) -> str:  #1300 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(  #1301 (line in Coconut source)
            self._default  #1302 (line in Coconut source)
            ) + "}"  #1303 (line in Coconut source)


    @_coconut_tco  #1305 (line in Coconut source)
    def __repr__(self) -> str:  #1305 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1305 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1305 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1308 (line in Coconut source)
    return lambda key: results.run(n, _random.Random("{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(seed), _coconut_format_1=(key))))  #1309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1308 (line in Coconut source)


@_coconut_tco  #1312 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1312 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1316 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1312 (line in Coconut source)


@_coconut_tco  #1320 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1320 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1323 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1320 (line in Coconut source)


@_coconut_tco  #1327 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1327 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1330 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1331 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1327 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1337 (line in Coconut source)
if TYPE_CHECKING:  #1337 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_27'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #1337 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1337 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_27'):  #1337 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1337 (line in Coconut source)
        @_coconut.property  #1337 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_27':  #1337 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1337 (line in Coconut source)
else:  #1337 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_27')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #1337 (line in Coconut source)
        __slots__ = ()  #1337 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #1337 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1340 (line in Coconut source)

    __slots__ = ()  #1337 (line in Coconut source)
    _coconut_is_data = True  #1337 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1337 (line in Coconut source)
    def __eq__(self, other):  #1337 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1337 (line in Coconut source)
    def __hash__(self):  #1337 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1337 (line in Coconut source)
    if not TYPE_CHECKING:  #1337 (line in Coconut source)
        getNegative: _coconut_typevar_A_27  #1337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1337 (line in Coconut source)

    @classmethod  #1342 (line in Coconut source)
    @_coconut_tco  #1343 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1343 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1344 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1346 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, self.getNegative) if y < 0)  #1347 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1347 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1350 (line in Coconut source)
if TYPE_CHECKING:  #1350 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1350 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1350 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_28'):  #1350 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1350 (line in Coconut source)
        @_coconut.property  #1350 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_28':  #1350 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1350 (line in Coconut source)
else:  #1350 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1350 (line in Coconut source)
        __slots__ = ()  #1350 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_28], _coconut.typing.Generic[_coconut_typevar_A_28]):  #1350 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1353 (line in Coconut source)

    __slots__ = ()  #1350 (line in Coconut source)
    _coconut_is_data = True  #1350 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1350 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1350 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1350 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1350 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1350 (line in Coconut source)
    def __eq__(self, other):  #1350 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1350 (line in Coconut source)
    def __hash__(self):  #1350 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1350 (line in Coconut source)
    if not TYPE_CHECKING:  #1350 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_28  #1350 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1350 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1350 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1350 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1350 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1350 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1350 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1350 (line in Coconut source)

    @classmethod  #1355 (line in Coconut source)
    @_coconut_tco  #1356 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1356 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1357 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1359 (line in Coconut source)
        return (NonPositive(y) for y in shrink(tp, self.getNonPositive) if y <= 0)  #1360 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1360 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1363 (line in Coconut source)
if TYPE_CHECKING:  #1363 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #1363 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1363 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_29'):  #1363 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1363 (line in Coconut source)
        @_coconut.property  #1363 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_29':  #1363 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1363 (line in Coconut source)
else:  #1363 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #1363 (line in Coconut source)
        __slots__ = ()  #1363 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #1363 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1367 (line in Coconut source)

    __slots__ = ()  #1363 (line in Coconut source)
    _coconut_is_data = True  #1363 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1363 (line in Coconut source)
    def __eq__(self, other):  #1363 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1363 (line in Coconut source)
    def __hash__(self):  #1363 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1363 (line in Coconut source)
    if not TYPE_CHECKING:  #1363 (line in Coconut source)
        getBlind: _coconut_typevar_A_29  #1363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1363 (line in Coconut source)

    @classmethod  #1369 (line in Coconut source)
    @_coconut_tco  #1370 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1370 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1370 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1372 (line in Coconut source)
        return []  #1372 (line in Coconut source)


    def __show__(self) -> str:  #1374 (line in Coconut source)
        return "(*)"  #1374 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1374 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1377 (line in Coconut source)
if TYPE_CHECKING:  #1377 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_30'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #1377 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1377 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_30'):  #1377 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1377 (line in Coconut source)
        @_coconut.property  #1377 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_30':  #1377 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1377 (line in Coconut source)
else:  #1377 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_30')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #1377 (line in Coconut source)
        __slots__ = ()  #1377 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_30], _coconut.typing.Generic[_coconut_typevar_A_30]):  #1377 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1381 (line in Coconut source)

    __slots__ = ()  #1377 (line in Coconut source)
    _coconut_is_data = True  #1377 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1377 (line in Coconut source)
    def __eq__(self, other):  #1377 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1377 (line in Coconut source)
    def __hash__(self):  #1377 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1377 (line in Coconut source)
    if not TYPE_CHECKING:  #1377 (line in Coconut source)
        getFixed: _coconut_typevar_A_30  #1377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1377 (line in Coconut source)

    @classmethod  #1383 (line in Coconut source)
    @_coconut_tco  #1384 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1384 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1384 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1386 (line in Coconut source)
        return []  #1386 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1386 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1389 (line in Coconut source)
if TYPE_CHECKING:  #1389 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_31]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_31]):  #1389 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1389 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_31]'):  #1389 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1389 (line in Coconut source)
        @_coconut.property  #1389 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_31]':  #1389 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1389 (line in Coconut source)
else:  #1389 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_31]')]), _coconut.typing.Generic[_coconut_typevar_A_31]):  #1389 (line in Coconut source)
        __slots__ = ()  #1389 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_31], _coconut.typing.Generic[_coconut_typevar_A_31]):  #1389 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1392 (line in Coconut source)

    __slots__ = ()  #1389 (line in Coconut source)
    _coconut_is_data = True  #1389 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1389 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1389 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1389 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1389 (line in Coconut source)
    def __eq__(self, other):  #1389 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1389 (line in Coconut source)
    def __hash__(self):  #1389 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1389 (line in Coconut source)
    if not TYPE_CHECKING:  #1389 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_31]  #1389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1389 (line in Coconut source)

    @classmethod  #1394 (line in Coconut source)
    @_coconut_tco  #1395 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1395 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(OrderedList, orderedList(tp))  #1395 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1397 (line in Coconut source)
        return (OrderedList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered) if ys == sorted(ys))  #1398 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1398 (line in Coconut source)

SortedList = OrderedList  #1401 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1404 (line in Coconut source)
if TYPE_CHECKING:  #1404 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_32'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #1404 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1404 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_32'):  #1404 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1404 (line in Coconut source)
        @_coconut.property  #1404 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_32':  #1404 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1404 (line in Coconut source)
else:  #1404 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_32')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #1404 (line in Coconut source)
        __slots__ = ()  #1404 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_32], _coconut.typing.Generic[_coconut_typevar_A_32]):  #1404 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1408 (line in Coconut source)

    __slots__ = ()  #1404 (line in Coconut source)
    _coconut_is_data = True  #1404 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1404 (line in Coconut source)
    def __eq__(self, other):  #1404 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1404 (line in Coconut source)
    def __hash__(self):  #1404 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1404 (line in Coconut source)
    if not TYPE_CHECKING:  #1404 (line in Coconut source)
        getLarge: _coconut_typevar_A_32  #1404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1404 (line in Coconut source)

    @classmethod  #1410 (line in Coconut source)
    @_coconut_tco  #1411 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1411 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Large, choose((-(2**63), 2**63 - 1)))  #1411 (line in Coconut source)


    @_coconut_tco  #1413 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1413 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1413 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1413 (line in Coconut source)

_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1416 (line in Coconut source)
if TYPE_CHECKING:  #1416 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_33'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_33]):  #1416 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1416 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_33'):  #1416 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1416 (line in Coconut source)
        @_coconut.property  #1416 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_33':  #1416 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1416 (line in Coconut source)
else:  #1416 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_33')]), _coconut.typing.Generic[_coconut_typevar_A_33]):  #1416 (line in Coconut source)
        __slots__ = ()  #1416 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_33], _coconut.typing.Generic[_coconut_typevar_A_33]):  #1416 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1420 (line in Coconut source)

    __slots__ = ()  #1416 (line in Coconut source)
    _coconut_is_data = True  #1416 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1416 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1416 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1416 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1416 (line in Coconut source)
    def __eq__(self, other):  #1416 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1416 (line in Coconut source)
    def __hash__(self):  #1416 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1416 (line in Coconut source)
    if not TYPE_CHECKING:  #1416 (line in Coconut source)
        getSmall: _coconut_typevar_A_33  #1416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1416 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1416 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1416 (line in Coconut source)

    @classmethod  #1422 (line in Coconut source)
    @_coconut_tco  #1423 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1423 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1423 (line in Coconut source)


    @_coconut_tco  #1425 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1425 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1425 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1425 (line in Coconut source)

_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1428 (line in Coconut source)
if TYPE_CHECKING:  #1428 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_34'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #1428 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1428 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_34'):  #1428 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1428 (line in Coconut source)
        @_coconut.property  #1428 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_34':  #1428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1428 (line in Coconut source)
else:  #1428 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_34')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #1428 (line in Coconut source)
        __slots__ = ()  #1428 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_34], _coconut.typing.Generic[_coconut_typevar_A_34]):  #1428 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1432 (line in Coconut source)

    __slots__ = ()  #1428 (line in Coconut source)
    _coconut_is_data = True  #1428 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1428 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1428 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1428 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1428 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1428 (line in Coconut source)
    def __eq__(self, other):  #1428 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1428 (line in Coconut source)
    def __hash__(self):  #1428 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1428 (line in Coconut source)
    if not TYPE_CHECKING:  #1428 (line in Coconut source)
        getShrink2: _coconut_typevar_A_34  #1428 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1428 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1428 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1428 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1428 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1428 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1428 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1428 (line in Coconut source)

    @classmethod  #1434 (line in Coconut source)
    @_coconut_tco  #1435 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1435 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1435 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1437 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y)))))  #1438 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1438 (line in Coconut source)

_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1441 (line in Coconut source)
if TYPE_CHECKING:  #1441 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_35]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_35]):  #1441 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1441 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_35]', shown: 'int'):  #1441 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1441 (line in Coconut source)
        @_coconut.property  #1441 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_35]':  #1441 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1441 (line in Coconut source)
        @_coconut.property  #1441 (line in Coconut source)
        def shown(self) -> 'int':  #1441 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1441 (line in Coconut source)
else:  #1441 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_35]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_35]):  #1441 (line in Coconut source)
        __slots__ = ()  #1441 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_35], _coconut.typing.Generic[_coconut_typevar_A_35]):  #1441 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1445 (line in Coconut source)

    __slots__ = ()  #1441 (line in Coconut source)
    _coconut_is_data = True  #1441 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1441 (line in Coconut source)
    def __eq__(self, other):  #1441 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1441 (line in Coconut source)
    def __hash__(self):  #1441 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1441 (line in Coconut source)
    if not TYPE_CHECKING:  #1441 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35]  #1441 (line in Coconut source)
        shown: int  #1441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1441 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35], shown: int=10):  #1441 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1441 (line in Coconut source)
    if not TYPE_CHECKING:  #1441 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1441 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1441 (line in Coconut source)

    @classmethod  #1447 (line in Coconut source)
    @_coconut_tco  #1448 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1448 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(InfiniteList, infiniteList(tp))  #1448 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1450 (line in Coconut source)
        return []  #1450 (line in Coconut source)


    def __show__(self) -> str:  #1452 (line in Coconut source)
        return show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ..."  #1452 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1452 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1455 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1458 (line in Coconut source)

    __slots__ = ()  #1455 (line in Coconut source)
    _coconut_is_data = True  #1455 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1455 (line in Coconut source)
    def __eq__(self, other):  #1455 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1455 (line in Coconut source)
    def __hash__(self):  #1455 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1455 (line in Coconut source)
    if not TYPE_CHECKING:  #1455 (line in Coconut source)
        getASCIIString: str  #1455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1455 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1455 (line in Coconut source)

    @classmethod  #1460 (line in Coconut source)
    @_coconut_tco  #1461 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1461 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (ASCIIString, 0, False)), listOf(arbitraryASCIIChar))  #1461 (line in Coconut source)


    @_coconut_tco  #1463 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1463 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1463 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1463 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1466 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1469 (line in Coconut source)

    __slots__ = ()  #1466 (line in Coconut source)
    _coconut_is_data = True  #1466 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1466 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1466 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1466 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1466 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1466 (line in Coconut source)
    def __eq__(self, other):  #1466 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1466 (line in Coconut source)
    def __hash__(self):  #1466 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1466 (line in Coconut source)
    if not TYPE_CHECKING:  #1466 (line in Coconut source)
        getUnicodeString: str  #1466 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1466 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1466 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1466 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1466 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1466 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1466 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1466 (line in Coconut source)

    @classmethod  #1471 (line in Coconut source)
    @_coconut_tco  #1472 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1472 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (UnicodeString, 0, False)), listOf(arbitraryUnicodeChar))  #1472 (line in Coconut source)


    @_coconut_tco  #1474 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1474 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1474 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1474 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1477 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1480 (line in Coconut source)

    __slots__ = ()  #1477 (line in Coconut source)
    _coconut_is_data = True  #1477 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1477 (line in Coconut source)
    def __eq__(self, other):  #1477 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1477 (line in Coconut source)
    def __hash__(self):  #1477 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1477 (line in Coconut source)
    if not TYPE_CHECKING:  #1477 (line in Coconut source)
        getPrintableString: str  #1477 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1477 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1477 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1477 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1477 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1477 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1477 (line in Coconut source)

    @classmethod  #1482 (line in Coconut source)
    @_coconut_tco  #1483 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1483 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (PrintableString, 0, False)), listOf(arbitraryPrintableChar))  #1483 (line in Coconut source)


    @_coconut_tco  #1485 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1485 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1485 (line in Coconut source)
            PrintableString,  #1486 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1485 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1485 (line in Coconut source)

def discard() -> T.NoReturn:  #1493 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1497 (line in Coconut source)
    raise Discard()  #1498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1493 (line in Coconut source)


@_coconut_tco  #1501 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1501 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1504 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1501 (line in Coconut source)


@_coconut_tco  #1508 (line in Coconut source)
def forAllShrinkBlind(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1508 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1512 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(args=o.args[1:]), forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1508 (line in Coconut source)


@_coconut_tco  #1516 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1516 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1519 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1516 (line in Coconut source)


@_coconut_tco  #1523 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1523 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1527 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1523 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1531 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1536 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1537 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1531 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1541 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1545 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1541 (line in Coconut source)


idempotentIOProperty = ioProperty  #1549 (line in Coconut source)


@_coconut_tco  #1552 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1552 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1556 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1552 (line in Coconut source)


withNumTests = withMaxSuccess  #1560 (line in Coconut source)


@_coconut_tco  #1563 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1563 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1566 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1563 (line in Coconut source)


@_coconut_tco  #1570 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1570 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1573 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1570 (line in Coconut source)


@_coconut_tco  #1577 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1577 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1580 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1577 (line in Coconut source)


@_coconut_tco  #1584 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1584 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1588 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1584 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1592 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1595 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1592 (line in Coconut source)


@_coconut_tco  #1599 (line in Coconut source)
def _within(microseconds: int, prop: T.Any, late: _Rose, n: int, r: _random.Random) -> _Rose:  #1599 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(late, ident, unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1599 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1603 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1608 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1609 (line in Coconut source)
        _Outcome(False, reason="Timeout of {_coconut_format_0} microseconds exceeded.".format(_coconut_format_0=(microseconds))))))  #1610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1603 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1614 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1618 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1614 (line in Coconut source)


@_coconut_tco  #1622 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1622 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1626 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1622 (line in Coconut source)


@_coconut_tco  #1630 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1630 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1634 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1630 (line in Coconut source)


@_coconut_tco  #1638 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1638 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1642 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1638 (line in Coconut source)


@_coconut_tco  #1646 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1646 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {"cover": o.options.get("cover", {}) | wanted}), prop)  #1647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1646 (line in Coconut source)


@_coconut_tco  #1650 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1650 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1655 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1650 (line in Coconut source)


@_coconut_tco  #1659 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1659 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1663 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1659 (line in Coconut source)


@_coconut_tco  #1667 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1667 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1670 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1667 (line in Coconut source)


@_coconut_tco  #1674 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1674 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1679 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1674 (line in Coconut source)


@_coconut_tco  #1683 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1683 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1687 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" /= " if x != y else " == ") + show(y), x != y)  #1688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1683 (line in Coconut source)


@_coconut_tco  #1691 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1691 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1694 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1691 (line in Coconut source)


@_coconut_tco  #1698 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1698 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1701 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1698 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1705 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1709 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1705 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1717 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1718 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1719 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1720 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1726 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1726 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1729 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1726 (line in Coconut source)


@_coconut_tco  #1733 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1733 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1736 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1733 (line in Coconut source)


@_coconut_tco  #1740 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1740 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1743 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1740 (line in Coconut source)


@_coconut_tco  #1747 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1747 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1751 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1747 (line in Coconut source)


if TYPE_CHECKING:  #1755 (line in Coconut source)
    @_coconut_tco  #1755 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1755 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1755 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1755 (line in Coconut source)
else:  #1755 (line in Coconut source)
    @_coconut_tco  #1755 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #1759 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1755 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1755 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1755 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1755 (line in Coconut source)

        if TYPE_CHECKING:  #1755 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1755 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1755 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1755 (line in Coconut source)
        if not _coconut_match_check_4:  #1761 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1761 (line in Coconut source)
            if TYPE_CHECKING:  #1761 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1761 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #1761 (line in Coconut source)
                result = _coconut_sentinel  #1761 (line in Coconut source)
                prop = _coconut_sentinel  #1761 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1761 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #1761 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1761 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, Failure):  #1761 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_45  #1761 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_46  #1761 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1761 (line in Coconut source)
                        _coconut_match_check_4 = True  #1761 (line in Coconut source)
            if _coconut_match_check_4:  #1761 (line in Coconut source)
                result = _coconut_match_set_name_result  #1761 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1761 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #1761 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #1762 (line in Coconut source)

        if not _coconut_match_check_4:  #1764 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1764 (line in Coconut source)
            if TYPE_CHECKING:  #1764 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1764 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #1764 (line in Coconut source)
                prop = _coconut_sentinel  #1764 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1764 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1764 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_47  #1764 (line in Coconut source)
                if not _coconut_match_kwargs:  #1764 (line in Coconut source)
                    _coconut_match_check_4 = True  #1764 (line in Coconut source)
            if _coconut_match_check_4:  #1764 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1764 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #1764 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1755 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args)  #1755 (line in Coconut source)




@_coconut_tco  #1767 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #1767 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #1770 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: [_builtins.print(line) for line in _labelled_examples(args, property(prop))]))  #1771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #1767 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #1774 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #1780 (line in Coconut source)
    _coconut_where_roses_2 = [prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1) for i in range(args.maxSuccess)]  #1781 (line in Coconut source)
    _coconut_where_examples_0 = {name: rose for rose in reversed(_coconut_where_roses_2) if rose.outcome.ok for name in rose.outcome.labels}  #1782 (line in Coconut source)


    return [  #1775 (line in Coconut source)
        "*** Found example of {_coconut_format_0}".format(_coconut_format_0=(name)) + "".join(("\n" + line for line in smallest.outcome.args)) + "\n"  #1776 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #1777 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #1778 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #1774 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #1785 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #1786 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #1787 (line in Coconut source)
        return next(  #1788 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #1789 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, {"T": lambda: T})  #1788 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #1787 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #1785 (line in Coconut source)


@_coconut_tco  #1793 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #1793 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #1797 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #1798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #1793 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #1801 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #1806 (line in Coconut source)
    return [  #1807 (line in Coconut source)
        (name, property(x)) for name, x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #1808 (line in Coconut source)
        if name.startswith("prop_")]  #1809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #1801 (line in Coconut source)


@_coconut_tco  #1813 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1813 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #1818 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, prop) for name, prop in allProperties(module)]))  #1819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #1813 (line in Coconut source)


@_coconut_tco  #1822 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #1822 (line in Coconut source)
    _builtins.print("=== {_coconut_format_0} ===".format(_coconut_format_0=(name)))  #1823 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #1824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #1822 (line in Coconut source)


@_coconut_tco  #1827 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1827 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #1830 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, verbose(prop)) for name, prop in allProperties(module)]))  #1831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #1827 (line in Coconut source)


__all__ = [  #1834 (line in Coconut source)
    "Gen",  #1835 (line in Coconut source)
    "asGen",  #1836 (line in Coconut source)
    "choose",  #1837 (line in Coconut source)
    "elements",  #1838 (line in Coconut source)
    "oneof",  #1839 (line in Coconut source)
    "frequency",  #1840 (line in Coconut source)
    "sized",  #1841 (line in Coconut source)
    "getSize",  #1842 (line in Coconut source)
    "resize",  #1843 (line in Coconut source)
    "scale",  #1844 (line in Coconut source)
    "vectorOf",  #1845 (line in Coconut source)
    "listOf",  #1846 (line in Coconut source)
    "listOf1",  #1847 (line in Coconut source)
    "suchThat",  #1848 (line in Coconut source)
    "suchThatMaybe",  #1849 (line in Coconut source)
    "sublistOf",  #1850 (line in Coconut source)
    "shuffle",  #1851 (line in Coconut source)
    "generate",  #1852 (line in Coconut source)
    "sample_",  #1853 (line in Coconut source)
    "sample",  #1854 (line in Coconut source)
    "arbitrary",  #1855 (line in Coconut source)
    "vector",  #1856 (line in Coconut source)
    "shrinkIntegral",  #1857 (line in Coconut source)
    "shrinkList",  #1858 (line in Coconut source)
    "shrink",  #1859 (line in Coconut source)
    "Positive",  #1860 (line in Coconut source)
    "NonNegative",  #1861 (line in Coconut source)
    "NonZero",  #1862 (line in Coconut source)
    "NonEmptyList",  #1863 (line in Coconut source)
    "Property",  #1864 (line in Coconut source)
    "property",  #1865 (line in Coconut source)
    "forAllShrinkShow",  #1866 (line in Coconut source)
    "forAllShrink",  #1867 (line in Coconut source)
    "forAll",  #1868 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #1869 (line in Coconut source)
    "counterexample",  #1872 (line in Coconut source)
    "label",  #1873 (line in Coconut source)
    "collect",  #1874 (line in Coconut source)
    "classify",  #1875 (line in Coconut source)
    "noShrinking",  #1876 (line in Coconut source)
    "withMaxSuccess",  #1877 (line in Coconut source)
    "once",  #1878 (line in Coconut source)
    "conjoin",  #1879 (line in Coconut source)
    "disjoin",  #1880 (line in Coconut source)
    "Args",  #1881 (line in Coconut source)
    "stdArgs",  #1882 (line in Coconut source)
    "Result",  #1883 (line in Coconut source)
    "Success",  #1884 (line in Coconut source)
    "GaveUp",  #1885 (line in Coconut source)
    "Failure",  #1886 (line in Coconut source)
    "isSuccess",  #1887 (line in Coconut source)
    "quickCheckWithResult",  #1888 (line in Coconut source)
    "quickCheckResult",  #1889 (line in Coconut source)
    "quickCheckWith",  #1890 (line in Coconut source)
    "quickCheck",  #1891 (line in Coconut source)
    "assertProperty",  #1892 (line in Coconut source)
    "chooseInt",  #1893 (line in Coconut source)
    "chooseInteger",  #1894 (line in Coconut source)
    "chooseEnum",  #1895 (line in Coconut source)
    "chooseBoundedIntegral",  #1896 (line in Coconut source)
    "chooseAny",  #1897 (line in Coconut source)
    "growingElements",  #1898 (line in Coconut source)
    "suchThatMap",  #1899 (line in Coconut source)
    "applyArbitrary2",  #1900 (line in Coconut source)
    "applyArbitrary3",  #1901 (line in Coconut source)
    "applyArbitrary4",  #1902 (line in Coconut source)
    "infiniteListOf",  #1903 (line in Coconut source)
    "infiniteList",  #1904 (line in Coconut source)
    "orderedList",  #1905 (line in Coconut source)
    "arbitrarySizedIntegral",  #1906 (line in Coconut source)
    "arbitrarySizedNatural",  #1907 (line in Coconut source)
    "arbitrarySizedFractional",  #1908 (line in Coconut source)
    "arbitraryBoundedEnum",  #1909 (line in Coconut source)
    "arbitraryBoundedIntegral",  #1910 (line in Coconut source)
    "arbitraryUnicodeChar",  #1911 (line in Coconut source)
    "arbitraryASCIIChar",  #1912 (line in Coconut source)
    "arbitraryPrintableChar",  #1913 (line in Coconut source)
    "genericShrink",  #1914 (line in Coconut source)
    "shrinkNothing",  #1915 (line in Coconut source)
    "shrinkMap",  #1916 (line in Coconut source)
    "shrinkMapBy",  #1917 (line in Coconut source)
    "shrinkRealFrac",  #1918 (line in Coconut source)
    "shrinkBoundedEnum",  #1919 (line in Coconut source)
    "Fun",  #1920 (line in Coconut source)
    "applyFun",  #1921 (line in Coconut source)
    "applyFun2",  #1922 (line in Coconut source)
    "applyFun3",  #1923 (line in Coconut source)
    "Negative",  #1924 (line in Coconut source)
    "NonPositive",  #1925 (line in Coconut source)
    "Blind",  #1926 (line in Coconut source)
    "Fixed",  #1927 (line in Coconut source)
    "OrderedList",  #1928 (line in Coconut source)
    "SortedList",  #1929 (line in Coconut source)
    "Large",  #1930 (line in Coconut source)
    "Small",  #1931 (line in Coconut source)
    "Shrink2",  #1932 (line in Coconut source)
    "InfiniteList",  #1933 (line in Coconut source)
    "ASCIIString",  #1934 (line in Coconut source)
    "UnicodeString",  #1935 (line in Coconut source)
    "PrintableString",  #1936 (line in Coconut source)
    "Discard",  #1937 (line in Coconut source)
    "discard",  #1938 (line in Coconut source)
    "forAllShow",  #1939 (line in Coconut source)
    "forAllBlind",  #1940 (line in Coconut source)
    "forAllShrinkBlind",  #1941 (line in Coconut source)
    "shrinking",  #1942 (line in Coconut source)
    "total",  #1943 (line in Coconut source)
    "ioProperty",  #1944 (line in Coconut source)
    "idempotentIOProperty",  #1945 (line in Coconut source)
    "verbose",  #1946 (line in Coconut source)
    "withNumTests",  #1947 (line in Coconut source)
    "withDiscardRatio",  #1948 (line in Coconut source)
    "withMaxSize",  #1949 (line in Coconut source)
    "withMaxShrinks",  #1950 (line in Coconut source)
    "within",  #1951 (line in Coconut source)
    "discardAfter",  #1952 (line in Coconut source)
    "again",  #1953 (line in Coconut source)
    "mapSize",  #1954 (line in Coconut source)
    "whenFail",  #1955 (line in Coconut source)
    "expectFailure",  #1956 (line in Coconut source)
    "tabulate",  #1957 (line in Coconut source)
    "cover",  #1958 (line in Coconut source)
    "coverTable",  #1959 (line in Coconut source)
    "Confidence",  #1960 (line in Coconut source)
    "stdConfidence",  #1961 (line in Coconut source)
    "checkCoverage",  #1962 (line in Coconut source)
    "checkCoverageWith",  #1963 (line in Coconut source)
    "notEqual",  #1964 (line in Coconut source)
    "bothProperties",  #1965 (line in Coconut source)
    "eitherProperty",  #1966 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #1967 (line in Coconut source)
    "NoExpectedFailure",  #1972 (line in Coconut source)
    "recheck",  #1973 (line in Coconut source)
    "verboseCheck",  #1974 (line in Coconut source)
    "verboseCheckWith",  #1975 (line in Coconut source)
    "verboseCheckResult",  #1976 (line in Coconut source)
    "verboseCheckWithResult",  #1977 (line in Coconut source)
    "labelledExamples",  #1978 (line in Coconut source)
    "labelledExamplesWith",  #1979 (line in Coconut source)
    "quickCheckAll",  #1980 (line in Coconut source)
    "verboseCheckAll",  #1981 (line in Coconut source)
    "allProperties"]  #1982 (line in Coconut source)
