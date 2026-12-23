#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba46927b

# Compiled with Coconut version 3.4.0-post_dev28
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
_coconut_header_info = ('3.4.0-post_dev28', '39', True)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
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
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #261 (line in Coconut source)
    _load_instances()  #263 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #264 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_1, _coconut_where_args_1, tp)  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #253 (line in Coconut source)


@memoize()  #267 (line in Coconut source)
def _load_instances() -> None:  #268 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #269 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_instances)  #267 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #273 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #273 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #274 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #273 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #273 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_0:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #276 (line in Coconut source)
                origin = _coconut_sentinel  #276 (line in Coconut source)
                args = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #276 (line in Coconut source)
                args = _coconut_match_set_name_args  #276 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #276 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #276 (line in Coconut source)
                else:  #276 (line in Coconut source)
                    _coconut_match_check_0 = False  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #277 (line in Coconut source)
                origin = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #277 (line in Coconut source)
                if origin is T.Any or origin is int:  #277 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #277 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut_match_check_0 = False  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
            if _coconut_match_args_len == 3:  #278 (line in Coconut source)
                if _coconut_match_args[0] == float:  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)

                return Gen(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
            if _coconut_match_args_len == 3:  #279 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
            if _coconut_match_args_len == 3:  #280 (line in Coconut source)
                if _coconut_match_args[0] == str:  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)

                return Gen(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #280 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #281 (line in Coconut source)
                origin = _coconut_sentinel  #281 (line in Coconut source)
                tp = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #281 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #281 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #281 (line in Coconut source)
                if origin is type(None) or tp is None:  #281 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #281 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    _coconut_match_check_0 = False  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #282 (line in Coconut source)
                args = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #282 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                args = _coconut_match_set_name_args  #282 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #282 (line in Coconut source)


        if not _coconut_match_check_0:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #284 (line in Coconut source)
                elem_tp = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 3:  #284 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #284 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #284 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #284 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_1[0]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_0 = True  #284 (line in Coconut source)
            if _coconut_match_check_0:  #284 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #284 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #284 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #284 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #284 (line in Coconut source)

        if not _coconut_match_check_0:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #285 (line in Coconut source)
                args = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #285 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_match_check_0:  #285 (line in Coconut source)
                args = _coconut_match_set_name_args  #285 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #285 (line in Coconut source)

        if not _coconut_match_check_0:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #286 (line in Coconut source)
                origin = _coconut_sentinel  #286 (line in Coconut source)
                args = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #286 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_0 = True  #286 (line in Coconut source)
            if _coconut_match_check_0:  #286 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #286 (line in Coconut source)
                args = _coconut_match_set_name_args  #286 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #286 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #286 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #287 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_0 = False  #286 (line in Coconut source)

        if not _coconut_match_check_0:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #289 (line in Coconut source)
                origin = _coconut_sentinel  #289 (line in Coconut source)
                args = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #289 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #289 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_0 = True  #289 (line in Coconut source)
            if _coconut_match_check_0:  #289 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #289 (line in Coconut source)
                args = _coconut_match_set_name_args  #289 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #289 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #289 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #290 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_0 = False  #289 (line in Coconut source)

        if not _coconut_match_check_0:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #292 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #292 (line in Coconut source)
                origin = _coconut_sentinel  #292 (line in Coconut source)
                args = _coconut_sentinel  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_0 = True  #292 (line in Coconut source)
            if _coconut_match_check_0:  #292 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #292 (line in Coconut source)
                args = _coconut_match_set_name_args  #292 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #292 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  #293 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    _coconut_match_check_0 = False  #292 (line in Coconut source)

        if not _coconut_match_check_0:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #295 (line in Coconut source)
                origin = _coconut_sentinel  #295 (line in Coconut source)
                args = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #295 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #295 (line in Coconut source)
                args = _coconut_match_set_name_args  #295 (line in Coconut source)
                if origin is Maybe or origin is Just:  #295 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)(  #295 (line in Coconut source)
                        [(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #296 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_0 = False  #295 (line in Coconut source)

        if not _coconut_match_check_0:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #298 (line in Coconut source)
                args = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #298 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #298 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_0 = True  #298 (line in Coconut source)
            if _coconut_match_check_0:  #298 (line in Coconut source)
                args = _coconut_match_set_name_args  #298 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #298 (line in Coconut source)
                        [(fmap)(Left,  #300 (line in Coconut source)
                        arbitrary(args[  #301 (line in Coconut source)
                        0] if args else int)),  #300 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #301 (line in Coconut source)

        if not _coconut_match_check_0:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #304 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #304 (line in Coconut source)
                args = _coconut_sentinel  #304 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #304 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #304 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #304 (line in Coconut source)
                    if not _coconut_match_kwargs:  #304 (line in Coconut source)
                        _coconut_match_check_0 = True  #304 (line in Coconut source)
            if _coconut_match_check_0:  #304 (line in Coconut source)
                args = _coconut_match_set_name_args  #304 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #304 (line in Coconut source)

        if not _coconut_match_check_0:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #305 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #305 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #305 (line in Coconut source)
                origin = _coconut_sentinel  #305 (line in Coconut source)
                args = _coconut_sentinel  #305 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #305 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #305 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #305 (line in Coconut source)
                if not _coconut_match_kwargs:  #305 (line in Coconut source)
                    _coconut_match_check_0 = True  #305 (line in Coconut source)
            if _coconut_match_check_0:  #305 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #305 (line in Coconut source)
                args = _coconut_match_set_name_args  #305 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #305 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #305 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut_match_check_0 = False  #305 (line in Coconut source)

        if not _coconut_match_check_0:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #306 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #306 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #306 (line in Coconut source)
                origin = _coconut_sentinel  #306 (line in Coconut source)
                args = _coconut_sentinel  #306 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #306 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #306 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_0 = True  #306 (line in Coconut source)
            if _coconut_match_check_0:  #306 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #306 (line in Coconut source)
                args = _coconut_match_set_name_args  #306 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #306 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #306 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    _coconut_match_check_0 = False  #306 (line in Coconut source)

        if not _coconut_match_check_0:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #307 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #307 (line in Coconut source)
                tp = _coconut_sentinel  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #307 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_0 = True  #307 (line in Coconut source)
            if _coconut_match_check_0:  #307 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #307 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #308 (line in Coconut source)



        if _coconut_match_check_0 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args)  #273 (line in Coconut source)




@_coconut_tco  #311 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen[T.List[T.Any]]:  #311 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #311 (line in Coconut source)


def _quot2(i: int) -> int:  #318 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #318 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #322 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #326 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #322 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #330 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #332 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #333 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #334 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #335 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #330 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #339 (line in Coconut source)
    if (isinstance)(xs, str):  #340 (line in Coconut source)
        return y  #340 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #339 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #343 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #348 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #350 (line in Coconut source)
    _coconut_where_removals_0 = (  #351 (line in Coconut source)
        xs[:i] + xs[i + k:]  #352 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #353 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #354 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #356 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #357 (line in Coconut source)
        for i, x in enumerate(xs)  #358 (line in Coconut source)
        for y in shrink_elem(x))  #359 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #343 (line in Coconut source)


def _shrink_tuple(  #363 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]  #364 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #365 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #363 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #369 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #373 (line in Coconut source)
    _load_instances()  #375 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #376 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_2, _coconut_where_args_2, x)  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #369 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #379 (line in Coconut source)
        """shrink, given tp's origin and args."""  #379 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #380 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """shrink, given tp's origin and args."""  #379 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        if TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #379 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
        if not _coconut_match_check_1:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #382 (line in Coconut source)
                args = _coconut_sentinel  #382 (line in Coconut source)
                x = _coconut_sentinel  #382 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #382 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #382 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #382 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                args = _coconut_match_set_name_args  #382 (line in Coconut source)
                x = _coconut_match_set_name_x  #382 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #382 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #382 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut_match_check_1 = False  #382 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #383 (line in Coconut source)
                x = _coconut_sentinel  #383 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #383 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #383 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                x = _coconut_match_set_name_x  #383 (line in Coconut source)

                return [False,] if x else []  #383 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                origin = _coconut_sentinel  #384 (line in Coconut source)
                x = _coconut_sentinel  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                x = _coconut_match_set_name_x  #384 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #384 (line in Coconut source)

                    if (isinstance)(x, bool):  #385 (line in Coconut source)
                        return []  #385 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #385 (line in Coconut source)
                else:  #384 (line in Coconut source)
                    _coconut_match_check_1 = False  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #387 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #387 (line in Coconut source)
                x = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                if _coconut_match_args[0] == float:  #387 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #387 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_1 = True  #387 (line in Coconut source)
            if _coconut_match_check_1:  #387 (line in Coconut source)
                x = _coconut_match_set_name_x  #387 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #387 (line in Coconut source)

        if not _coconut_match_check_1:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #388 (line in Coconut source)
                x = _coconut_sentinel  #388 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                if _coconut_match_args[0] == str:  #388 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #388 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_1 = True  #388 (line in Coconut source)
            if _coconut_match_check_1:  #388 (line in Coconut source)
                x = _coconut_match_set_name_x  #388 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #388 (line in Coconut source)

        if not _coconut_match_check_1:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #389 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #389 (line in Coconut source)
                args = _coconut_sentinel  #389 (line in Coconut source)
                x = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #389 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #389 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #389 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_9  #389 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_1 = True  #389 (line in Coconut source)
            if _coconut_match_check_1:  #389 (line in Coconut source)
                args = _coconut_match_set_name_args  #389 (line in Coconut source)
                x = _coconut_match_set_name_x  #389 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #389 (line in Coconut source)


        if not _coconut_match_check_1:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #391 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #391 (line in Coconut source)
                elem_tp = _coconut_sentinel  #391 (line in Coconut source)
                x = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #391 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #391 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #391 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut_match_temp_11[1] == Ellipsis):  #391 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_11[0]  #391 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_match_check_1:  #391 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #391 (line in Coconut source)
                x = _coconut_match_set_name_x  #391 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #391 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #391 (line in Coconut source)

        if not _coconut_match_check_1:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #392 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #392 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #392 (line in Coconut source)
                args = _coconut_sentinel  #392 (line in Coconut source)
                x = _coconut_sentinel  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #392 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #392 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_13  #392 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                args = _coconut_match_set_name_args  #392 (line in Coconut source)
                x = _coconut_match_set_name_x  #392 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #393 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #393 (line in Coconut source)
                origin = _coconut_sentinel  #393 (line in Coconut source)
                args = _coconut_sentinel  #393 (line in Coconut source)
                x = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #393 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #393 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #393 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #393 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #393 (line in Coconut source)
                args = _coconut_match_set_name_args  #393 (line in Coconut source)
                x = _coconut_match_set_name_x  #393 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #393 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #393 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #394 (line in Coconut source)
                else:  #393 (line in Coconut source)
                    _coconut_match_check_1 = False  #393 (line in Coconut source)

        if not _coconut_match_check_1:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if TYPE_CHECKING:  #396 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #396 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #396 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #396 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #396 (line in Coconut source)
                origin = _coconut_sentinel  #396 (line in Coconut source)
                args = _coconut_sentinel  #396 (line in Coconut source)
                x = _coconut_sentinel  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #396 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #396 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #396 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #396 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #396 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_1 = True  #396 (line in Coconut source)
            if _coconut_match_check_1:  #396 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #396 (line in Coconut source)
                args = _coconut_match_set_name_args  #396 (line in Coconut source)
                x = _coconut_match_set_name_x  #396 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #396 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #397 (line in Coconut source)
                else:  #396 (line in Coconut source)
                    _coconut_match_check_1 = False  #396 (line in Coconut source)

        if not _coconut_match_check_1:  #399 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #399 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #399 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #399 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #399 (line in Coconut source)
                origin = _coconut_sentinel  #399 (line in Coconut source)
                args = _coconut_sentinel  #399 (line in Coconut source)
                x = _coconut_sentinel  #399 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #399 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #399 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #399 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #399 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_21  #399 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_22  #399 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #399 (line in Coconut source)
                if not _coconut_match_kwargs:  #399 (line in Coconut source)
                    _coconut_match_check_1 = True  #399 (line in Coconut source)
            if _coconut_match_check_1:  #399 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #399 (line in Coconut source)
                args = _coconut_match_set_name_args  #399 (line in Coconut source)
                x = _coconut_match_set_name_x  #399 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #399 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #400 (line in Coconut source)
                else:  #399 (line in Coconut source)
                    _coconut_match_check_1 = False  #399 (line in Coconut source)

        if not _coconut_match_check_1:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #402 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #402 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #402 (line in Coconut source)
                origin = _coconut_sentinel  #402 (line in Coconut source)
                args = _coconut_sentinel  #402 (line in Coconut source)
                y = _coconut_sentinel  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #402 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just):  #402 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut.matched_fields  #402 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_1 = True  #402 (line in Coconut source)
            if _coconut_match_check_1:  #402 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #402 (line in Coconut source)
                args = _coconut_match_set_name_args  #402 (line in Coconut source)
                y = _coconut_match_set_name_y  #402 (line in Coconut source)
                if origin is Maybe or origin is Just:  #402 (line in Coconut source)

                    return [nothing,] + [  #402 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #403 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut_match_check_1 = False  #402 (line in Coconut source)

        if not _coconut_match_check_1:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #405 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #405 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #405 (line in Coconut source)
                args = _coconut_sentinel  #405 (line in Coconut source)
                l = _coconut_sentinel  #405 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #405 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #405 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2]  #405 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Left):  #405 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  # type: _coconut.matched_fields  #405 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #405 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_27[0]  #405 (line in Coconut source)
                            if not _coconut_match_kwargs:  #405 (line in Coconut source)
                                _coconut_match_check_1 = True  #405 (line in Coconut source)
            if _coconut_match_check_1:  #405 (line in Coconut source)
                args = _coconut_match_set_name_args  #405 (line in Coconut source)
                l = _coconut_match_set_name_l  #405 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #405 (line in Coconut source)

        if not _coconut_match_check_1:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #406 (line in Coconut source)
            if TYPE_CHECKING:  #406 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #406 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #406 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #406 (line in Coconut source)
                args = _coconut_sentinel  #406 (line in Coconut source)
                r = _coconut_sentinel  #406 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #406 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #406 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2]  #406 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Right):  #406 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1)  # type: _coconut.matched_fields  #406 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #406 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_29[0]  #406 (line in Coconut source)
                            if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                _coconut_match_check_1 = True  #406 (line in Coconut source)
            if _coconut_match_check_1:  #406 (line in Coconut source)
                args = _coconut_match_set_name_args  #406 (line in Coconut source)
                r = _coconut_match_set_name_r  #406 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #406 (line in Coconut source)

        if not _coconut_match_check_1:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #407 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #407 (line in Coconut source)
                origin = _coconut_sentinel  #407 (line in Coconut source)
                args = _coconut_sentinel  #407 (line in Coconut source)
                x = _coconut_sentinel  #407 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #407 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #407 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #407 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_30  #407 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_31  #407 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_1 = True  #407 (line in Coconut source)
            if _coconut_match_check_1:  #407 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #407 (line in Coconut source)
                args = _coconut_match_set_name_args  #407 (line in Coconut source)
                x = _coconut_match_set_name_x  #407 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #407 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #411 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #412 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #408 (line in Coconut source)
                        lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #409 (line in Coconut source)

                else:  #407 (line in Coconut source)
                    _coconut_match_check_1 = False  #407 (line in Coconut source)

        if not _coconut_match_check_1:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
            if _coconut_match_args_len == 3:  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_1 = True  #413 (line in Coconut source)
            if _coconut_match_check_1:  #413 (line in Coconut source)

                return []  #413 (line in Coconut source)



        if _coconut_match_check_1 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args)  #379 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #416 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #417 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #416 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #423 (line in Coconut source)
if TYPE_CHECKING:  #423 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_17'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_17]):  #423 (line in Coconut source)
        __match_args__ = ('getPositive',)  #423 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_17'):  #423 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #423 (line in Coconut source)
        @_coconut.property  #423 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_17':  #423 (line in Coconut source)
            raise _coconut.NotImplementedError()  #423 (line in Coconut source)
else:  #423 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_17')]), _coconut.typing.Generic[_coconut_typevar_A_17]):  #423 (line in Coconut source)
        __slots__ = ()  #423 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_17], _coconut.typing.Generic[_coconut_typevar_A_17]):  #423 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #427 (line in Coconut source)

    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('getPositive',)  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        getPositive: _coconut_typevar_A_17  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)

    @classmethod  #429 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #430 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #431 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #433 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #434 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #434 (line in Coconut source)

_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #437 (line in Coconut source)
if TYPE_CHECKING:  #437 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_18'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #437 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #437 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_18'):  #437 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #437 (line in Coconut source)
        @_coconut.property  #437 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_18':  #437 (line in Coconut source)
            raise _coconut.NotImplementedError()  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_18')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #437 (line in Coconut source)
        __slots__ = ()  #437 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #437 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #440 (line in Coconut source)

    __slots__ = ()  #437 (line in Coconut source)
    _coconut_is_data = True  #437 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #437 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #437 (line in Coconut source)
    def __eq__(self, other):  #437 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #437 (line in Coconut source)
    def __hash__(self):  #437 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #437 (line in Coconut source)
    if not TYPE_CHECKING:  #437 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_18  #437 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #437 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #437 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #437 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #437 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #437 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #437 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #437 (line in Coconut source)

    @classmethod  #442 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #443 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #444 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #446 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #447 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #447 (line in Coconut source)

_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #450 (line in Coconut source)
if TYPE_CHECKING:  #450 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #450 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #450 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_19'):  #450 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #450 (line in Coconut source)
        @_coconut.property  #450 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_19':  #450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #450 (line in Coconut source)
else:  #450 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #450 (line in Coconut source)
        __slots__ = ()  #450 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #450 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #453 (line in Coconut source)

    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        getNonZero: _coconut_typevar_A_19  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)

    @classmethod  #455 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #456 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #457 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #459 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #460 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #460 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #463 (line in Coconut source)
if TYPE_CHECKING:  #463 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #463 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #463 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_20]'):  #463 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #463 (line in Coconut source)
        @_coconut.property  #463 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_20]':  #463 (line in Coconut source)
            raise _coconut.NotImplementedError()  #463 (line in Coconut source)
else:  #463 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #463 (line in Coconut source)
        __slots__ = ()  #463 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #463 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #467 (line in Coconut source)

    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_20]  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #463 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)

    @classmethod  #469 (line in Coconut source)
    @_coconut_tco  #470 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #470 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #471 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #473 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #474 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #474 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #480 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #494 (line in Coconut source)


    __slots__ = ()  #480 (line in Coconut source)
    _coconut_is_data = True  #480 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #480 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #480 (line in Coconut source)
    def __eq__(self, other):  #480 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #480 (line in Coconut source)
    def __hash__(self):  #480 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #480 (line in Coconut source)
        args: T.Tuple[str, ...]  #480 (line in Coconut source)
        labels: T.Tuple[str, ...]  #480 (line in Coconut source)
        messages: T.Tuple[str, ...]  #480 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #480 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #480 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #480 (line in Coconut source)
        options: T.Dict[str, T.Any]  #480 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #480 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #480 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #480 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #480 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #480 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #480 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #480 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #480 (line in Coconut source)
    def __new__(cls,  #480 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #481 (line in Coconut source)
        args: T.Tuple[str, ...]=(),  #482 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #483 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #484 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #485 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #486 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #487 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #488 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #489 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #480 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #480 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #480 (line in Coconut source)

class Discard(Exception):  #497 (line in Coconut source)
    """What discard raises."""  #498 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #501 (line in Coconut source)
    __slots__ = ()  #501 (line in Coconut source)
    _coconut_is_data = True  #501 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #501 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #501 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #501 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #501 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #501 (line in Coconut source)
    def __eq__(self, other):  #501 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #501 (line in Coconut source)
    def __hash__(self):  #501 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #501 (line in Coconut source)
    if not TYPE_CHECKING:  #501 (line in Coconut source)
        outcome: _Outcome  #501 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #501 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #501 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #501 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #501 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #501 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #501 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #501 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #501 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #501 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #501 (line in Coconut source)
    if not TYPE_CHECKING:  #501 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #501 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #501 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #501 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #504 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #508 (line in Coconut source)
    __slots__ = ()  #504 (line in Coconut source)
    _coconut_is_data = True  #504 (line in Coconut source)
    __match_args__ = ('rose',)  #504 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #504 (line in Coconut source)
    def __eq__(self, other):  #504 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #504 (line in Coconut source)
    def __hash__(self):  #504 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #504 (line in Coconut source)
    if not TYPE_CHECKING:  #504 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #504 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #504 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #504 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #504 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #504 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #504 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #504 (line in Coconut source)

    def __repr__(self) -> str:  #509 (line in Coconut source)
        return "<Property>"  #509 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #509 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #512 (line in Coconut source)
    return _Rose(_Outcome(ok))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #512 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #516 (line in Coconut source)
    try:  #517 (line in Coconut source)
        result = func()  #518 (line in Coconut source)
    except Discard:  #519 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #520 (line in Coconut source)
    except Exception as err:  #521 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #522 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #516 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #526 (line in Coconut source)
    import inspect  #527 (line in Coconut source)
    hints = T.get_type_hints(func)  #528 (line in Coconut source)
    return [  #529 (line in Coconut source)
        hints.get(p.name, T.Any)  #530 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #531 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #526 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def _function_property(  #536 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()  #537 (line in Coconut source)
    ) -> Property:  #538 (line in Coconut source)
    if not types:  #539 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #539 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #539 (line in Coconut source)
        arbitrary(types[0]),  #540 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #541 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #536 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def property(prop: T.Any) -> Property:  #546 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #553 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #554 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #555 (line in Coconut source)
    if TYPE_CHECKING:  #555 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #555 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #555 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #555 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #555 (line in Coconut source)
            _coconut_case_match_check_0 = True  #555 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #555 (line in Coconut source)
        if TYPE_CHECKING:  #555 (line in Coconut source)
            try: assert _coconut.isinstance(prop, Property)  #555 (line in Coconut source)
            finally: pass  #555 (line in Coconut source)
        return prop  #556 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #557 (line in Coconut source)
        if TYPE_CHECKING:  #557 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #557 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, Property)  #557 (line in Coconut source)
            finally: pass  #557 (line in Coconut source)
        _coconut_case_match_check_0 = True  #557 (line in Coconut source)
        if _coconut_case_match_check_0:  #557 (line in Coconut source)
            _coconut_case_match_check_0 = False  #557 (line in Coconut source)
            if not _coconut_case_match_check_0:  #557 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #557 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #557 (line in Coconut source)

            if not _coconut_case_match_check_0:  #557 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #557 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #557 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                try: assert _coconut.isinstance(prop, bool) or prop is None  #557 (line in Coconut source)
                finally: pass  #557 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #558 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #559 (line in Coconut source)
        if TYPE_CHECKING:  #559 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #559 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, bool) and prop is not None  #559 (line in Coconut source)
            finally: pass  #559 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #559 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut.matched_fields  #559 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #559 (line in Coconut source)
                _coconut_case_match_check_0 = True  #559 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                try: assert _coconut.isinstance(prop, IO)  #559 (line in Coconut source)
                finally: pass  #559 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #560 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #561 (line in Coconut source)
        if TYPE_CHECKING:  #561 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #561 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #561 (line in Coconut source)
            finally: pass  #561 (line in Coconut source)
        _coconut_case_match_check_0 = True  #561 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #561 (line in Coconut source)
            _coconut_case_match_check_0 = False  #561 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                assert type(prop) is tuple and not prop  #561 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #562 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #563 (line in Coconut source)
        if TYPE_CHECKING:  #563 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #563 (line in Coconut source)
        _coconut_case_match_check_0 = True  #563 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #563 (line in Coconut source)
            _coconut_case_match_check_0 = False  #563 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                assert callable(prop)  #563 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #564 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #554 (line in Coconut source)
        if TYPE_CHECKING:  #554 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #554 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #554 (line in Coconut source)
                _coconut.match_already_handled()  #554 (line in Coconut source)
            else:  #554 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #554 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #554 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #546 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #568 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #568 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _rose_for(  #572 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #573 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #574 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #575 (line in Coconut source)
    n: int,  #576 (line in Coconut source)
    seed: int,  #577 (line in Coconut source)
    x: T.Any,  #578 (line in Coconut source)
    ) -> _Rose:  #579 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #580 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #582 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(show_arg(x), rose), _coconut_where_rose_0)  #584 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #581 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #572 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _for_all_rose(  #587 (line in Coconut source)
    gen: Gen,  #588 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #589 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #590 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #591 (line in Coconut source)
    n: int,  #592 (line in Coconut source)
    r: _random.Random  #593 (line in Coconut source)
    ) -> _Rose:  #594 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #596 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #595 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #587 (line in Coconut source)


def forAllShrinkShow(  #599 (line in Coconut source)
    gen: Gen,  #600 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #601 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #602 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #603 (line in Coconut source)
    ) -> Property:  #604 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #607 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #599 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def forAllShrink(  #611 (line in Coconut source)
    gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]  #612 (line in Coconut source)
    ) -> Property:  #613 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #611 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #620 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #620 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #628 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #628 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #632 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #632 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #636 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #636 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #640 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #640 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #644 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #648 (line in Coconut source)
    if cond:  #649 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #649 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #649 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #644 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #655 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #660 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #655 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #666 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #670 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #666 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #674 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #674 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #682 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #682 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #690 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #693 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #690 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #697 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #700 (line in Coconut source)
    if cond:  #701 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #701 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #697 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #704 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #707 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #704 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #711 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #714 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #711 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def once(prop: T.Any) -> Property:  #718 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #718 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #725 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #732 (line in Coconut source)


    return (_Rose(_Outcome(  #726 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #727 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #728 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #729 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #730 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #726 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #725 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #735 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #739 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #735 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #743 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #745 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #744 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #743 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #748 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #752 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #753 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #748 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #759 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #772 (line in Coconut source)


    __slots__ = ()  #759 (line in Coconut source)
    _coconut_is_data = True  #759 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #759 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #759 (line in Coconut source)
    def __eq__(self, other):  #759 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #759 (line in Coconut source)
    def __hash__(self):  #759 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #759 (line in Coconut source)
    if not TYPE_CHECKING:  #759 (line in Coconut source)
        maxSuccess: int  #759 (line in Coconut source)
        maxDiscardRatio: int  #759 (line in Coconut source)
        maxSize: int  #759 (line in Coconut source)
        maxShrinks: int  #759 (line in Coconut source)
        chatty: bool  #759 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #759 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #759 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #759 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #759 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #759 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #759 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #759 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #759 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #759 (line in Coconut source)
    def __new__(cls,  #759 (line in Coconut source)
        maxSuccess: int=100,  #760 (line in Coconut source)
        maxDiscardRatio: int=10,  #761 (line in Coconut source)
        maxSize: int=100,  #762 (line in Coconut source)
        maxShrinks: int=1000,  #763 (line in Coconut source)
        chatty: bool=True,  #764 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #765 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #766 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #759 (line in Coconut source)
    if not TYPE_CHECKING:  #759 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #759 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #759 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #759 (line in Coconut source)

stdArgs = Args()  #775 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #778 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #781 (line in Coconut source)
    __slots__ = ()  #778 (line in Coconut source)
    if TYPE_CHECKING:  #778 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #778 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #778 (line in Coconut source)
    else:  #778 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #778 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #778 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #782 (line in Coconut source)
    __slots__ = ()  #782 (line in Coconut source)
    _coconut_is_data = True  #782 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #782 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #782 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #782 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #782 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #782 (line in Coconut source)
    def __eq__(self, other):  #782 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #782 (line in Coconut source)
    def __hash__(self):  #782 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #782 (line in Coconut source)
    if not TYPE_CHECKING:  #782 (line in Coconut source)
        numTests: int  #782 (line in Coconut source)
        labels: T.Dict[str, int]  #782 (line in Coconut source)
        output: str  #782 (line in Coconut source)
        numDiscarded: int  #782 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #782 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #782 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #782 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #782 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #782 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #782 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #782 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #782 (line in Coconut source)
    def __new__(cls,  #782 (line in Coconut source)
        numTests: int,  #783 (line in Coconut source)
        labels: T.Dict[str, int],  #784 (line in Coconut source)
        output: str,  #785 (line in Coconut source)
        numDiscarded: int=0,  #786 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #787 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #782 (line in Coconut source)
    if not TYPE_CHECKING:  #782 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #782 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #782 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #782 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #789 (line in Coconut source)
    __slots__ = ()  #789 (line in Coconut source)
    _coconut_is_data = True  #789 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #789 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #789 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #789 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #789 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #789 (line in Coconut source)
    def __eq__(self, other):  #789 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #789 (line in Coconut source)
    def __hash__(self):  #789 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #789 (line in Coconut source)
    if not TYPE_CHECKING:  #789 (line in Coconut source)
        numTests: int  #789 (line in Coconut source)
        numDiscarded: int  #789 (line in Coconut source)
        output: str  #789 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #789 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #789 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #789 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #789 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #789 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #789 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #789 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #789 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #790 (line in Coconut source)
    __slots__ = ()  #790 (line in Coconut source)
    _coconut_is_data = True  #790 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #790 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #790 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #790 (line in Coconut source)
    def __eq__(self, other):  #790 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #790 (line in Coconut source)
    def __hash__(self):  #790 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #790 (line in Coconut source)
    if not TYPE_CHECKING:  #790 (line in Coconut source)
        numTests: int  #790 (line in Coconut source)
        numShrinks: int  #790 (line in Coconut source)
        failingTestCase: T.List[str]  #790 (line in Coconut source)
        reason: str  #790 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #790 (line in Coconut source)
        output: str  #790 (line in Coconut source)
        usedSeed: int  #790 (line in Coconut source)
        usedSize: int  #790 (line in Coconut source)
        numDiscarded: int  #790 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #790 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #790 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #790 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #790 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #790 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #790 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #790 (line in Coconut source)
    def __new__(cls,  #790 (line in Coconut source)
        numTests: int,  #791 (line in Coconut source)
        numShrinks: int,  #792 (line in Coconut source)
        failingTestCase: T.List[str],  #793 (line in Coconut source)
        reason: str,  #794 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #795 (line in Coconut source)
        output: str,  #796 (line in Coconut source)
        usedSeed: int=0,  #797 (line in Coconut source)
        usedSize: int=0,  #798 (line in Coconut source)
        numDiscarded: int=0):  #799 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #790 (line in Coconut source)
    if not TYPE_CHECKING:  #790 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #790 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #790 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #790 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #801 (line in Coconut source)
    __slots__ = ()  #801 (line in Coconut source)
    _coconut_is_data = True  #801 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #801 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #801 (line in Coconut source)
    def __eq__(self, other):  #801 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #801 (line in Coconut source)
    def __hash__(self):  #801 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #801 (line in Coconut source)
    if not TYPE_CHECKING:  #801 (line in Coconut source)
        numTests: int  #801 (line in Coconut source)
        output: str  #801 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #801 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #801 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #801 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #801 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #801 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #801 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #801 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #801 (line in Coconut source)


if TYPE_CHECKING:  #778 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #778 (line in Coconut source)
else:  #778 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #778 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #778 (line in Coconut source)
    Result = _coconut_union_Result  #778 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #804 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #807 (line in Coconut source)
    return (isinstance)(result, Success)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #804 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #811 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #811 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #815 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #817 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #816 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #815 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #820 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #820 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #824 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #824 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #827 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #827 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #831 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in _by_frequency(labels)))  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #831 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #835 (line in Coconut source)
    return "".join(  #836 (line in Coconut source)
        (f"\n\n{name} ({total} in total):" + "".join(  #837 (line in Coconut source)
            (f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)))  #838 (line in Coconut source)
        for name, counts in tables.items()  #840 (line in Coconut source)
        for total in [sum(counts.values()),]))  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #835 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #845 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #853 (line in Coconut source)

    __slots__ = ()  #845 (line in Coconut source)
    _coconut_is_data = True  #845 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #845 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #845 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #845 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #845 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #845 (line in Coconut source)
    def __eq__(self, other):  #845 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #845 (line in Coconut source)
    def __hash__(self):  #845 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #845 (line in Coconut source)
    if not TYPE_CHECKING:  #845 (line in Coconut source)
        passed: int  #845 (line in Coconut source)
        discarded: int  #845 (line in Coconut source)
        labels: T.Dict[str, int]  #845 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #845 (line in Coconut source)
        options: T.Dict[str, T.Any]  #845 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #845 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #845 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #845 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #845 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #845 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #845 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #845 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #845 (line in Coconut source)
    def __new__(cls,  #845 (line in Coconut source)
        passed: int=0,  #846 (line in Coconut source)
        discarded: int=0,  #847 (line in Coconut source)
        labels: T.Dict[str, int]={},  #848 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #849 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #850 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #851 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #845 (line in Coconut source)
    if not TYPE_CHECKING:  #845 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #845 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #845 (line in Coconut source)

    @_coconut_tco  #855 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #855 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #855 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #855 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #858 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #858 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #862 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #866 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #867 (line in Coconut source)
    _coconut_where_failed_0 = ident(_coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #868 (line in Coconut source)
    _coconut_where_reason_0 = (("Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #869 (line in Coconut source)
    _coconut_where_output_0 = (  #870 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #871 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #872 (line in Coconut source)
        + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #873 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #863 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #864 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #862 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #880 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #885 (line in Coconut source)


    __slots__ = ()  #880 (line in Coconut source)
    _coconut_is_data = True  #880 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #880 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #880 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #880 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #880 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #880 (line in Coconut source)
    def __eq__(self, other):  #880 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #880 (line in Coconut source)
    def __hash__(self):  #880 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #880 (line in Coconut source)
    if not TYPE_CHECKING:  #880 (line in Coconut source)
        certainty: int  #880 (line in Coconut source)
        tolerance: float  #880 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #880 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #880 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #880 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #880 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #880 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #880 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #880 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #880 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #888 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #891 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #892 (line in Coconut source)

    __slots__ = ()  #891 (line in Coconut source)
    _coconut_is_data = True  #891 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #891 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #891 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #891 (line in Coconut source)
    def __eq__(self, other):  #891 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #891 (line in Coconut source)
    def __hash__(self):  #891 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #891 (line in Coconut source)
    if not TYPE_CHECKING:  #891 (line in Coconut source)
        what: str  #891 (line in Coconut source)
        count: int  #891 (line in Coconut source)
        total: int  #891 (line in Coconut source)
        wanted: float  #891 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #891 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #891 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #891 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #891 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #891 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #891 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #891 (line in Coconut source)

    def bound(self, p: float) -> float:  #894 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #895 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #897 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #898 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #899 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #896 (line in Coconut source)


    def warning(self) -> str:  #901 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #901 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #901 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #904 (line in Coconut source)
    return [  #905 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #906 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #907 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #908 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #904 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #913 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #914 (line in Coconut source)
    return "".join(  #915 (line in Coconut source)
        ("\n" + c.warning()  #916 (line in Coconut source)
        for c in _coverage(run)  #917 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #913 (line in Coconut source)


@_coconut_tco  #922 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #922 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #925 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #922 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #923 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #922 (line in Coconut source)


def _passed(run: _Run) -> Result:  #928 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #929 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(("\n" + c.warning() for c in _coverage(run) if c.count < c.total * c.wanted / 100))  #939 (line in Coconut source)


    return Success(  #930 (line in Coconut source)
        run.passed,  #931 (line in Coconut source)
        dict(run.labels),  #932 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #933 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #934 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #935 (line in Coconut source)
        run.discarded,  #936 (line in Coconut source)
        run.tables)  #937 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #928 (line in Coconut source)


if TYPE_CHECKING:  #942 (line in Coconut source)
    @_coconut_tco  #942 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #942 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #942 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #942 (line in Coconut source)
else:  #942 (line in Coconut source)
    @_coconut_tco  #942 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #943 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #942 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #942 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #942 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #942 (line in Coconut source)

        if TYPE_CHECKING:  #942 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #942 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #942 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #942 (line in Coconut source)
        if not _coconut_match_check_2:  #945 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #945 (line in Coconut source)
            if TYPE_CHECKING:  #945 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #945 (line in Coconut source)
                run = _coconut_sentinel  #945 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #945 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #945 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_35  #945 (line in Coconut source)
                if not _coconut_match_kwargs:  #945 (line in Coconut source)
                    _coconut_match_check_2 = True  #945 (line in Coconut source)
            if _coconut_match_check_2:  #945 (line in Coconut source)
                run = _coconut_match_set_name_run  #945 (line in Coconut source)
                if not run.options.get("expect", True):  #945 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #945 (line in Coconut source)
                        NoExpectedFailure(run.passed, f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #946 (line in Coconut source)
                else:  #945 (line in Coconut source)
                    _coconut_match_check_2 = False  #945 (line in Coconut source)

        if not _coconut_match_check_2:  #948 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #948 (line in Coconut source)
            if TYPE_CHECKING:  #948 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #948 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #948 (line in Coconut source)
                run = _coconut_sentinel  #948 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #948 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #948 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_36  #948 (line in Coconut source)
                if not _coconut_match_kwargs:  #948 (line in Coconut source)
                    _coconut_match_check_2 = True  #948 (line in Coconut source)
            if _coconut_match_check_2:  #948 (line in Coconut source)
                run = _coconut_match_set_name_run  #948 (line in Coconut source)
                if "checkCoverage" not in run.options:  #948 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #948 (line in Coconut source)
                else:  #948 (line in Coconut source)
                    _coconut_match_check_2 = False  #948 (line in Coconut source)

        if not _coconut_match_check_2:  #949 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #949 (line in Coconut source)
            if TYPE_CHECKING:  #949 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #949 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #949 (line in Coconut source)
                run = _coconut_sentinel  #949 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #949 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #949 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37  #949 (line in Coconut source)
                if not _coconut_match_kwargs:  #949 (line in Coconut source)
                    _coconut_match_check_2 = True  #949 (line in Coconut source)
            if _coconut_match_check_2:  #949 (line in Coconut source)
                run = _coconut_match_set_name_run  #949 (line in Coconut source)
                if _not_covered(run):  #949 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #949 (line in Coconut source)
                        Failure(  #950 (line in Coconut source)
                            run.passed,  #951 (line in Coconut source)
                            0, [],  #952 (line in Coconut source)
                            "Insufficient coverage",  #954 (line in Coconut source)
                            None,  #955 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(run)))  #956 (line in Coconut source)
                else:  #949 (line in Coconut source)
                    _coconut_match_check_2 = False  #949 (line in Coconut source)

        if not _coconut_match_check_2:  #959 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #959 (line in Coconut source)
            if TYPE_CHECKING:  #959 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #959 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #959 (line in Coconut source)
                run = _coconut_sentinel  #959 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #959 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #959 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_38  #959 (line in Coconut source)
                if not _coconut_match_kwargs:  #959 (line in Coconut source)
                    _coconut_match_check_2 = True  #959 (line in Coconut source)
            if _coconut_match_check_2:  #959 (line in Coconut source)
                run = _coconut_match_set_name_run  #959 (line in Coconut source)
                if _surely_covered(run):  #959 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
                    return _coconut_tail_call_of(run.finish)(_passed(run))  #959 (line in Coconut source)

                else:  #959 (line in Coconut source)
                    _coconut_match_check_2 = False  #959 (line in Coconut source)

        if not _coconut_match_check_2:  #961 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #961 (line in Coconut source)
            if TYPE_CHECKING:  #961 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #961 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #961 (line in Coconut source)
                run = _coconut_sentinel  #961 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #961 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #961 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_39  #961 (line in Coconut source)
                if not _coconut_match_kwargs:  #961 (line in Coconut source)
                    _coconut_match_check_2 = True  #961 (line in Coconut source)
            if _coconut_match_check_2:  #961 (line in Coconut source)
                run = _coconut_match_set_name_run  #961 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #961 (line in Coconut source)



        if _coconut_match_check_2 is False:  #942 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args)  #942 (line in Coconut source)




if TYPE_CHECKING:  #964 (line in Coconut source)
    @_coconut_tco  #964 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #964 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #964 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #964 (line in Coconut source)
else:  #964 (line in Coconut source)
    @_coconut_tco  #964 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #965 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #964 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #964 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #964 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #964 (line in Coconut source)

        if TYPE_CHECKING:  #964 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #964 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #964 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #964 (line in Coconut source)
        if not _coconut_match_check_3:  #967 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #967 (line in Coconut source)
            if TYPE_CHECKING:  #967 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #967 (line in Coconut source)
                run = _coconut_sentinel  #967 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #967 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #967 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_40  #967 (line in Coconut source)
                if not _coconut_match_kwargs:  #967 (line in Coconut source)
                    _coconut_match_check_3 = True  #967 (line in Coconut source)
            if _coconut_match_check_3:  #967 (line in Coconut source)
                run = _coconut_match_set_name_run  #967 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #967 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #967 (line in Coconut source)
                else:  #967 (line in Coconut source)
                    _coconut_match_check_3 = False  #967 (line in Coconut source)

        if not _coconut_match_check_3:  #968 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #968 (line in Coconut source)
            if TYPE_CHECKING:  #968 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #968 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #968 (line in Coconut source)
                run = _coconut_sentinel  #968 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #968 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #968 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_41  #968 (line in Coconut source)
                if not _coconut_match_kwargs:  #968 (line in Coconut source)
                    _coconut_match_check_3 = True  #968 (line in Coconut source)
            if _coconut_match_check_3:  #968 (line in Coconut source)
                run = _coconut_match_set_name_run  #968 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #968 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #968 (line in Coconut source)
                        GaveUp(  #969 (line in Coconut source)
                            run.passed,  #970 (line in Coconut source)
                            run.discarded,  #971 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #972 (line in Coconut source)
                                run.discarded  #973 (line in Coconut source)
                            ) + " discarded tests."))  #974 (line in Coconut source)
                else:  #968 (line in Coconut source)
                    _coconut_match_check_3 = False  #968 (line in Coconut source)

        if not _coconut_match_check_3:  #977 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #977 (line in Coconut source)
            if TYPE_CHECKING:  #977 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #977 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_sentinel  #977 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #977 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #977 (line in Coconut source)
                rng = _coconut_sentinel  #977 (line in Coconut source)
                p = _coconut_sentinel  #977 (line in Coconut source)
                run = _coconut_sentinel  #977 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #977 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #977 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #977 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #977 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_42  #977 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_43  #977 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #977 (line in Coconut source)
                if not _coconut_match_kwargs:  #977 (line in Coconut source)
                    _coconut_match_check_3 = True  #977 (line in Coconut source)
            if _coconut_match_check_3:  #977 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #977 (line in Coconut source)
                p = _coconut_match_set_name_p  #977 (line in Coconut source)
                run = _coconut_match_set_name_run  #977 (line in Coconut source)

                max_size = run.options["maxSize"]  #978 (line in Coconut source)
                size = min(max_size, (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #979 (line in Coconut source)
                first = run.passed == run.discarded == 0  #980 (line in Coconut source)
                used_seed, used_size = (  #981 (line in Coconut source)
                    run.options["replay"] if first and run.options["replay"] else (rng.getrandbits(64), size))  #982 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #984 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(rose, used_seed, used_size, run._replace(options=run.options | rose.outcome.options))  #985 (line in Coconut source)



        if _coconut_match_check_3 is False:  #964 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args)  #964 (line in Coconut source)




@_coconut_tco  #988 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #988 (line in Coconut source)
    outcome = rose.outcome  #989 (line in Coconut source)
    if run.options.get("verbose"):  #990 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[outcome.ok]  #991 (line in Coconut source)
        _builtins.print(shown + ":" + "".join(("\n" + line for line in outcome.args)) + "\n")  #992 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #993 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #994 (line in Coconut source)
    if TYPE_CHECKING:  #994 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #994 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #994 (line in Coconut source)
        _coconut_case_match_check_1 = True  #994 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #994 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #994 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #995 (line in Coconut source)
        if TYPE_CHECKING:  #995 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #995 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #995 (line in Coconut source)
            _coconut_case_match_check_1 = True  #995 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #995 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #995 (line in Coconut source)
                passed=run.passed + 1,  #996 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #997 (line in Coconut source)
                tables=reduce(  #998 (line in Coconut source)
                    lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])},  #999 (line in Coconut source)
                    outcome.tables,  #1000 (line in Coconut source)
                    run.tables))  #1001 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1004 (line in Coconut source)
        if TYPE_CHECKING:  #1004 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1004 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1004 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1004 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1004 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1004 (line in Coconut source)
            if TYPE_CHECKING:  #1004 (line in Coconut source)
                assert not run.options.get("expect", True)  #1004 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1004 (line in Coconut source)
                Success(run.passed + 1, {}, f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).", run.discarded))  #1005 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #988 (line in Coconut source)


@_coconut_tco  #1010 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #1010 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result,  #1011 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1013 (line in Coconut source)
        iterate(_coconut_partial(_test_once, _random.Random(args.seed), property(prop)), _Run(options=args._asdict())))), (0)))  #1012 (line in Coconut source)
        .result)  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1010 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1020 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1020 (line in Coconut source)


@_coconut_tco  #1024 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1024 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1027 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1024 (line in Coconut source)


@_coconut_tco  #1031 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1031 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1031 (line in Coconut source)


@_coconut_tco  #1038 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1038 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1041 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1038 (line in Coconut source)


@_coconut_tco  #1045 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1045 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1050 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1051 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1045 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1054 (line in Coconut source)
    result = _check(args, prop)  #1055 (line in Coconut source)
    if not isSuccess(result):  #1056 (line in Coconut source)
        raise AssertionError(result.output)  #1057 (line in Coconut source)
    return ()  #1058 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1054 (line in Coconut source)


@_coconut_tco  #1061 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1061 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1066 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1067 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1061 (line in Coconut source)


chooseInt = choose  #1074 (line in Coconut source)
chooseInteger = choose  #1075 (line in Coconut source)
chooseBoundedIntegral = choose  #1076 (line in Coconut source)


@_coconut_tco  #1079 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1079 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1082 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1083 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1084 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1079 (line in Coconut source)


def chooseAny(tp: T.Any) -> Gen[T.Any]:  #1087 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1091 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1092 (line in Coconut source)
    from prelude.System.Random import random  #1092 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1087 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1096 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_21]) -> Gen[_coconut_typevar_A_21]:  #1096 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1101 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1096 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1105 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1105 (line in Coconut source)

@_coconut_tco  #1105 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_22], func: _coconut.typing.Callable[[_coconut_typevar_A_22], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1105 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1109 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1110 (line in Coconut source)
        return bool(m)  #1110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1110 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(lambda m: T.cast(T.Any, m).x, suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1105 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1113 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1113 (line in Coconut source)


@_coconut_tco  #1117 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1117 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1121 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1117 (line in Coconut source)


@_coconut_tco  #1125 (line in Coconut source)
def applyArbitrary3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any) -> Gen[T.Any]:  #1125 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1128 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1125 (line in Coconut source)


@_coconut_tco  #1132 (line in Coconut source)
def applyArbitrary4(  #1132 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any, d: T.Any  #1133 (line in Coconut source)
    ) -> Gen[T.Any]:  #1134 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1137 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1132 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1141 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_23]]:  #1141 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1145 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1141 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1149 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_24], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #1149 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1151 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1149 (line in Coconut source)


@_coconut_tco  #1154 (line in Coconut source)
def infiniteList(tp: T.Any=int) -> Gen[_coconut.typing.Iterable[T.Any]]:  #1154 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1157 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1154 (line in Coconut source)


@_coconut_tco  #1161 (line in Coconut source)
def orderedList(tp: T.Any=int) -> Gen[T.List[T.Any]]:  #1161 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1164 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1165 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1161 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1169 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1172 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1175 (line in Coconut source)


@_coconut_tco  #1178 (line in Coconut source)
def arbitraryBoundedEnum(tp: T.Any) -> Gen[T.Any]:  #1178 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1181 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1178 (line in Coconut source)


@_coconut_tco  #1185 (line in Coconut source)
def arbitraryBoundedIntegral(tp: T.Any) -> Gen[T.Any]:  #1185 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1189 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1185 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1193 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1193 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1193 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat((fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1197 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1200 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1203 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1209 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1212 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1215 (line in Coconut source)
    return []  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1212 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1219 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1219 (line in Coconut source)

@_coconut_tco  #1219 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_25], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut.typing.Iterable[_coconut_typevar_A_25]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1219 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1223 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1219 (line in Coconut source)


@_coconut_tco  #1227 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1227 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1231 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1227 (line in Coconut source)


@_coconut_tco  #1235 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1235 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1238 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1235 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1242 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1246 (line in Coconut source)
    return (  #1247 (line in Coconut source)
        (list)(  #1250 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1249 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1248 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1242 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1257 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1257 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_26, _coconut_typevar_B_3]):  #1257 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1264 (line in Coconut source)

    def __init__(  #1266 (line in Coconut source)
        self,  #1267 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1268 (line in Coconut source)
        default: T.Any,  #1269 (line in Coconut source)
        result_type: T.Any,  #1270 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None,  #1271 (line in Coconut source)
        ) -> None:  #1272 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1273 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1274 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1275 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1276 (line in Coconut source)


    @classmethod  #1278 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1279 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1281 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1280 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1283 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1284 (line in Coconut source)
        if key not in self._known:  #1285 (line in Coconut source)
            if self._choose is None:  #1286 (line in Coconut source)
                return self._default  #1287 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1288 (line in Coconut source)
        return self._known[key][1]  #1289 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]]:  #1291 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1292 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #1293 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1294 (line in Coconut source)
            lambda: (  #1295 (line in Coconut source)
                self._with(dict(entries), self._default)  #1296 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1297 (line in Coconut source)
            lambda: (  #1299 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1300 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1301 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1302 (line in Coconut source)
            lambda: (self._with(self._known, z) for z in shrink(self._result_type, self._default))))))  #1304 (line in Coconut source)


    def _with(self, known: T.Mapping[str, T.Any], default: T.Any) -> Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]:  #1307 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1307 (line in Coconut source)


    def __show__(self) -> str:  #1309 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(  #1310 (line in Coconut source)
            self._default  #1311 (line in Coconut source)
            ) + "}"  #1312 (line in Coconut source)


    @_coconut_tco  #1314 (line in Coconut source)
    def __repr__(self) -> str:  #1314 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1314 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1314 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1317 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1317 (line in Coconut source)


@_coconut_tco  #1321 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1321 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1325 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1321 (line in Coconut source)


@_coconut_tco  #1329 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1329 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1332 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1329 (line in Coconut source)


@_coconut_tco  #1336 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1336 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1339 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1340 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1336 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1346 (line in Coconut source)
if TYPE_CHECKING:  #1346 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_27'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #1346 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1346 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_27'):  #1346 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1346 (line in Coconut source)
        @_coconut.property  #1346 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_27':  #1346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1346 (line in Coconut source)
else:  #1346 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_27')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #1346 (line in Coconut source)
        __slots__ = ()  #1346 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #1346 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1349 (line in Coconut source)

    __slots__ = ()  #1346 (line in Coconut source)
    _coconut_is_data = True  #1346 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1346 (line in Coconut source)
    def __eq__(self, other):  #1346 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1346 (line in Coconut source)
    def __hash__(self):  #1346 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1346 (line in Coconut source)
    if not TYPE_CHECKING:  #1346 (line in Coconut source)
        getNegative: _coconut_typevar_A_27  #1346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1346 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1346 (line in Coconut source)

    @classmethod  #1351 (line in Coconut source)
    @_coconut_tco  #1352 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1352 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1353 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1355 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, self.getNegative) if y < 0)  #1356 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1356 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1359 (line in Coconut source)
if TYPE_CHECKING:  #1359 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1359 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1359 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_28'):  #1359 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1359 (line in Coconut source)
        @_coconut.property  #1359 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_28':  #1359 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1359 (line in Coconut source)
else:  #1359 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1359 (line in Coconut source)
        __slots__ = ()  #1359 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_28], _coconut.typing.Generic[_coconut_typevar_A_28]):  #1359 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1362 (line in Coconut source)

    __slots__ = ()  #1359 (line in Coconut source)
    _coconut_is_data = True  #1359 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1359 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1359 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1359 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1359 (line in Coconut source)
    def __eq__(self, other):  #1359 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1359 (line in Coconut source)
    def __hash__(self):  #1359 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1359 (line in Coconut source)
    if not TYPE_CHECKING:  #1359 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_28  #1359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1359 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1359 (line in Coconut source)

    @classmethod  #1364 (line in Coconut source)
    @_coconut_tco  #1365 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1365 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1366 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1368 (line in Coconut source)
        return (NonPositive(y) for y in shrink(tp, self.getNonPositive) if y <= 0)  #1369 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1369 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1372 (line in Coconut source)
if TYPE_CHECKING:  #1372 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #1372 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1372 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_29'):  #1372 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1372 (line in Coconut source)
        @_coconut.property  #1372 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_29':  #1372 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1372 (line in Coconut source)
else:  #1372 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #1372 (line in Coconut source)
        __slots__ = ()  #1372 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #1372 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1376 (line in Coconut source)

    __slots__ = ()  #1372 (line in Coconut source)
    _coconut_is_data = True  #1372 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1372 (line in Coconut source)
    def __eq__(self, other):  #1372 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1372 (line in Coconut source)
    def __hash__(self):  #1372 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1372 (line in Coconut source)
    if not TYPE_CHECKING:  #1372 (line in Coconut source)
        getBlind: _coconut_typevar_A_29  #1372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1372 (line in Coconut source)

    @classmethod  #1378 (line in Coconut source)
    @_coconut_tco  #1379 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1379 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1379 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1381 (line in Coconut source)
        return []  #1381 (line in Coconut source)


    def __show__(self) -> str:  #1383 (line in Coconut source)
        return "(*)"  #1383 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1383 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1386 (line in Coconut source)
if TYPE_CHECKING:  #1386 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_30'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #1386 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1386 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_30'):  #1386 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1386 (line in Coconut source)
        @_coconut.property  #1386 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_30':  #1386 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1386 (line in Coconut source)
else:  #1386 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_30')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #1386 (line in Coconut source)
        __slots__ = ()  #1386 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_30], _coconut.typing.Generic[_coconut_typevar_A_30]):  #1386 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1390 (line in Coconut source)

    __slots__ = ()  #1386 (line in Coconut source)
    _coconut_is_data = True  #1386 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1386 (line in Coconut source)
    def __eq__(self, other):  #1386 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1386 (line in Coconut source)
    def __hash__(self):  #1386 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1386 (line in Coconut source)
    if not TYPE_CHECKING:  #1386 (line in Coconut source)
        getFixed: _coconut_typevar_A_30  #1386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1386 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1386 (line in Coconut source)

    @classmethod  #1392 (line in Coconut source)
    @_coconut_tco  #1393 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1393 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1393 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1395 (line in Coconut source)
        return []  #1395 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1395 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1398 (line in Coconut source)
if TYPE_CHECKING:  #1398 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_31]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_31]):  #1398 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1398 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_31]'):  #1398 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1398 (line in Coconut source)
        @_coconut.property  #1398 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_31]':  #1398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1398 (line in Coconut source)
else:  #1398 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_31]')]), _coconut.typing.Generic[_coconut_typevar_A_31]):  #1398 (line in Coconut source)
        __slots__ = ()  #1398 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_31], _coconut.typing.Generic[_coconut_typevar_A_31]):  #1398 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1401 (line in Coconut source)

    __slots__ = ()  #1398 (line in Coconut source)
    _coconut_is_data = True  #1398 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1398 (line in Coconut source)
    def __eq__(self, other):  #1398 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1398 (line in Coconut source)
    def __hash__(self):  #1398 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1398 (line in Coconut source)
    if not TYPE_CHECKING:  #1398 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_31]  #1398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1398 (line in Coconut source)

    @classmethod  #1403 (line in Coconut source)
    @_coconut_tco  #1404 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1404 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(OrderedList, orderedList(tp))  #1404 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1406 (line in Coconut source)
        return (OrderedList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered) if ys == sorted(ys))  #1407 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1407 (line in Coconut source)

SortedList = OrderedList  #1410 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1413 (line in Coconut source)
if TYPE_CHECKING:  #1413 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_32'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #1413 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1413 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_32'):  #1413 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1413 (line in Coconut source)
        @_coconut.property  #1413 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_32':  #1413 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1413 (line in Coconut source)
else:  #1413 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_32')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #1413 (line in Coconut source)
        __slots__ = ()  #1413 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_32], _coconut.typing.Generic[_coconut_typevar_A_32]):  #1413 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1417 (line in Coconut source)

    __slots__ = ()  #1413 (line in Coconut source)
    _coconut_is_data = True  #1413 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1413 (line in Coconut source)
    def __eq__(self, other):  #1413 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1413 (line in Coconut source)
    def __hash__(self):  #1413 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1413 (line in Coconut source)
    if not TYPE_CHECKING:  #1413 (line in Coconut source)
        getLarge: _coconut_typevar_A_32  #1413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1413 (line in Coconut source)

    @classmethod  #1419 (line in Coconut source)
    @_coconut_tco  #1420 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1420 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Large, choose((-(2**63), 2**63 - 1)))  #1420 (line in Coconut source)


    @_coconut_tco  #1422 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1422 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1422 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1422 (line in Coconut source)

_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1425 (line in Coconut source)
if TYPE_CHECKING:  #1425 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_33'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_33]):  #1425 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1425 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_33'):  #1425 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1425 (line in Coconut source)
        @_coconut.property  #1425 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_33':  #1425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1425 (line in Coconut source)
else:  #1425 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_33')]), _coconut.typing.Generic[_coconut_typevar_A_33]):  #1425 (line in Coconut source)
        __slots__ = ()  #1425 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_33], _coconut.typing.Generic[_coconut_typevar_A_33]):  #1425 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1429 (line in Coconut source)

    __slots__ = ()  #1425 (line in Coconut source)
    _coconut_is_data = True  #1425 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1425 (line in Coconut source)
    def __eq__(self, other):  #1425 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1425 (line in Coconut source)
    def __hash__(self):  #1425 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1425 (line in Coconut source)
    if not TYPE_CHECKING:  #1425 (line in Coconut source)
        getSmall: _coconut_typevar_A_33  #1425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1425 (line in Coconut source)

    @classmethod  #1431 (line in Coconut source)
    @_coconut_tco  #1432 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1432 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1432 (line in Coconut source)


    @_coconut_tco  #1434 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1434 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1434 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1434 (line in Coconut source)

_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1437 (line in Coconut source)
if TYPE_CHECKING:  #1437 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_34'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #1437 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1437 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_34'):  #1437 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1437 (line in Coconut source)
        @_coconut.property  #1437 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_34':  #1437 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1437 (line in Coconut source)
else:  #1437 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_34')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #1437 (line in Coconut source)
        __slots__ = ()  #1437 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_34], _coconut.typing.Generic[_coconut_typevar_A_34]):  #1437 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1441 (line in Coconut source)

    __slots__ = ()  #1437 (line in Coconut source)
    _coconut_is_data = True  #1437 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1437 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1437 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1437 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1437 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1437 (line in Coconut source)
    def __eq__(self, other):  #1437 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1437 (line in Coconut source)
    def __hash__(self):  #1437 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1437 (line in Coconut source)
    if not TYPE_CHECKING:  #1437 (line in Coconut source)
        getShrink2: _coconut_typevar_A_34  #1437 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1437 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1437 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1437 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1437 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1437 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1437 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1437 (line in Coconut source)

    @classmethod  #1443 (line in Coconut source)
    @_coconut_tco  #1444 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1444 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1444 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1446 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1447 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1447 (line in Coconut source)

_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1450 (line in Coconut source)
if TYPE_CHECKING:  #1450 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_35]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_35]):  #1450 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1450 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_35]', shown: 'int'):  #1450 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1450 (line in Coconut source)
        @_coconut.property  #1450 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_35]':  #1450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1450 (line in Coconut source)
        @_coconut.property  #1450 (line in Coconut source)
        def shown(self) -> 'int':  #1450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1450 (line in Coconut source)
else:  #1450 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_35]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_35]):  #1450 (line in Coconut source)
        __slots__ = ()  #1450 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_35], _coconut.typing.Generic[_coconut_typevar_A_35]):  #1450 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1454 (line in Coconut source)

    __slots__ = ()  #1450 (line in Coconut source)
    _coconut_is_data = True  #1450 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1450 (line in Coconut source)
    def __eq__(self, other):  #1450 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1450 (line in Coconut source)
    def __hash__(self):  #1450 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1450 (line in Coconut source)
    if not TYPE_CHECKING:  #1450 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35]  #1450 (line in Coconut source)
        shown: int  #1450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1450 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35], shown: int=10):  #1450 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1450 (line in Coconut source)
    if not TYPE_CHECKING:  #1450 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1450 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1450 (line in Coconut source)

    @classmethod  #1456 (line in Coconut source)
    @_coconut_tco  #1457 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1457 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(InfiniteList, infiniteList(tp))  #1457 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1459 (line in Coconut source)
        return []  #1459 (line in Coconut source)


    def __show__(self) -> str:  #1461 (line in Coconut source)
        return show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ..."  #1461 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1461 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1464 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1467 (line in Coconut source)

    __slots__ = ()  #1464 (line in Coconut source)
    _coconut_is_data = True  #1464 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1464 (line in Coconut source)
    def __eq__(self, other):  #1464 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1464 (line in Coconut source)
    def __hash__(self):  #1464 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1464 (line in Coconut source)
    if not TYPE_CHECKING:  #1464 (line in Coconut source)
        getASCIIString: str  #1464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1464 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1464 (line in Coconut source)

    @classmethod  #1469 (line in Coconut source)
    @_coconut_tco  #1470 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1470 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (ASCIIString, 0, False)), listOf(arbitraryASCIIChar))  #1470 (line in Coconut source)


    @_coconut_tco  #1472 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1472 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1472 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1472 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1475 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1478 (line in Coconut source)

    __slots__ = ()  #1475 (line in Coconut source)
    _coconut_is_data = True  #1475 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1475 (line in Coconut source)
    def __eq__(self, other):  #1475 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1475 (line in Coconut source)
    def __hash__(self):  #1475 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1475 (line in Coconut source)
    if not TYPE_CHECKING:  #1475 (line in Coconut source)
        getUnicodeString: str  #1475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1475 (line in Coconut source)

    @classmethod  #1480 (line in Coconut source)
    @_coconut_tco  #1481 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1481 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (UnicodeString, 0, False)), listOf(arbitraryUnicodeChar))  #1481 (line in Coconut source)


    @_coconut_tco  #1483 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1483 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1483 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1483 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1486 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1489 (line in Coconut source)

    __slots__ = ()  #1486 (line in Coconut source)
    _coconut_is_data = True  #1486 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1486 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1486 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1486 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1486 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1486 (line in Coconut source)
    def __eq__(self, other):  #1486 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1486 (line in Coconut source)
    def __hash__(self):  #1486 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1486 (line in Coconut source)
    if not TYPE_CHECKING:  #1486 (line in Coconut source)
        getPrintableString: str  #1486 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1486 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1486 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1486 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1486 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1486 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1486 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1486 (line in Coconut source)

    @classmethod  #1491 (line in Coconut source)
    @_coconut_tco  #1492 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1492 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (PrintableString, 0, False)), listOf(arbitraryPrintableChar))  #1492 (line in Coconut source)


    @_coconut_tco  #1494 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1494 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1494 (line in Coconut source)
            PrintableString,  #1495 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1494 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1494 (line in Coconut source)

def discard() -> T.NoReturn:  #1502 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1506 (line in Coconut source)
    raise Discard()  #1507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1502 (line in Coconut source)


@_coconut_tco  #1510 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1510 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1513 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1510 (line in Coconut source)


@_coconut_tco  #1517 (line in Coconut source)
def forAllShrinkBlind(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1517 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1521 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(args=o.args[1:]), forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1517 (line in Coconut source)


@_coconut_tco  #1525 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1525 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1528 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1525 (line in Coconut source)


@_coconut_tco  #1532 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1532 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1536 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1532 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1540 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1545 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1546 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1540 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1550 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1554 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1550 (line in Coconut source)


idempotentIOProperty = ioProperty  #1558 (line in Coconut source)


@_coconut_tco  #1561 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1561 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1565 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1561 (line in Coconut source)


withNumTests = withMaxSuccess  #1569 (line in Coconut source)


@_coconut_tco  #1572 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1572 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1575 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1572 (line in Coconut source)


@_coconut_tco  #1579 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1579 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1582 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1579 (line in Coconut source)


@_coconut_tco  #1586 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1586 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1589 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1586 (line in Coconut source)


@_coconut_tco  #1593 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1593 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1597 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1593 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1601 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1604 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1601 (line in Coconut source)


@_coconut_tco  #1608 (line in Coconut source)
def _within(microseconds: int, prop: T.Any, late: _Rose, n: int, r: _random.Random) -> _Rose:  #1608 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(late, ident, unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1608 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1612 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1617 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1618 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1612 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1623 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1627 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1623 (line in Coconut source)


@_coconut_tco  #1631 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1631 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1635 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1631 (line in Coconut source)


@_coconut_tco  #1639 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1639 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1643 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1639 (line in Coconut source)


@_coconut_tco  #1647 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1647 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1651 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1647 (line in Coconut source)


@_coconut_tco  #1655 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1655 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {"cover": o.options.get("cover", {}) | wanted}), prop)  #1656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1655 (line in Coconut source)


@_coconut_tco  #1659 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1659 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1664 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1659 (line in Coconut source)


@_coconut_tco  #1668 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1668 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1672 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1668 (line in Coconut source)


@_coconut_tco  #1676 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1676 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1679 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1676 (line in Coconut source)


@_coconut_tco  #1683 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1683 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1688 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1683 (line in Coconut source)


@_coconut_tco  #1692 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1692 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1696 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" /= " if x != y else " == ") + show(y), x != y)  #1697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1692 (line in Coconut source)


@_coconut_tco  #1700 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1700 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1703 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1700 (line in Coconut source)


@_coconut_tco  #1707 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1707 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1710 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1707 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1714 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1718 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1714 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1726 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1727 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1728 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1729 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1735 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1735 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1738 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1735 (line in Coconut source)


@_coconut_tco  #1742 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1742 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1745 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1742 (line in Coconut source)


@_coconut_tco  #1749 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1749 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1752 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1749 (line in Coconut source)


@_coconut_tco  #1756 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1756 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1760 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1756 (line in Coconut source)


if TYPE_CHECKING:  #1764 (line in Coconut source)
    @_coconut_tco  #1764 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1764 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1764 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1764 (line in Coconut source)
else:  #1764 (line in Coconut source)
    @_coconut_tco  #1764 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #1768 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1764 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1764 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1764 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1764 (line in Coconut source)

        if TYPE_CHECKING:  #1764 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1764 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1764 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1764 (line in Coconut source)
        if not _coconut_match_check_4:  #1770 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1770 (line in Coconut source)
            if TYPE_CHECKING:  #1770 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1770 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #1770 (line in Coconut source)
                result = _coconut_sentinel  #1770 (line in Coconut source)
                prop = _coconut_sentinel  #1770 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1770 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #1770 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1770 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, Failure):  #1770 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_45  #1770 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_46  #1770 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1770 (line in Coconut source)
                        _coconut_match_check_4 = True  #1770 (line in Coconut source)
            if _coconut_match_check_4:  #1770 (line in Coconut source)
                result = _coconut_match_set_name_result  #1770 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1770 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #1770 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #1771 (line in Coconut source)

        if not _coconut_match_check_4:  #1773 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1773 (line in Coconut source)
            if TYPE_CHECKING:  #1773 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1773 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #1773 (line in Coconut source)
                prop = _coconut_sentinel  #1773 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1773 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1773 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_47  #1773 (line in Coconut source)
                if not _coconut_match_kwargs:  #1773 (line in Coconut source)
                    _coconut_match_check_4 = True  #1773 (line in Coconut source)
            if _coconut_match_check_4:  #1773 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1773 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #1773 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1764 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args)  #1764 (line in Coconut source)




@_coconut_tco  #1776 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #1776 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #1779 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: [_builtins.print(line) for line in _labelled_examples(args, property(prop))]))  #1780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #1776 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #1783 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #1789 (line in Coconut source)
    _coconut_where_roses_2 = [prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1) for i in range(args.maxSuccess)]  #1790 (line in Coconut source)
    _coconut_where_examples_0 = {name: rose for rose in reversed(_coconut_where_roses_2) if rose.outcome.ok for name in rose.outcome.labels}  #1791 (line in Coconut source)


    return [  #1784 (line in Coconut source)
        f"*** Found example of {name}" + "".join(("\n" + line for line in smallest.outcome.args)) + "\n"  #1785 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #1786 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #1787 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #1783 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #1794 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #1795 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #1796 (line in Coconut source)
        return next(  #1797 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #1798 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #1797 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #1796 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #1794 (line in Coconut source)


@_coconut_tco  #1802 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #1802 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #1806 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #1807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #1802 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #1810 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #1815 (line in Coconut source)
    return [  #1816 (line in Coconut source)
        (name, property(x)) for name, x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #1817 (line in Coconut source)
        if name.startswith("prop_")]  #1818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #1810 (line in Coconut source)


@_coconut_tco  #1822 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1822 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #1827 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, prop) for name, prop in allProperties(module)]))  #1828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #1822 (line in Coconut source)


@_coconut_tco  #1831 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #1831 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #1832 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #1833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #1831 (line in Coconut source)


@_coconut_tco  #1836 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1836 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #1839 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, verbose(prop)) for name, prop in allProperties(module)]))  #1840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #1836 (line in Coconut source)


__all__ = [  #1843 (line in Coconut source)
    "Gen",  #1844 (line in Coconut source)
    "asGen",  #1845 (line in Coconut source)
    "choose",  #1846 (line in Coconut source)
    "elements",  #1847 (line in Coconut source)
    "oneof",  #1848 (line in Coconut source)
    "frequency",  #1849 (line in Coconut source)
    "sized",  #1850 (line in Coconut source)
    "getSize",  #1851 (line in Coconut source)
    "resize",  #1852 (line in Coconut source)
    "scale",  #1853 (line in Coconut source)
    "vectorOf",  #1854 (line in Coconut source)
    "listOf",  #1855 (line in Coconut source)
    "listOf1",  #1856 (line in Coconut source)
    "suchThat",  #1857 (line in Coconut source)
    "suchThatMaybe",  #1858 (line in Coconut source)
    "sublistOf",  #1859 (line in Coconut source)
    "shuffle",  #1860 (line in Coconut source)
    "generate",  #1861 (line in Coconut source)
    "sample_",  #1862 (line in Coconut source)
    "sample",  #1863 (line in Coconut source)
    "arbitrary",  #1864 (line in Coconut source)
    "vector",  #1865 (line in Coconut source)
    "shrinkIntegral",  #1866 (line in Coconut source)
    "shrinkList",  #1867 (line in Coconut source)
    "shrink",  #1868 (line in Coconut source)
    "Positive",  #1869 (line in Coconut source)
    "NonNegative",  #1870 (line in Coconut source)
    "NonZero",  #1871 (line in Coconut source)
    "NonEmptyList",  #1872 (line in Coconut source)
    "Property",  #1873 (line in Coconut source)
    "property",  #1874 (line in Coconut source)
    "forAllShrinkShow",  #1875 (line in Coconut source)
    "forAllShrink",  #1876 (line in Coconut source)
    "forAll",  #1877 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #1878 (line in Coconut source)
    "counterexample",  #1881 (line in Coconut source)
    "label",  #1882 (line in Coconut source)
    "collect",  #1883 (line in Coconut source)
    "classify",  #1884 (line in Coconut source)
    "noShrinking",  #1885 (line in Coconut source)
    "withMaxSuccess",  #1886 (line in Coconut source)
    "once",  #1887 (line in Coconut source)
    "conjoin",  #1888 (line in Coconut source)
    "disjoin",  #1889 (line in Coconut source)
    "Args",  #1890 (line in Coconut source)
    "stdArgs",  #1891 (line in Coconut source)
    "Result",  #1892 (line in Coconut source)
    "Success",  #1893 (line in Coconut source)
    "GaveUp",  #1894 (line in Coconut source)
    "Failure",  #1895 (line in Coconut source)
    "isSuccess",  #1896 (line in Coconut source)
    "quickCheckWithResult",  #1897 (line in Coconut source)
    "quickCheckResult",  #1898 (line in Coconut source)
    "quickCheckWith",  #1899 (line in Coconut source)
    "quickCheck",  #1900 (line in Coconut source)
    "assertProperty",  #1901 (line in Coconut source)
    "chooseInt",  #1902 (line in Coconut source)
    "chooseInteger",  #1903 (line in Coconut source)
    "chooseEnum",  #1904 (line in Coconut source)
    "chooseBoundedIntegral",  #1905 (line in Coconut source)
    "chooseAny",  #1906 (line in Coconut source)
    "growingElements",  #1907 (line in Coconut source)
    "suchThatMap",  #1908 (line in Coconut source)
    "applyArbitrary2",  #1909 (line in Coconut source)
    "applyArbitrary3",  #1910 (line in Coconut source)
    "applyArbitrary4",  #1911 (line in Coconut source)
    "infiniteListOf",  #1912 (line in Coconut source)
    "infiniteList",  #1913 (line in Coconut source)
    "orderedList",  #1914 (line in Coconut source)
    "arbitrarySizedIntegral",  #1915 (line in Coconut source)
    "arbitrarySizedNatural",  #1916 (line in Coconut source)
    "arbitrarySizedFractional",  #1917 (line in Coconut source)
    "arbitraryBoundedEnum",  #1918 (line in Coconut source)
    "arbitraryBoundedIntegral",  #1919 (line in Coconut source)
    "arbitraryUnicodeChar",  #1920 (line in Coconut source)
    "arbitraryASCIIChar",  #1921 (line in Coconut source)
    "arbitraryPrintableChar",  #1922 (line in Coconut source)
    "genericShrink",  #1923 (line in Coconut source)
    "shrinkNothing",  #1924 (line in Coconut source)
    "shrinkMap",  #1925 (line in Coconut source)
    "shrinkMapBy",  #1926 (line in Coconut source)
    "shrinkRealFrac",  #1927 (line in Coconut source)
    "shrinkBoundedEnum",  #1928 (line in Coconut source)
    "Fun",  #1929 (line in Coconut source)
    "applyFun",  #1930 (line in Coconut source)
    "applyFun2",  #1931 (line in Coconut source)
    "applyFun3",  #1932 (line in Coconut source)
    "Negative",  #1933 (line in Coconut source)
    "NonPositive",  #1934 (line in Coconut source)
    "Blind",  #1935 (line in Coconut source)
    "Fixed",  #1936 (line in Coconut source)
    "OrderedList",  #1937 (line in Coconut source)
    "SortedList",  #1938 (line in Coconut source)
    "Large",  #1939 (line in Coconut source)
    "Small",  #1940 (line in Coconut source)
    "Shrink2",  #1941 (line in Coconut source)
    "InfiniteList",  #1942 (line in Coconut source)
    "ASCIIString",  #1943 (line in Coconut source)
    "UnicodeString",  #1944 (line in Coconut source)
    "PrintableString",  #1945 (line in Coconut source)
    "Discard",  #1946 (line in Coconut source)
    "discard",  #1947 (line in Coconut source)
    "forAllShow",  #1948 (line in Coconut source)
    "forAllBlind",  #1949 (line in Coconut source)
    "forAllShrinkBlind",  #1950 (line in Coconut source)
    "shrinking",  #1951 (line in Coconut source)
    "total",  #1952 (line in Coconut source)
    "ioProperty",  #1953 (line in Coconut source)
    "idempotentIOProperty",  #1954 (line in Coconut source)
    "verbose",  #1955 (line in Coconut source)
    "withNumTests",  #1956 (line in Coconut source)
    "withDiscardRatio",  #1957 (line in Coconut source)
    "withMaxSize",  #1958 (line in Coconut source)
    "withMaxShrinks",  #1959 (line in Coconut source)
    "within",  #1960 (line in Coconut source)
    "discardAfter",  #1961 (line in Coconut source)
    "again",  #1962 (line in Coconut source)
    "mapSize",  #1963 (line in Coconut source)
    "whenFail",  #1964 (line in Coconut source)
    "expectFailure",  #1965 (line in Coconut source)
    "tabulate",  #1966 (line in Coconut source)
    "cover",  #1967 (line in Coconut source)
    "coverTable",  #1968 (line in Coconut source)
    "Confidence",  #1969 (line in Coconut source)
    "stdConfidence",  #1970 (line in Coconut source)
    "checkCoverage",  #1971 (line in Coconut source)
    "checkCoverageWith",  #1972 (line in Coconut source)
    "notEqual",  #1973 (line in Coconut source)
    "bothProperties",  #1974 (line in Coconut source)
    "eitherProperty",  #1975 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #1976 (line in Coconut source)
    "NoExpectedFailure",  #1981 (line in Coconut source)
    "recheck",  #1982 (line in Coconut source)
    "verboseCheck",  #1983 (line in Coconut source)
    "verboseCheckWith",  #1984 (line in Coconut source)
    "verboseCheckResult",  #1985 (line in Coconut source)
    "verboseCheckWithResult",  #1986 (line in Coconut source)
    "labelledExamples",  #1987 (line in Coconut source)
    "labelledExamplesWith",  #1988 (line in Coconut source)
    "quickCheckAll",  #1989 (line in Coconut source)
    "verboseCheckAll",  #1990 (line in Coconut source)
    "allProperties"]  #1991 (line in Coconut source)
