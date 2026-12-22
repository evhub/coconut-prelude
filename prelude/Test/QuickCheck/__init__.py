#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d66e431

# Compiled with Coconut version 3.4.0-post_dev14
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
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from prelude.System.Timeout import timeout as _timeout  #42 (line in Coconut source)


# Generators:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.Tuple['_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
        __match_args__ = ('run',)  #48 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'):  #48 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class Gen(_coconut_data_fields_Gen[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #52 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('run',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        run: _coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    @staticmethod  #53 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #54 (line in Coconut source)
        return Gen(const(x))  #54 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Gen:  #56 (line in Coconut source)
        return Gen(lambda n, r: func(self.run(n, r)))  #57 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Gen[_coconut_typevar_B_0]]) -> Gen[_coconut_typevar_B_0]:  #59 (line in Coconut source)
        return Gen(lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #60 (line in Coconut source)


    def __repr__(self) -> str:  #62 (line in Coconut source)
        return "<Gen>"  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #62 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def asGen(g: Gen[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #65 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, Gen.__pure__(None))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #65 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #73 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #77 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #79 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #73 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #78 (line in Coconut source)

def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #82 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #85 (line in Coconut source)
    return Gen(lambda _, r: r.choice(xs))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #82 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #89 (line in Coconut source)

def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #89 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #92 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choice(gens)).run(n, r))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #89 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #96 (line in Coconut source)

def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #96 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #100 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #96 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #104 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #107 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #108 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #104 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #115 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #115 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #118 (line in Coconut source)
    return Gen(lambda _, r: g.run(n, r))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #115 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #122 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #122 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #125 (line in Coconut source)
    return Gen(lambda n, r: g.run(func(n), r))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #122 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #129 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #129 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #132 (line in Coconut source)
    return Gen(lambda n, r: [g.run(n, r) for _ in range(k)])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #129 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #136 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #136 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #140 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #136 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #144 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #144 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #148 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #144 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #152 (line in Coconut source)
    return ((next)((filter)(pred, (fmap)(lambda k: g.run(k, r), iterate(lambda k: k + 1, n)))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #152 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #161 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #161 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #165 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #161 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #169 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #169 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #173 (line in Coconut source)
    return Gen(lambda n, r: ((_coconut_complex_partial(next, {1: nothing}, 2, ()))((fmap)(Just, (filter)(pred, (fmap)(lambda k: g.run(k, r), range(n, 2 * n + 20)))))))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #169 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #183 (line in Coconut source)

def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #183 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #186 (line in Coconut source)
    return Gen(lambda _, r: [x for x in xs if r.random() < 0.5])  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #183 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #190 (line in Coconut source)

def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #190 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #193 (line in Coconut source)
    return Gen(lambda _, r: r.sample(list(xs), len(xs)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #190 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def generate(g: Gen[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #197 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #197 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def sample_(g: Gen[_coconut_typevar_A_16]) -> IO[T.List[_coconut_typevar_A_16]]:  #205 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #205 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #213 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #213 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def sample(g: Gen[T.Any]) -> IO[Unit]:  #217 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #222 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #217 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #231 (line in Coconut source)
    if r.random() < 0.9:  #232 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #232 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #231 (line in Coconut source)


def _mentions(tp: T.Any, owner: T.Any) -> bool:  #235 (line in Coconut source)
    """Whether a field of type tp can hold an owner."""  #236 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #238 (line in Coconut source)


    return _coconut_where_origin_0 is owner or _builtins.any(((_mentions)(arg, owner) for arg in _coconut_where_args_0))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #235 (line in Coconut source)


def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #241 (line in Coconut source)
    """A cls, which is owner or a variant of it, halving the size for the fields that are (or contain) owners."""  #242 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #244 (line in Coconut source)


    return Gen(lambda n, r: cls(*(arbitrary(tp).run(n // 2 if (_mentions)(tp, owner) else n, r) for tp in _coconut_where_types_0)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #241 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #247 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #248 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #250 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #251 (line in Coconut source)
    _coconut_where_simple_0 = [gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0) if not _builtins.any(((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #252 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #247 (line in Coconut source)


def arbitrary(tp: T.Any=int) -> Gen[T.Any]:  #258 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #265 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #267 (line in Coconut source)


    return _arbitrary_as(_coconut_where_origin_1, _coconut_where_args_1, tp)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #258 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #270 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #270 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #271 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #270 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #270 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #270 (line in Coconut source)
        if not _coconut_match_check_0:  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #273 (line in Coconut source)
                origin = _coconut_sentinel  #273 (line in Coconut source)
                args = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #273 (line in Coconut source)
                args = _coconut_match_set_name_args  #273 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #273 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #273 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_0 = False  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #274 (line in Coconut source)
                origin = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #274 (line in Coconut source)
                if origin is T.Any or origin is int:  #274 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #274 (line in Coconut source)
                else:  #274 (line in Coconut source)
                    _coconut_match_check_0 = False  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
            if _coconut_match_args_len == 3:  #275 (line in Coconut source)
                if _coconut_match_args[0] == float:  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)

                return Gen(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
            if _coconut_match_args_len == 3:  #276 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
            if _coconut_match_args_len == 3:  #277 (line in Coconut source)
                if _coconut_match_args[0] == str:  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)

                return Gen(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #278 (line in Coconut source)
                origin = _coconut_sentinel  #278 (line in Coconut source)
                tp = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #278 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #278 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #278 (line in Coconut source)
                if origin is type(None) or tp is None:  #278 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #278 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_0 = False  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #279 (line in Coconut source)
                args = _coconut_sentinel  #279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #279 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                args = _coconut_match_set_name_args  #279 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #279 (line in Coconut source)


        if not _coconut_match_check_0:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #281 (line in Coconut source)
                elem_tp = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 3:  #281 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #281 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #281 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #281 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_1[0]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #281 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #281 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #281 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #282 (line in Coconut source)
                args = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #282 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                args = _coconut_match_set_name_args  #282 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #282 (line in Coconut source)

        if not _coconut_match_check_0:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #283 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #283 (line in Coconut source)
                origin = _coconut_sentinel  #283 (line in Coconut source)
                args = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #283 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_0 = True  #283 (line in Coconut source)
            if _coconut_match_check_0:  #283 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #283 (line in Coconut source)
                args = _coconut_match_set_name_args  #283 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #283 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(arbitrary(args[0] if args else int))  #283 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut_match_check_0 = False  #283 (line in Coconut source)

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
                if origin in (frozenset, set, _abc.Set):  #286 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin if origin in (frozenset, set) else frozenset, listOf(arbitrary(args[0] if args else int)))  #286 (line in Coconut source)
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
                if origin in (dict, _abc.Mapping):  #289 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  #289 (line in Coconut source)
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
                if origin is Maybe or origin is Just:  #292 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)([(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #292 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    _coconut_match_check_0 = False  #292 (line in Coconut source)

        if not _coconut_match_check_0:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #295 (line in Coconut source)
                args = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #295 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                args = _coconut_match_set_name_args  #295 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([(fmap)(Left, arbitrary(args[0] if args else int)), (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #295 (line in Coconut source)

        if not _coconut_match_check_0:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #301 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #301 (line in Coconut source)
                args = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #301 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_match_check_0:  #301 (line in Coconut source)
                args = _coconut_match_set_name_args  #301 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #301 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #302 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #302 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #302 (line in Coconut source)
                origin = _coconut_sentinel  #302 (line in Coconut source)
                args = _coconut_sentinel  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #302 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_match_check_0:  #302 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #302 (line in Coconut source)
                args = _coconut_match_set_name_args  #302 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #302 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #302 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    _coconut_match_check_0 = False  #302 (line in Coconut source)

        if not _coconut_match_check_0:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #303 (line in Coconut source)
                origin = _coconut_sentinel  #303 (line in Coconut source)
                args = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_0 = True  #303 (line in Coconut source)
            if _coconut_match_check_0:  #303 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #303 (line in Coconut source)
                args = _coconut_match_set_name_args  #303 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #303 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_0 = False  #303 (line in Coconut source)

        if not _coconut_match_check_0:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #304 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #304 (line in Coconut source)
                tp = _coconut_sentinel  #304 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #304 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_0 = True  #304 (line in Coconut source)
            if _coconut_match_check_0:  #304 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #304 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #305 (line in Coconut source)



        if _coconut_match_check_0 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args)  #270 (line in Coconut source)




@_coconut_tco  #308 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen[T.List[T.Any]]:  #308 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #308 (line in Coconut source)


def _quot2(i: int) -> int:  #315 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #315 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #319 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #323 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #319 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #327 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)), lambda: (x / 2**k for k in range(1, 8))))))  #329 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #327 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #336 (line in Coconut source)
    if (isinstance)(xs, str):  #337 (line in Coconut source)
        return y  #337 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #336 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #340 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #345 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #347 (line in Coconut source)
    _coconut_where_removals_0 = (xs[:i] + xs[i + k:] for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0)) for i in range(0, _coconut_where_n_0 - k + 1, k))  #348 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (xs[:i] + _single(xs, y) + xs[i + 1:] for i, x in enumerate(xs) for y in shrink_elem(x))  #353 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #340 (line in Coconut source)


def _shrink_tuple(shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]) -> T.Iterator[T.Any]:  #360 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #360 (line in Coconut source)


def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #366 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #370 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #372 (line in Coconut source)


    return _shrink_as(_coconut_where_origin_2, _coconut_where_args_2, x)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #366 (line in Coconut source)


if TYPE_CHECKING:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #375 (line in Coconut source)
        """shrink, given tp's origin and args."""  #375 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #376 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)
        """shrink, given tp's origin and args."""  #375 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

        if TYPE_CHECKING:  #375 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #375 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #375 (line in Coconut source)
        if not _coconut_match_check_1:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
                args = _coconut_sentinel  #378 (line in Coconut source)
                x = _coconut_sentinel  #378 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #378 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #378 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #378 (line in Coconut source)
                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                    _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                args = _coconut_match_set_name_args  #378 (line in Coconut source)
                x = _coconut_match_set_name_x  #378 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #378 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #378 (line in Coconut source)
                else:  #378 (line in Coconut source)
                    _coconut_match_check_1 = False  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #379 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #379 (line in Coconut source)
                x = _coconut_sentinel  #379 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #379 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #379 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                        _coconut_match_check_1 = True  #379 (line in Coconut source)
            if _coconut_match_check_1:  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  #379 (line in Coconut source)

                return [False,] if x else []  #379 (line in Coconut source)

        if not _coconut_match_check_1:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #380 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #380 (line in Coconut source)
                origin = _coconut_sentinel  #380 (line in Coconut source)
                x = _coconut_sentinel  #380 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #380 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_1 = True  #380 (line in Coconut source)
            if _coconut_match_check_1:  #380 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #380 (line in Coconut source)
                x = _coconut_match_set_name_x  #380 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #380 (line in Coconut source)

                    if (isinstance)(x, bool):  #380 (line in Coconut source)
                        return []  #380 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #380 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    _coconut_match_check_1 = False  #380 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #383 (line in Coconut source)
                x = _coconut_sentinel  #383 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                if _coconut_match_args[0] == float:  #383 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #383 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                x = _coconut_match_set_name_x  #383 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #383 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                x = _coconut_sentinel  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                if _coconut_match_args[0] == str:  #384 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #384 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #384 (line in Coconut source)
                    if not _coconut_match_kwargs:  #384 (line in Coconut source)
                        _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                x = _coconut_match_set_name_x  #384 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #385 (line in Coconut source)
                args = _coconut_sentinel  #385 (line in Coconut source)
                x = _coconut_sentinel  #385 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #385 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #385 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #385 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_9  #385 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_1 = True  #385 (line in Coconut source)
            if _coconut_match_check_1:  #385 (line in Coconut source)
                args = _coconut_match_set_name_args  #385 (line in Coconut source)
                x = _coconut_match_set_name_x  #385 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #385 (line in Coconut source)


        if not _coconut_match_check_1:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #387 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #387 (line in Coconut source)
                elem_tp = _coconut_sentinel  #387 (line in Coconut source)
                x = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #387 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #387 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #387 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut_match_temp_11[1] == Ellipsis):  #387 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_11[0]  #387 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_1 = True  #387 (line in Coconut source)
            if _coconut_match_check_1:  #387 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #387 (line in Coconut source)
                x = _coconut_match_set_name_x  #387 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #387 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #387 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #387 (line in Coconut source)

        if not _coconut_match_check_1:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #388 (line in Coconut source)
                args = _coconut_sentinel  #388 (line in Coconut source)
                x = _coconut_sentinel  #388 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #388 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #388 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #388 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_13  #388 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_1 = True  #388 (line in Coconut source)
            if _coconut_match_check_1:  #388 (line in Coconut source)
                args = _coconut_match_set_name_args  #388 (line in Coconut source)
                x = _coconut_match_set_name_x  #388 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #388 (line in Coconut source)

        if not _coconut_match_check_1:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #389 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #389 (line in Coconut source)
                origin = _coconut_sentinel  #389 (line in Coconut source)
                args = _coconut_sentinel  #389 (line in Coconut source)
                x = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #389 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #389 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #389 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #389 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #389 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #389 (line in Coconut source)
                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                    _coconut_match_check_1 = True  #389 (line in Coconut source)
            if _coconut_match_check_1:  #389 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #389 (line in Coconut source)
                args = _coconut_match_set_name_args  #389 (line in Coconut source)
                x = _coconut_match_set_name_x  #389 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #389 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, args[0] if args else int), x)  #389 (line in Coconut source)
                else:  #389 (line in Coconut source)
                    _coconut_match_check_1 = False  #389 (line in Coconut source)

        if not _coconut_match_check_1:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #392 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #392 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #392 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #392 (line in Coconut source)
                origin = _coconut_sentinel  #392 (line in Coconut source)
                args = _coconut_sentinel  #392 (line in Coconut source)
                x = _coconut_sentinel  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #392 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #392 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #392 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #392 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #392 (line in Coconut source)
                args = _coconut_match_set_name_args  #392 (line in Coconut source)
                x = _coconut_match_set_name_x  #392 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #392 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #392 (line in Coconut source)
                else:  #392 (line in Coconut source)
                    _coconut_match_check_1 = False  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #395 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #395 (line in Coconut source)
                origin = _coconut_sentinel  #395 (line in Coconut source)
                args = _coconut_sentinel  #395 (line in Coconut source)
                x = _coconut_sentinel  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #395 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #395 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #395 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_21  #395 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_22  #395 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_1 = True  #395 (line in Coconut source)
            if _coconut_match_check_1:  #395 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #395 (line in Coconut source)
                args = _coconut_match_set_name_args  #395 (line in Coconut source)
                x = _coconut_match_set_name_x  #395 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #395 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #395 (line in Coconut source)
                else:  #395 (line in Coconut source)
                    _coconut_match_check_1 = False  #395 (line in Coconut source)

        if not _coconut_match_check_1:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #398 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #398 (line in Coconut source)
                origin = _coconut_sentinel  #398 (line in Coconut source)
                args = _coconut_sentinel  #398 (line in Coconut source)
                y = _coconut_sentinel  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #398 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just):  #398 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  #398 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_1 = True  #398 (line in Coconut source)
            if _coconut_match_check_1:  #398 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #398 (line in Coconut source)
                args = _coconut_match_set_name_args  #398 (line in Coconut source)
                y = _coconut_match_set_name_y  #398 (line in Coconut source)
                if origin is Maybe or origin is Just:  #398 (line in Coconut source)

                    return [nothing,] + [Just(z) for z in shrink(args[0] if args else int, y)]  #398 (line in Coconut source)
                else:  #398 (line in Coconut source)
                    _coconut_match_check_1 = False  #398 (line in Coconut source)

        if not _coconut_match_check_1:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #401 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #401 (line in Coconut source)
                args = _coconut_sentinel  #401 (line in Coconut source)
                l = _coconut_sentinel  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #401 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #401 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2]  #401 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Left):  #401 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  #401 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #401 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_27[0]  #401 (line in Coconut source)
                            if not _coconut_match_kwargs:  #401 (line in Coconut source)
                                _coconut_match_check_1 = True  #401 (line in Coconut source)
            if _coconut_match_check_1:  #401 (line in Coconut source)
                args = _coconut_match_set_name_args  #401 (line in Coconut source)
                l = _coconut_match_set_name_l  #401 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #401 (line in Coconut source)

        if not _coconut_match_check_1:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #402 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #402 (line in Coconut source)
                args = _coconut_sentinel  #402 (line in Coconut source)
                r = _coconut_sentinel  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #402 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #402 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2]  #402 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Right):  #402 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Right, 'Right', 1)  #402 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #402 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_29[0]  #402 (line in Coconut source)
                            if not _coconut_match_kwargs:  #402 (line in Coconut source)
                                _coconut_match_check_1 = True  #402 (line in Coconut source)
            if _coconut_match_check_1:  #402 (line in Coconut source)
                args = _coconut_match_set_name_args  #402 (line in Coconut source)
                r = _coconut_match_set_name_r  #402 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #402 (line in Coconut source)

        if not _coconut_match_check_1:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #403 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #403 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #403 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #403 (line in Coconut source)
                origin = _coconut_sentinel  #403 (line in Coconut source)
                args = _coconut_sentinel  #403 (line in Coconut source)
                x = _coconut_sentinel  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #403 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #403 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #403 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_30  #403 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_31  #403 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_1 = True  #403 (line in Coconut source)
            if _coconut_match_check_1:  #403 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #403 (line in Coconut source)
                args = _coconut_match_set_name_args  #403 (line in Coconut source)
                x = _coconut_match_set_name_x  #403 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #403 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #407 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #408 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin), lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #403 (line in Coconut source)

                else:  #403 (line in Coconut source)
                    _coconut_match_check_1 = False  #403 (line in Coconut source)

        if not _coconut_match_check_1:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #409 (line in Coconut source)
            if _coconut_match_args_len == 3:  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_1 = True  #409 (line in Coconut source)
            if _coconut_match_check_1:  #409 (line in Coconut source)

                return []  #409 (line in Coconut source)



        if _coconut_match_check_1 is False:  #375 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args)  #375 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #412 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #413 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #412 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #419 (line in Coconut source)
if TYPE_CHECKING:  #419 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_17'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_17]):  #419 (line in Coconut source)
        __match_args__ = ('getPositive',)  #419 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_17'):  #419 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #419 (line in Coconut source)
        @_coconut.property  #419 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_17':  #419 (line in Coconut source)
            raise _coconut.NotImplementedError()  #419 (line in Coconut source)
else:  #419 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_17')]), _coconut.typing.Generic[_coconut_typevar_A_17]):  #419 (line in Coconut source)
        __slots__ = ()  #419 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_17], _coconut.typing.Generic[_coconut_typevar_A_17]):  #419 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #423 (line in Coconut source)

    __slots__ = ()  #419 (line in Coconut source)
    _coconut_is_data = True  #419 (line in Coconut source)
    __match_args__ = ('getPositive',)  #419 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #419 (line in Coconut source)
    def __eq__(self, other):  #419 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #419 (line in Coconut source)
    def __hash__(self):  #419 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #419 (line in Coconut source)
    if not TYPE_CHECKING:  #419 (line in Coconut source)
        getPositive: _coconut_typevar_A_17  #419 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #419 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #419 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #419 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #419 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #419 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #419 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #419 (line in Coconut source)

    @classmethod  #425 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #426 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #427 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #429 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #430 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #430 (line in Coconut source)

_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #433 (line in Coconut source)
if TYPE_CHECKING:  #433 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_18'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #433 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #433 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_18'):  #433 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #433 (line in Coconut source)
        @_coconut.property  #433 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_18':  #433 (line in Coconut source)
            raise _coconut.NotImplementedError()  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_18')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #433 (line in Coconut source)
        __slots__ = ()  #433 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #433 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #436 (line in Coconut source)

    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_18  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)

    @classmethod  #438 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #439 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #440 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #442 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #443 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #443 (line in Coconut source)

_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #446 (line in Coconut source)
if TYPE_CHECKING:  #446 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #446 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #446 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_19'):  #446 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #446 (line in Coconut source)
        @_coconut.property  #446 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_19':  #446 (line in Coconut source)
            raise _coconut.NotImplementedError()  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #446 (line in Coconut source)
        __slots__ = ()  #446 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #446 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #449 (line in Coconut source)

    __slots__ = ()  #446 (line in Coconut source)
    _coconut_is_data = True  #446 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #446 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #446 (line in Coconut source)
    def __eq__(self, other):  #446 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #446 (line in Coconut source)
    def __hash__(self):  #446 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #446 (line in Coconut source)
    if not TYPE_CHECKING:  #446 (line in Coconut source)
        getNonZero: _coconut_typevar_A_19  #446 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #446 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #446 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #446 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #446 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #446 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #446 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #446 (line in Coconut source)

    @classmethod  #451 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #452 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #453 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #455 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #456 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #456 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #459 (line in Coconut source)
if TYPE_CHECKING:  #459 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #459 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #459 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_20]'):  #459 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #459 (line in Coconut source)
        @_coconut.property  #459 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_20]':  #459 (line in Coconut source)
            raise _coconut.NotImplementedError()  #459 (line in Coconut source)
else:  #459 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #459 (line in Coconut source)
        __slots__ = ()  #459 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #459 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #463 (line in Coconut source)

    __slots__ = ()  #459 (line in Coconut source)
    _coconut_is_data = True  #459 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #459 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #459 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #459 (line in Coconut source)
    def __eq__(self, other):  #459 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #459 (line in Coconut source)
    def __hash__(self):  #459 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #459 (line in Coconut source)
    if not TYPE_CHECKING:  #459 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_20]  #459 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #459 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #459 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #459 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #459 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #459 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #459 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #459 (line in Coconut source)

    @classmethod  #465 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #466 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #467 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #469 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #470 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #470 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #476 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #490 (line in Coconut source)


    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #476 (line in Coconut source)
        args: T.Tuple[str, ...]  #476 (line in Coconut source)
        labels: T.Tuple[str, ...]  #476 (line in Coconut source)
        messages: T.Tuple[str, ...]  #476 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #476 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #476 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #476 (line in Coconut source)
        options: T.Dict[str, T.Any]  #476 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)
    def __new__(cls, ok: _coconut.typing.Optional[bool], args: T.Tuple[str, ...]=(), labels: T.Tuple[str, ...]=(), messages: T.Tuple[str, ...]=(), error: _coconut.typing.Optional[BaseException]=None, reason: _coconut.typing.Optional[str]=None, tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(), options: T.Dict[str, T.Any]={}, on_failure: T.Tuple[IO[T.Any], ...]=()):  #476 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #476 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #476 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #476 (line in Coconut source)

class Discard(Exception):  #493 (line in Coconut source)
    """What discard raises."""  #494 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #497 (line in Coconut source)
    __slots__ = ()  #497 (line in Coconut source)
    _coconut_is_data = True  #497 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #497 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #497 (line in Coconut source)
    def __eq__(self, other):  #497 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #497 (line in Coconut source)
    def __hash__(self):  #497 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #497 (line in Coconut source)
    if not TYPE_CHECKING:  #497 (line in Coconut source)
        outcome: _Outcome  #497 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #497 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #497 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #497 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #497 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #497 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #497 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #497 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #497 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #497 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #497 (line in Coconut source)
    if not TYPE_CHECKING:  #497 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #497 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #497 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #497 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #500 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #504 (line in Coconut source)
    __slots__ = ()  #500 (line in Coconut source)
    _coconut_is_data = True  #500 (line in Coconut source)
    __match_args__ = ('rose',)  #500 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #500 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #500 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #500 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #500 (line in Coconut source)
    def __eq__(self, other):  #500 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #500 (line in Coconut source)
    def __hash__(self):  #500 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #500 (line in Coconut source)
    if not TYPE_CHECKING:  #500 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #500 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #500 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #500 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #500 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #500 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #500 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #500 (line in Coconut source)

    def __repr__(self) -> str:  #505 (line in Coconut source)
        return "<Property>"  #505 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #505 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #508 (line in Coconut source)
    return _Rose(_Outcome(ok))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #508 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #512 (line in Coconut source)
    try:  #513 (line in Coconut source)
        result = func()  #514 (line in Coconut source)
    except Discard:  #515 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #516 (line in Coconut source)
    except Exception as err:  #517 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #518 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #512 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #522 (line in Coconut source)
    import inspect  #523 (line in Coconut source)
    hints = T.get_type_hints(func)  #524 (line in Coconut source)
    return [hints.get(p.name, T.Any) for p in inspect.signature(func).parameters.values() if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #522 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _function_property(func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()) -> Property:  #532 (line in Coconut source)
    if not types:  #535 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #535 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(arbitrary(types[0]), _coconut_partial(shrink, types[0]), lambda x: _function_property(func, types[1:], args + (x,)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #532 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def property(prop: T.Any) -> Property:  #542 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #549 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #550 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #551 (line in Coconut source)
    if TYPE_CHECKING:  #551 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #551 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #551 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #551 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #551 (line in Coconut source)
            _coconut_case_match_check_0 = True  #551 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #551 (line in Coconut source)
        return prop  #552 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #553 (line in Coconut source)
        if TYPE_CHECKING:  #553 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #553 (line in Coconut source)
        _coconut_case_match_check_0 = True  #553 (line in Coconut source)
        if _coconut_case_match_check_0:  #553 (line in Coconut source)
            _coconut_case_match_check_0 = False  #553 (line in Coconut source)
            if not _coconut_case_match_check_0:  #553 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #553 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #553 (line in Coconut source)

            if not _coconut_case_match_check_0:  #553 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #553 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #553 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #553 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #554 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #555 (line in Coconut source)
        if TYPE_CHECKING:  #555 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #555 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #555 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  #555 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #555 (line in Coconut source)
                _coconut_case_match_check_0 = True  #555 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #555 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #556 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #557 (line in Coconut source)
        if TYPE_CHECKING:  #557 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #557 (line in Coconut source)
        _coconut_case_match_check_0 = True  #557 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #557 (line in Coconut source)
            _coconut_case_match_check_0 = False  #557 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                assert type(prop) is tuple and not prop  #557 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #558 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #559 (line in Coconut source)
        if TYPE_CHECKING:  #559 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #559 (line in Coconut source)
        _coconut_case_match_check_0 = True  #559 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #559 (line in Coconut source)
            _coconut_case_match_check_0 = False  #559 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                assert callable(prop)  #559 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #560 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #550 (line in Coconut source)
        if TYPE_CHECKING:  #550 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #550 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, IO):  #550 (line in Coconut source)
                _coconut.match_already_handled()  #550 (line in Coconut source)
            else:  #550 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #550 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #550 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #542 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #564 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #564 (line in Coconut source)


def _rose_for(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, seed: int, x: T.Any,) -> _Rose:  #568 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #576 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #578 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda _coconut_where_rose_0: _with_arg(show_arg(x), _coconut_where_rose_0), _coconut_where_rose_0)  #580 (line in Coconut source)


    return _coconut_where_tagged_0._replace(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #568 (line in Coconut source)


def _for_all_rose(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, r: _random.Random) -> _Rose:  #583 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #592 (line in Coconut source)


    return _rose_for(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #583 (line in Coconut source)


def forAllShrinkShow(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #595 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #603 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #595 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def forAllShrink(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #607 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #607 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #616 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #616 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #624 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #624 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #628 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #628 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #632 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #632 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #636 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #636 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #640 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #644 (line in Coconut source)
    if cond:  #645 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #645 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #645 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #640 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #651 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #656 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #651 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #662 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #662 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #670 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #670 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #678 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #678 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #686 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #686 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #693 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #696 (line in Coconut source)
    if cond:  #697 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #697 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #693 (line in Coconut source)


@_coconut_tco  #700 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #700 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #700 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #707 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #707 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def once(prop: T.Any) -> Property:  #714 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #714 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #721 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #728 (line in Coconut source)


    return (_Rose(_Outcome(None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True, labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)), tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)), options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #721 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #731 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #735 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #731 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #739 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #741 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #739 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #744 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #748 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #749 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #744 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #755 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #768 (line in Coconut source)


    __slots__ = ()  #755 (line in Coconut source)
    _coconut_is_data = True  #755 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #755 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #755 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #755 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #755 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #755 (line in Coconut source)
    def __eq__(self, other):  #755 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #755 (line in Coconut source)
    def __hash__(self):  #755 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #755 (line in Coconut source)
    if not TYPE_CHECKING:  #755 (line in Coconut source)
        maxSuccess: int  #755 (line in Coconut source)
        maxDiscardRatio: int  #755 (line in Coconut source)
        maxSize: int  #755 (line in Coconut source)
        maxShrinks: int  #755 (line in Coconut source)
        chatty: bool  #755 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #755 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #755 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #755 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #755 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #755 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #755 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #755 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #755 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #755 (line in Coconut source)
    def __new__(cls, maxSuccess: int=100, maxDiscardRatio: int=10, maxSize: int=100, maxShrinks: int=1000, chatty: bool=True, seed: _coconut.typing.Optional[int]=None, replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #755 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #755 (line in Coconut source)
    if not TYPE_CHECKING:  #755 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #755 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #755 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #755 (line in Coconut source)

stdArgs = Args()  #771 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #774 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #777 (line in Coconut source)
    __slots__ = ()  #774 (line in Coconut source)
    if TYPE_CHECKING:  #774 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #774 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #774 (line in Coconut source)
    else:  #774 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #774 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #774 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #778 (line in Coconut source)
    __slots__ = ()  #778 (line in Coconut source)
    _coconut_is_data = True  #778 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #778 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #778 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #778 (line in Coconut source)
    def __eq__(self, other):  #778 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #778 (line in Coconut source)
    def __hash__(self):  #778 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #778 (line in Coconut source)
    if not TYPE_CHECKING:  #778 (line in Coconut source)
        numTests: int  #778 (line in Coconut source)
        labels: T.Dict[str, int]  #778 (line in Coconut source)
        output: str  #778 (line in Coconut source)
        numDiscarded: int  #778 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #778 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #778 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #778 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #778 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #778 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #778 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #778 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #778 (line in Coconut source)
    def __new__(cls, numTests: int, labels: T.Dict[str, int], output: str, numDiscarded: int=0, tables: T.Dict[str, T.Dict[str, int]]={}):  #778 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #778 (line in Coconut source)
    if not TYPE_CHECKING:  #778 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #778 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #778 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #778 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #785 (line in Coconut source)
    __slots__ = ()  #785 (line in Coconut source)
    _coconut_is_data = True  #785 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #785 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #785 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #785 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #785 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #785 (line in Coconut source)
    def __eq__(self, other):  #785 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #785 (line in Coconut source)
    def __hash__(self):  #785 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #785 (line in Coconut source)
    if not TYPE_CHECKING:  #785 (line in Coconut source)
        numTests: int  #785 (line in Coconut source)
        numDiscarded: int  #785 (line in Coconut source)
        output: str  #785 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #785 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #785 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #785 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #785 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #785 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #785 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #785 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #785 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #786 (line in Coconut source)
    __slots__ = ()  #786 (line in Coconut source)
    _coconut_is_data = True  #786 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #786 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #786 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #786 (line in Coconut source)
    def __eq__(self, other):  #786 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #786 (line in Coconut source)
    def __hash__(self):  #786 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #786 (line in Coconut source)
    if not TYPE_CHECKING:  #786 (line in Coconut source)
        numTests: int  #786 (line in Coconut source)
        numShrinks: int  #786 (line in Coconut source)
        failingTestCase: T.List[str]  #786 (line in Coconut source)
        reason: str  #786 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #786 (line in Coconut source)
        output: str  #786 (line in Coconut source)
        usedSeed: int  #786 (line in Coconut source)
        usedSize: int  #786 (line in Coconut source)
        numDiscarded: int  #786 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #786 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #786 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #786 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #786 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #786 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #786 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #786 (line in Coconut source)
    def __new__(cls, numTests: int, numShrinks: int, failingTestCase: T.List[str], reason: str, theException: _coconut.typing.Optional[BaseException], output: str, usedSeed: int=0, usedSize: int=0, numDiscarded: int=0):  #786 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #786 (line in Coconut source)
    if not TYPE_CHECKING:  #786 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #786 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #786 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #786 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #797 (line in Coconut source)
    __slots__ = ()  #797 (line in Coconut source)
    _coconut_is_data = True  #797 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #797 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #797 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #797 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #797 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #797 (line in Coconut source)
    def __eq__(self, other):  #797 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #797 (line in Coconut source)
    def __hash__(self):  #797 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #797 (line in Coconut source)
    if not TYPE_CHECKING:  #797 (line in Coconut source)
        numTests: int  #797 (line in Coconut source)
        output: str  #797 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #797 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #797 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #797 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #797 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #797 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #797 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #797 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #797 (line in Coconut source)


if TYPE_CHECKING:  #774 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #774 (line in Coconut source)
else:  #774 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #774 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #774 (line in Coconut source)
    Result = _coconut_union_Result  #774 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #800 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #803 (line in Coconut source)
    return (isinstance)(result, Success)  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #800 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #807 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #807 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #811 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #813 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #811 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #816 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #816 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #820 (line in Coconut source)
    return "{_coconut_format_0:.4g}%".format(_coconut_format_0=(100 * k / max(n, 1)))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #820 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #823 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #823 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #827 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in _by_frequency(labels)))  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #827 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #831 (line in Coconut source)
    return "".join(("\n\n{_coconut_format_0} ({_coconut_format_1} in total):".format(_coconut_format_0=(name), _coconut_format_1=(total)) + "".join(("\n{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(_percent(k, total)), _coconut_format_1=(value)) for value, k in _by_frequency(counts))) for name, counts in tables.items() for total in [sum(counts.values()),]))  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #831 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #841 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #849 (line in Coconut source)

    __slots__ = ()  #841 (line in Coconut source)
    _coconut_is_data = True  #841 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #841 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #841 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #841 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #841 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #841 (line in Coconut source)
    def __eq__(self, other):  #841 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #841 (line in Coconut source)
    def __hash__(self):  #841 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #841 (line in Coconut source)
    if not TYPE_CHECKING:  #841 (line in Coconut source)
        passed: int  #841 (line in Coconut source)
        discarded: int  #841 (line in Coconut source)
        labels: T.Dict[str, int]  #841 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #841 (line in Coconut source)
        options: T.Dict[str, T.Any]  #841 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #841 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #841 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #841 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #841 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #841 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #841 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #841 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #841 (line in Coconut source)
    def __new__(cls, passed: int=0, discarded: int=0, labels: T.Dict[str, int]={}, tables: T.Dict[str, T.Dict[str, int]]={}, options: T.Dict[str, T.Any]={}, result: _coconut.typing.Optional[Result]=None):  #841 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #841 (line in Coconut source)
    if not TYPE_CHECKING:  #841 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #841 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #841 (line in Coconut source)

    @_coconut_tco  #851 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #851 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #851 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #851 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #854 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #854 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #858 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #862 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #863 (line in Coconut source)
    _coconut_where_failed_0 = ident(_coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #864 (line in Coconut source)
    _coconut_where_reason_0 = (("Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #865 (line in Coconut source)
    _coconut_where_output_0 = ("*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test") + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):" + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #866 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(_coconut_where_tests_0, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #858 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #876 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #881 (line in Coconut source)


    __slots__ = ()  #876 (line in Coconut source)
    _coconut_is_data = True  #876 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #876 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #876 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #876 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #876 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #876 (line in Coconut source)
    def __eq__(self, other):  #876 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #876 (line in Coconut source)
    def __hash__(self):  #876 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #876 (line in Coconut source)
    if not TYPE_CHECKING:  #876 (line in Coconut source)
        certainty: int  #876 (line in Coconut source)
        tolerance: float  #876 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #876 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #876 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #876 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #876 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #876 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #876 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #876 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #876 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #884 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #887 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #888 (line in Coconut source)

    __slots__ = ()  #887 (line in Coconut source)
    _coconut_is_data = True  #887 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #887 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #887 (line in Coconut source)
    def __eq__(self, other):  #887 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #887 (line in Coconut source)
    def __hash__(self):  #887 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #887 (line in Coconut source)
    if not TYPE_CHECKING:  #887 (line in Coconut source)
        what: str  #887 (line in Coconut source)
        count: int  #887 (line in Coconut source)
        total: int  #887 (line in Coconut source)
        wanted: float  #887 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #887 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #887 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #887 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #887 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #887 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #887 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #887 (line in Coconut source)

    def bound(self, p: float) -> float:  #890 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #891 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #893 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #894 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #895 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #892 (line in Coconut source)


    def warning(self) -> str:  #897 (line in Coconut source)
        return "Only {_coconut_format_0} {_coconut_format_1}, but expected {_coconut_format_2:.4g}%".format(_coconut_format_0=(_percent(self.count, self.total)), _coconut_format_1=(self.what), _coconut_format_2=(self.wanted))  #897 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #897 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #900 (line in Coconut source)
    return [_Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted) for (table, value), wanted in run.options.get("cover", {}).items() for counts in [run.tables.get(table, {}),]]  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #900 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #909 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #910 (line in Coconut source)
    return "".join(("\n" + c.warning() for c in _coverage(run) if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #909 (line in Coconut source)


def _surely_covered(run: _Run) -> bool:  #918 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #921 (line in Coconut source)


    return _builtins.all((c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #918 (line in Coconut source)


def _passed(run: _Run) -> Result:  #924 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #925 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(("\n" + c.warning() for c in _coverage(run) if c.count < c.total * c.wanted / 100))  #935 (line in Coconut source)


    return Success(run.passed, dict(run.labels), "+++ OK, passed " + _plural(run.passed, "test") + ("." if not run.labels else ":" + _label_lines(run.labels, run.passed)) + _table_lines(run.tables) + _coconut_where_warnings_0, run.discarded, run.tables)  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #924 (line in Coconut source)


if TYPE_CHECKING:  #938 (line in Coconut source)
    @_coconut_tco  #938 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #938 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #938 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #938 (line in Coconut source)
else:  #938 (line in Coconut source)
    @_coconut_tco  #938 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #939 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #938 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #938 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #938 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #938 (line in Coconut source)

        if TYPE_CHECKING:  #938 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #938 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #938 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #938 (line in Coconut source)
        if not _coconut_match_check_2:  #941 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #941 (line in Coconut source)
            if TYPE_CHECKING:  #941 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #941 (line in Coconut source)
                run = _coconut_sentinel  #941 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #941 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #941 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_35  #941 (line in Coconut source)
                if not _coconut_match_kwargs:  #941 (line in Coconut source)
                    _coconut_match_check_2 = True  #941 (line in Coconut source)
            if _coconut_match_check_2:  #941 (line in Coconut source)
                run = _coconut_match_set_name_run  #941 (line in Coconut source)
                if not run.options.get("expect", True):  #941 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(NoExpectedFailure(run.passed, "*** Failed! Passed {_coconut_format_0} (expected failure).".format(_coconut_format_0=(_plural(run.passed, 'test')))))  #941 (line in Coconut source)
                else:  #941 (line in Coconut source)
                    _coconut_match_check_2 = False  #941 (line in Coconut source)

        if not _coconut_match_check_2:  #944 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #944 (line in Coconut source)
            if TYPE_CHECKING:  #944 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #944 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #944 (line in Coconut source)
                run = _coconut_sentinel  #944 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #944 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #944 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_36  #944 (line in Coconut source)
                if not _coconut_match_kwargs:  #944 (line in Coconut source)
                    _coconut_match_check_2 = True  #944 (line in Coconut source)
            if _coconut_match_check_2:  #944 (line in Coconut source)
                run = _coconut_match_set_name_run  #944 (line in Coconut source)
                if "checkCoverage" not in run.options:  #944 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #944 (line in Coconut source)
                else:  #944 (line in Coconut source)
                    _coconut_match_check_2 = False  #944 (line in Coconut source)

        if not _coconut_match_check_2:  #945 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #945 (line in Coconut source)
            if TYPE_CHECKING:  #945 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #945 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #945 (line in Coconut source)
                run = _coconut_sentinel  #945 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #945 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #945 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37  #945 (line in Coconut source)
                if not _coconut_match_kwargs:  #945 (line in Coconut source)
                    _coconut_match_check_2 = True  #945 (line in Coconut source)
            if _coconut_match_check_2:  #945 (line in Coconut source)
                run = _coconut_match_set_name_run  #945 (line in Coconut source)
                if _not_covered(run):  #945 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(Failure(run.passed, 0, [], "Insufficient coverage", None, "*** Failed! Insufficient coverage (after {_coconut_format_0}):".format(_coconut_format_0=(_plural(run.passed, 'test'))) + _not_covered(run)))  #945 (line in Coconut source)
                else:  #945 (line in Coconut source)
                    _coconut_match_check_2 = False  #945 (line in Coconut source)

        if not _coconut_match_check_2:  #955 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #955 (line in Coconut source)
            if TYPE_CHECKING:  #955 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #955 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #955 (line in Coconut source)
                run = _coconut_sentinel  #955 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #955 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #955 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_38  #955 (line in Coconut source)
                if not _coconut_match_kwargs:  #955 (line in Coconut source)
                    _coconut_match_check_2 = True  #955 (line in Coconut source)
            if _coconut_match_check_2:  #955 (line in Coconut source)
                run = _coconut_match_set_name_run  #955 (line in Coconut source)
                if _surely_covered(run):  #955 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
                    return _coconut_tail_call_of(run.finish)(_passed(run))  #955 (line in Coconut source)

                else:  #955 (line in Coconut source)
                    _coconut_match_check_2 = False  #955 (line in Coconut source)

        if not _coconut_match_check_2:  #957 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #957 (line in Coconut source)
            if TYPE_CHECKING:  #957 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #957 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #957 (line in Coconut source)
                run = _coconut_sentinel  #957 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #957 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #957 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_39  #957 (line in Coconut source)
                if not _coconut_match_kwargs:  #957 (line in Coconut source)
                    _coconut_match_check_2 = True  #957 (line in Coconut source)
            if _coconut_match_check_2:  #957 (line in Coconut source)
                run = _coconut_match_set_name_run  #957 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #957 (line in Coconut source)



        if _coconut_match_check_2 is False:  #938 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args)  #938 (line in Coconut source)




if TYPE_CHECKING:  #960 (line in Coconut source)
    @_coconut_tco  #960 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #960 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #960 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #960 (line in Coconut source)
else:  #960 (line in Coconut source)
    @_coconut_tco  #960 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #961 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #960 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #960 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #960 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #960 (line in Coconut source)

        if TYPE_CHECKING:  #960 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #960 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #960 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #960 (line in Coconut source)
        if not _coconut_match_check_3:  #963 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #963 (line in Coconut source)
            if TYPE_CHECKING:  #963 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #963 (line in Coconut source)
                run = _coconut_sentinel  #963 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #963 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #963 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_40  #963 (line in Coconut source)
                if not _coconut_match_kwargs:  #963 (line in Coconut source)
                    _coconut_match_check_3 = True  #963 (line in Coconut source)
            if _coconut_match_check_3:  #963 (line in Coconut source)
                run = _coconut_match_set_name_run  #963 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #963 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #963 (line in Coconut source)
                else:  #963 (line in Coconut source)
                    _coconut_match_check_3 = False  #963 (line in Coconut source)

        if not _coconut_match_check_3:  #964 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #964 (line in Coconut source)
            if TYPE_CHECKING:  #964 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #964 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #964 (line in Coconut source)
                run = _coconut_sentinel  #964 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #964 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #964 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_41  #964 (line in Coconut source)
                if not _coconut_match_kwargs:  #964 (line in Coconut source)
                    _coconut_match_check_3 = True  #964 (line in Coconut source)
            if _coconut_match_check_3:  #964 (line in Coconut source)
                run = _coconut_match_set_name_run  #964 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #964 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(GaveUp(run.passed, run.discarded, "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(run.discarded) + " discarded tests."))  #964 (line in Coconut source)
                else:  #964 (line in Coconut source)
                    _coconut_match_check_3 = False  #964 (line in Coconut source)

        if not _coconut_match_check_3:  #973 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #973 (line in Coconut source)
            if TYPE_CHECKING:  #973 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #973 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_sentinel  #973 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #973 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #973 (line in Coconut source)
                rng = _coconut_sentinel  #973 (line in Coconut source)
                p = _coconut_sentinel  #973 (line in Coconut source)
                run = _coconut_sentinel  #973 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #973 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #973 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #973 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #973 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_42  #973 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_43  #973 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #973 (line in Coconut source)
                if not _coconut_match_kwargs:  #973 (line in Coconut source)
                    _coconut_match_check_3 = True  #973 (line in Coconut source)
            if _coconut_match_check_3:  #973 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #973 (line in Coconut source)
                p = _coconut_match_set_name_p  #973 (line in Coconut source)
                run = _coconut_match_set_name_run  #973 (line in Coconut source)

                max_size = run.options["maxSize"]  #974 (line in Coconut source)
                size = min(max_size, (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #975 (line in Coconut source)
                first = run.passed == run.discarded == 0  #976 (line in Coconut source)
                used_seed, used_size = (run.options["replay"] if first and run.options["replay"] else (rng.getrandbits(64), size))  #977 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #980 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(rose, used_seed, used_size, run._replace(options=run.options | rose.outcome.options))  #981 (line in Coconut source)



        if _coconut_match_check_3 is False:  #960 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args)  #960 (line in Coconut source)




@_coconut_tco  #984 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #984 (line in Coconut source)
    outcome = rose.outcome  #985 (line in Coconut source)
    if run.options.get("verbose"):  #986 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[outcome.ok]  #987 (line in Coconut source)
        _builtins.print(shown + ":" + "".join(("\n" + line for line in outcome.args)) + "\n")  #988 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #989 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #990 (line in Coconut source)
    if TYPE_CHECKING:  #990 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #990 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #990 (line in Coconut source)
        _coconut_case_match_check_1 = True  #990 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #990 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #990 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #991 (line in Coconut source)
        if TYPE_CHECKING:  #991 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #991 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #991 (line in Coconut source)
            _coconut_case_match_check_1 = True  #991 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #991 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(passed=run.passed + 1, labels=_tally(run.labels, outcome.labels), tables=reduce(lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])}, outcome.tables, run.tables))  #991 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1000 (line in Coconut source)
        if TYPE_CHECKING:  #1000 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1000 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1000 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1000 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1000 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1000 (line in Coconut source)
            if TYPE_CHECKING:  #1000 (line in Coconut source)
                assert not run.options.get("expect", True)  #1000 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(Success(run.passed + 1, {}, "+++ OK, failed as expected (after {_coconut_format_0}).".format(_coconut_format_0=(_plural(run.passed + 1, 'test'))), run.discarded))  #1000 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1003 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #984 (line in Coconut source)


@_coconut_tco  #1006 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #1006 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result, (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None, iterate(_coconut_partial(_test_once, _random.Random(args.seed), property(prop)), _Run(options=args._asdict())))), (0))).result)  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1006 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1016 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1017 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1016 (line in Coconut source)


@_coconut_tco  #1020 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1020 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1023 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1020 (line in Coconut source)


@_coconut_tco  #1027 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1027 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1030 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1031 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1027 (line in Coconut source)


@_coconut_tco  #1034 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1034 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1037 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1034 (line in Coconut source)


@_coconut_tco  #1041 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1041 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1041 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #1050 (line in Coconut source)
    result = _check(args, prop)  #1051 (line in Coconut source)
    if not isSuccess(result):  #1052 (line in Coconut source)
        raise AssertionError(result.output)  #1053 (line in Coconut source)
    return ()  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1050 (line in Coconut source)


@_coconut_tco  #1057 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #1057 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1062 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1063 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1057 (line in Coconut source)


chooseInt = choose  #1070 (line in Coconut source)
chooseInteger = choose  #1071 (line in Coconut source)
chooseBoundedIntegral = choose  #1072 (line in Coconut source)


@_coconut_tco  #1075 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1075 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1078 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1079 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1080 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1075 (line in Coconut source)


def chooseAny(tp: T.Any) -> Gen[T.Any]:  #1083 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1087 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1088 (line in Coconut source)
    from prelude.System.Random import random  #1088 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1089 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1083 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1092 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_21]) -> Gen[_coconut_typevar_A_21]:  #1092 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1097 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1098 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1092 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1101 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1101 (line in Coconut source)

@_coconut_tco  #1101 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_22], func: _coconut.typing.Callable[[_coconut_typevar_A_22], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1101 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1105 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1106 (line in Coconut source)
        return bool(m)  #1106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1106 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(lambda m: T.cast(T.Any, m).x, suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1101 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1109 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1109 (line in Coconut source)


@_coconut_tco  #1113 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1113 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1117 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1113 (line in Coconut source)


@_coconut_tco  #1121 (line in Coconut source)
def applyArbitrary3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any) -> Gen[T.Any]:  #1121 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1124 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1121 (line in Coconut source)


@_coconut_tco  #1128 (line in Coconut source)
def applyArbitrary4(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any, d: T.Any) -> Gen[T.Any]:  #1128 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1133 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1128 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1137 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_23]]:  #1137 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1141 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1137 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1145 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_24], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #1145 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1147 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1145 (line in Coconut source)


@_coconut_tco  #1146 (line in Coconut source)
def infiniteList(tp: T.Any=int) -> Gen[_coconut.typing.Iterable[T.Any]]:  #1150 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1153 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1150 (line in Coconut source)


@_coconut_tco  #1157 (line in Coconut source)
def orderedList(tp: T.Any=int) -> Gen[T.List[T.Any]]:  #1157 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1160 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1161 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1157 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1165 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1168 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1171 (line in Coconut source)


@_coconut_tco  #1174 (line in Coconut source)
def arbitraryBoundedEnum(tp: T.Any) -> Gen[T.Any]:  #1174 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1177 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1174 (line in Coconut source)


@_coconut_tco  #1181 (line in Coconut source)
def arbitraryBoundedIntegral(tp: T.Any) -> Gen[T.Any]:  #1181 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1185 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1181 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1189 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1189 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1189 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat((fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1193 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1196 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1199 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1205 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1208 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1211 (line in Coconut source)
    return []  #1212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1208 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1215 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1215 (line in Coconut source)

@_coconut_tco  #1215 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_25], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut.typing.Iterable[_coconut_typevar_A_25]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1215 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1219 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1215 (line in Coconut source)


@_coconut_tco  #1223 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1223 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1227 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1223 (line in Coconut source)


@_coconut_tco  #1231 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1231 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1234 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1231 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1238 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1242 (line in Coconut source)
    return ((list)((takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()), enumFrom(minBound(type(x))))))  #1243 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1238 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1253 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1253 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_26, _coconut_typevar_B_3]):  #1253 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1260 (line in Coconut source)

    def __init__(self, known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])], default: T.Any, result_type: T.Any, choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None,) -> None:  #1262 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1269 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1270 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1271 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1272 (line in Coconut source)


    @classmethod  #1274 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1275 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1277 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1276 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1279 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1280 (line in Coconut source)
        if key not in self._known:  #1281 (line in Coconut source)
            if self._choose is None:  #1282 (line in Coconut source)
                return self._default  #1283 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1284 (line in Coconut source)
        return self._known[key][1]  #1285 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]]:  #1287 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1288 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((self._with({}, self._default),) if self._known else ()), lambda: (self._with(dict(entries), self._default) for entries in shrinkList(shrinkNothing, list(self._known.items()))), lambda: (self._with(self._known | {key: (args, z)}, self._default) for key, (args, y) in self._known.items() for z in shrink(self._result_type, y)), lambda: (self._with(self._known, z) for z in shrink(self._result_type, self._default))))))  #1289 (line in Coconut source)


    def _with(self, known: T.Mapping[str, T.Any], default: T.Any) -> Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]:  #1303 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1303 (line in Coconut source)


    def __show__(self) -> str:  #1305 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(self._default) + "}"  #1306 (line in Coconut source)


    @_coconut_tco  #1310 (line in Coconut source)
    def __repr__(self) -> str:  #1310 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1310 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1310 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1313 (line in Coconut source)
    return lambda key: results.run(n, _random.Random("{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(seed), _coconut_format_1=(key))))  #1314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1313 (line in Coconut source)


@_coconut_tco  #1317 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1317 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1321 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1317 (line in Coconut source)


@_coconut_tco  #1325 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1325 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1328 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1325 (line in Coconut source)


@_coconut_tco  #1332 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1332 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1335 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1336 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1332 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1342 (line in Coconut source)
if TYPE_CHECKING:  #1342 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_27'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #1342 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1342 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_27'):  #1342 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1342 (line in Coconut source)
        @_coconut.property  #1342 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_27':  #1342 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1342 (line in Coconut source)
else:  #1342 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_27')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #1342 (line in Coconut source)
        __slots__ = ()  #1342 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #1342 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1345 (line in Coconut source)

    __slots__ = ()  #1342 (line in Coconut source)
    _coconut_is_data = True  #1342 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1342 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1342 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1342 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1342 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1342 (line in Coconut source)
    def __eq__(self, other):  #1342 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1342 (line in Coconut source)
    def __hash__(self):  #1342 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1342 (line in Coconut source)
    if not TYPE_CHECKING:  #1342 (line in Coconut source)
        getNegative: _coconut_typevar_A_27  #1342 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1342 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1342 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1342 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1342 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1342 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1342 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1342 (line in Coconut source)

    @classmethod  #1347 (line in Coconut source)
    @_coconut_tco  #1348 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1348 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1349 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1351 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, self.getNegative) if y < 0)  #1352 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1352 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1355 (line in Coconut source)
if TYPE_CHECKING:  #1355 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1355 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1355 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_28'):  #1355 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1355 (line in Coconut source)
        @_coconut.property  #1355 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_28':  #1355 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1355 (line in Coconut source)
else:  #1355 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1355 (line in Coconut source)
        __slots__ = ()  #1355 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_28], _coconut.typing.Generic[_coconut_typevar_A_28]):  #1355 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1358 (line in Coconut source)

    __slots__ = ()  #1355 (line in Coconut source)
    _coconut_is_data = True  #1355 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1355 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1355 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1355 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1355 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1355 (line in Coconut source)
    def __eq__(self, other):  #1355 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1355 (line in Coconut source)
    def __hash__(self):  #1355 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1355 (line in Coconut source)
    if not TYPE_CHECKING:  #1355 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_28  #1355 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1355 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1355 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1355 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1355 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1355 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1355 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1355 (line in Coconut source)

    @classmethod  #1360 (line in Coconut source)
    @_coconut_tco  #1361 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1361 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1362 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1364 (line in Coconut source)
        return (NonPositive(y) for y in shrink(tp, self.getNonPositive) if y <= 0)  #1365 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1365 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1368 (line in Coconut source)
if TYPE_CHECKING:  #1368 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #1368 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1368 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_29'):  #1368 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1368 (line in Coconut source)
        @_coconut.property  #1368 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_29':  #1368 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1368 (line in Coconut source)
else:  #1368 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #1368 (line in Coconut source)
        __slots__ = ()  #1368 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #1368 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1372 (line in Coconut source)

    __slots__ = ()  #1368 (line in Coconut source)
    _coconut_is_data = True  #1368 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1368 (line in Coconut source)
    def __eq__(self, other):  #1368 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1368 (line in Coconut source)
    def __hash__(self):  #1368 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1368 (line in Coconut source)
    if not TYPE_CHECKING:  #1368 (line in Coconut source)
        getBlind: _coconut_typevar_A_29  #1368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1368 (line in Coconut source)

    @classmethod  #1374 (line in Coconut source)
    @_coconut_tco  #1375 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1375 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1375 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1377 (line in Coconut source)
        return []  #1377 (line in Coconut source)


    def __show__(self) -> str:  #1379 (line in Coconut source)
        return "(*)"  #1379 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1379 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1382 (line in Coconut source)
if TYPE_CHECKING:  #1382 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_30'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #1382 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1382 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_30'):  #1382 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1382 (line in Coconut source)
        @_coconut.property  #1382 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_30':  #1382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1382 (line in Coconut source)
else:  #1382 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_30')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #1382 (line in Coconut source)
        __slots__ = ()  #1382 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_30], _coconut.typing.Generic[_coconut_typevar_A_30]):  #1382 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1386 (line in Coconut source)

    __slots__ = ()  #1382 (line in Coconut source)
    _coconut_is_data = True  #1382 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1382 (line in Coconut source)
    def __eq__(self, other):  #1382 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1382 (line in Coconut source)
    def __hash__(self):  #1382 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1382 (line in Coconut source)
    if not TYPE_CHECKING:  #1382 (line in Coconut source)
        getFixed: _coconut_typevar_A_30  #1382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1382 (line in Coconut source)

    @classmethod  #1388 (line in Coconut source)
    @_coconut_tco  #1389 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1389 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1389 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1391 (line in Coconut source)
        return []  #1391 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1391 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1394 (line in Coconut source)
if TYPE_CHECKING:  #1394 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_31]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_31]):  #1394 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1394 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_31]'):  #1394 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1394 (line in Coconut source)
        @_coconut.property  #1394 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_31]':  #1394 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1394 (line in Coconut source)
else:  #1394 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_31]')]), _coconut.typing.Generic[_coconut_typevar_A_31]):  #1394 (line in Coconut source)
        __slots__ = ()  #1394 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_31], _coconut.typing.Generic[_coconut_typevar_A_31]):  #1394 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1397 (line in Coconut source)

    __slots__ = ()  #1394 (line in Coconut source)
    _coconut_is_data = True  #1394 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1394 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1394 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1394 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1394 (line in Coconut source)
    def __eq__(self, other):  #1394 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1394 (line in Coconut source)
    def __hash__(self):  #1394 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1394 (line in Coconut source)
    if not TYPE_CHECKING:  #1394 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_31]  #1394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1394 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1394 (line in Coconut source)

    @classmethod  #1399 (line in Coconut source)
    @_coconut_tco  #1400 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1400 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(OrderedList, orderedList(tp))  #1400 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1402 (line in Coconut source)
        return (OrderedList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered) if ys == sorted(ys))  #1403 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1403 (line in Coconut source)

SortedList = OrderedList  #1406 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1409 (line in Coconut source)
if TYPE_CHECKING:  #1409 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_32'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #1409 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1409 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_32'):  #1409 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1409 (line in Coconut source)
        @_coconut.property  #1409 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_32':  #1409 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1409 (line in Coconut source)
else:  #1409 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_32')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #1409 (line in Coconut source)
        __slots__ = ()  #1409 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_32], _coconut.typing.Generic[_coconut_typevar_A_32]):  #1409 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1413 (line in Coconut source)

    __slots__ = ()  #1409 (line in Coconut source)
    _coconut_is_data = True  #1409 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1409 (line in Coconut source)
    def __eq__(self, other):  #1409 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1409 (line in Coconut source)
    def __hash__(self):  #1409 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1409 (line in Coconut source)
    if not TYPE_CHECKING:  #1409 (line in Coconut source)
        getLarge: _coconut_typevar_A_32  #1409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1409 (line in Coconut source)

    @classmethod  #1415 (line in Coconut source)
    @_coconut_tco  #1416 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1416 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Large, choose((-(2**63), 2**63 - 1)))  #1416 (line in Coconut source)


    @_coconut_tco  #1418 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1418 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1418 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1418 (line in Coconut source)

_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1421 (line in Coconut source)
if TYPE_CHECKING:  #1421 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_33'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_33]):  #1421 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1421 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_33'):  #1421 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1421 (line in Coconut source)
        @_coconut.property  #1421 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_33':  #1421 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1421 (line in Coconut source)
else:  #1421 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_33')]), _coconut.typing.Generic[_coconut_typevar_A_33]):  #1421 (line in Coconut source)
        __slots__ = ()  #1421 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_33], _coconut.typing.Generic[_coconut_typevar_A_33]):  #1421 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1425 (line in Coconut source)

    __slots__ = ()  #1421 (line in Coconut source)
    _coconut_is_data = True  #1421 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1421 (line in Coconut source)
    def __eq__(self, other):  #1421 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1421 (line in Coconut source)
    def __hash__(self):  #1421 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1421 (line in Coconut source)
    if not TYPE_CHECKING:  #1421 (line in Coconut source)
        getSmall: _coconut_typevar_A_33  #1421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1421 (line in Coconut source)

    @classmethod  #1427 (line in Coconut source)
    @_coconut_tco  #1428 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1428 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1428 (line in Coconut source)


    @_coconut_tco  #1430 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1430 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1430 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1430 (line in Coconut source)

_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1433 (line in Coconut source)
if TYPE_CHECKING:  #1433 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_34'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #1433 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1433 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_34'):  #1433 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1433 (line in Coconut source)
        @_coconut.property  #1433 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_34':  #1433 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1433 (line in Coconut source)
else:  #1433 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_34')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #1433 (line in Coconut source)
        __slots__ = ()  #1433 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_34], _coconut.typing.Generic[_coconut_typevar_A_34]):  #1433 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1437 (line in Coconut source)

    __slots__ = ()  #1433 (line in Coconut source)
    _coconut_is_data = True  #1433 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1433 (line in Coconut source)
    def __eq__(self, other):  #1433 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1433 (line in Coconut source)
    def __hash__(self):  #1433 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1433 (line in Coconut source)
    if not TYPE_CHECKING:  #1433 (line in Coconut source)
        getShrink2: _coconut_typevar_A_34  #1433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1433 (line in Coconut source)

    @classmethod  #1439 (line in Coconut source)
    @_coconut_tco  #1440 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1440 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1440 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1442 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y)))))  #1443 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1443 (line in Coconut source)

_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1446 (line in Coconut source)
if TYPE_CHECKING:  #1446 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_35]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_35]):  #1446 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1446 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_35]', shown: 'int'):  #1446 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1446 (line in Coconut source)
        @_coconut.property  #1446 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_35]':  #1446 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1446 (line in Coconut source)
        @_coconut.property  #1446 (line in Coconut source)
        def shown(self) -> 'int':  #1446 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1446 (line in Coconut source)
else:  #1446 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_35]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_35]):  #1446 (line in Coconut source)
        __slots__ = ()  #1446 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_35], _coconut.typing.Generic[_coconut_typevar_A_35]):  #1446 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1450 (line in Coconut source)

    __slots__ = ()  #1446 (line in Coconut source)
    _coconut_is_data = True  #1446 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1446 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1446 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1446 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1446 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1446 (line in Coconut source)
    def __eq__(self, other):  #1446 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1446 (line in Coconut source)
    def __hash__(self):  #1446 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1446 (line in Coconut source)
    if not TYPE_CHECKING:  #1446 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35]  #1446 (line in Coconut source)
        shown: int  #1446 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1446 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1446 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1446 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1446 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1446 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1446 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1446 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35], shown: int=10):  #1446 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1446 (line in Coconut source)
    if not TYPE_CHECKING:  #1446 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1446 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1446 (line in Coconut source)

    @classmethod  #1452 (line in Coconut source)
    @_coconut_tco  #1453 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1453 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(InfiniteList, infiniteList(tp))  #1453 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1455 (line in Coconut source)
        return []  #1455 (line in Coconut source)


    def __show__(self) -> str:  #1457 (line in Coconut source)
        return show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ..."  #1457 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1457 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1460 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1463 (line in Coconut source)

    __slots__ = ()  #1460 (line in Coconut source)
    _coconut_is_data = True  #1460 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1460 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1460 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1460 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1460 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1460 (line in Coconut source)
    def __eq__(self, other):  #1460 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1460 (line in Coconut source)
    def __hash__(self):  #1460 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1460 (line in Coconut source)
    if not TYPE_CHECKING:  #1460 (line in Coconut source)
        getASCIIString: str  #1460 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1460 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1460 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1460 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1460 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1460 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1460 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1460 (line in Coconut source)

    @classmethod  #1465 (line in Coconut source)
    @_coconut_tco  #1466 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1466 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (ASCIIString, 0, False)), listOf(arbitraryASCIIChar))  #1466 (line in Coconut source)


    @_coconut_tco  #1468 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1468 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1468 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1468 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1471 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1474 (line in Coconut source)

    __slots__ = ()  #1471 (line in Coconut source)
    _coconut_is_data = True  #1471 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1471 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1471 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1471 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1471 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1471 (line in Coconut source)
    def __eq__(self, other):  #1471 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1471 (line in Coconut source)
    def __hash__(self):  #1471 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1471 (line in Coconut source)
    if not TYPE_CHECKING:  #1471 (line in Coconut source)
        getUnicodeString: str  #1471 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1471 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1471 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1471 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1471 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1471 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1471 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1471 (line in Coconut source)

    @classmethod  #1476 (line in Coconut source)
    @_coconut_tco  #1477 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1477 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (UnicodeString, 0, False)), listOf(arbitraryUnicodeChar))  #1477 (line in Coconut source)


    @_coconut_tco  #1479 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1479 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1479 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1479 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1482 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1485 (line in Coconut source)

    __slots__ = ()  #1482 (line in Coconut source)
    _coconut_is_data = True  #1482 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1482 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1482 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1482 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1482 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1482 (line in Coconut source)
    def __eq__(self, other):  #1482 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1482 (line in Coconut source)
    def __hash__(self):  #1482 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1482 (line in Coconut source)
    if not TYPE_CHECKING:  #1482 (line in Coconut source)
        getPrintableString: str  #1482 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1482 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1482 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1482 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1482 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1482 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1482 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1482 (line in Coconut source)

    @classmethod  #1487 (line in Coconut source)
    @_coconut_tco  #1488 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1488 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (PrintableString, 0, False)), listOf(arbitraryPrintableChar))  #1488 (line in Coconut source)


    @_coconut_tco  #1490 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1490 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(PrintableString, shrink(str, self.getPrintableString))  #1490 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1490 (line in Coconut source)

def discard() -> T.NoReturn:  #1498 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1502 (line in Coconut source)
    raise Discard()  #1503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1498 (line in Coconut source)


@_coconut_tco  #1506 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1506 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1509 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1506 (line in Coconut source)


@_coconut_tco  #1513 (line in Coconut source)
def forAllShrinkBlind(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1513 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1517 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(args=o.args[1:]), forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1513 (line in Coconut source)


@_coconut_tco  #1521 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1521 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1524 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1521 (line in Coconut source)


@_coconut_tco  #1528 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1528 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1532 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1528 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1536 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1541 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1542 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1536 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1546 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1550 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1546 (line in Coconut source)


idempotentIOProperty = ioProperty  #1554 (line in Coconut source)


@_coconut_tco  #1557 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1557 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1561 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1557 (line in Coconut source)


withNumTests = withMaxSuccess  #1565 (line in Coconut source)


@_coconut_tco  #1568 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1568 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1571 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1568 (line in Coconut source)


@_coconut_tco  #1575 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1575 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1578 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1575 (line in Coconut source)


@_coconut_tco  #1582 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1582 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1585 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1582 (line in Coconut source)


@_coconut_tco  #1589 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1589 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1593 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1589 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1597 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1600 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1597 (line in Coconut source)


@_coconut_tco  #1604 (line in Coconut source)
def _within(microseconds: int, prop: T.Any, late: _Rose, n: int, r: _random.Random) -> _Rose:  #1604 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(late, ident, unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1604 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1608 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1613 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(_Outcome(False, reason="Timeout of {_coconut_format_0} microseconds exceeded.".format(_coconut_format_0=(microseconds))))))  #1614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1608 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1619 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1623 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1619 (line in Coconut source)


@_coconut_tco  #1627 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1627 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1631 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1627 (line in Coconut source)


@_coconut_tco  #1635 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1635 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1639 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1635 (line in Coconut source)


@_coconut_tco  #1643 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1643 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1647 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1643 (line in Coconut source)


@_coconut_tco  #1651 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1651 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {"cover": o.options.get("cover", {}) | wanted}), prop)  #1652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1651 (line in Coconut source)


@_coconut_tco  #1655 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1655 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1660 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1655 (line in Coconut source)


@_coconut_tco  #1664 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1664 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1668 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1664 (line in Coconut source)


@_coconut_tco  #1672 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1672 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1675 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1672 (line in Coconut source)


@_coconut_tco  #1679 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1679 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1684 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1679 (line in Coconut source)


@_coconut_tco  #1688 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1688 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1692 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" /= " if x != y else " == ") + show(y), x != y)  #1693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1688 (line in Coconut source)


@_coconut_tco  #1696 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1696 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1699 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1696 (line in Coconut source)


@_coconut_tco  #1703 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1703 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1706 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1703 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1710 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1714 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1710 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1722 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1723 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1724 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1725 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1731 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1731 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1734 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1731 (line in Coconut source)


@_coconut_tco  #1738 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1738 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1741 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1738 (line in Coconut source)


@_coconut_tco  #1745 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1745 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1748 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1745 (line in Coconut source)


@_coconut_tco  #1752 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1752 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1756 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1752 (line in Coconut source)


if TYPE_CHECKING:  #1760 (line in Coconut source)
    @_coconut_tco  #1760 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1760 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1760 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1760 (line in Coconut source)
else:  #1760 (line in Coconut source)
    @_coconut_tco  #1760 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #1764 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1760 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1760 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1760 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1760 (line in Coconut source)

        if TYPE_CHECKING:  #1760 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1760 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1760 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1760 (line in Coconut source)
        if not _coconut_match_check_4:  #1766 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1766 (line in Coconut source)
            if TYPE_CHECKING:  #1766 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #1766 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #1766 (line in Coconut source)
                result = _coconut_sentinel  #1766 (line in Coconut source)
                prop = _coconut_sentinel  #1766 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1766 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #1766 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1766 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, Failure):  #1766 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_45  #1766 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_46  #1766 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1766 (line in Coconut source)
                        _coconut_match_check_4 = True  #1766 (line in Coconut source)
            if _coconut_match_check_4:  #1766 (line in Coconut source)
                result = _coconut_match_set_name_result  #1766 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1766 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #1766 (line in Coconut source)

        if not _coconut_match_check_4:  #1769 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1769 (line in Coconut source)
            if TYPE_CHECKING:  #1769 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1769 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_sentinel  #1769 (line in Coconut source)
                prop = _coconut_sentinel  #1769 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1769 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1769 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_47  #1769 (line in Coconut source)
                if not _coconut_match_kwargs:  #1769 (line in Coconut source)
                    _coconut_match_check_4 = True  #1769 (line in Coconut source)
            if _coconut_match_check_4:  #1769 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1769 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #1769 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1760 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args)  #1760 (line in Coconut source)




@_coconut_tco  #1772 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #1772 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #1775 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: [_builtins.print(line) for line in _labelled_examples(args, property(prop))]))  #1776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #1772 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #1779 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #1785 (line in Coconut source)
    _coconut_where_roses_2 = [prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1) for i in range(args.maxSuccess)]  #1786 (line in Coconut source)
    _coconut_where_examples_0 = {name: rose for rose in reversed(_coconut_where_roses_2) if rose.outcome.ok for name in rose.outcome.labels}  #1787 (line in Coconut source)


    return ["*** Found example of {_coconut_format_0}".format(_coconut_format_0=(name)) + "".join(("\n" + line for line in smallest.outcome.args)) + "\n" for name, rose in _coconut_where_examples_0.items() for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #1780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #1779 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #1790 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #1791 (line in Coconut source)
    def _coconut_where_step_0(_coconut_where_r_0: T.Any) -> T.Any:  #1792 (line in Coconut source)
        return next((c for c in _coconut_where_r_0.children() if c.outcome.ok and name in c.outcome.labels), None)  #1793 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, {"T": lambda: T})  #1793 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #1792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #1790 (line in Coconut source)


@_coconut_tco  #1792 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #1798 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #1802 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #1803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #1798 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #1806 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #1811 (line in Coconut source)
    return [(name, property(x)) for name, x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items() if name.startswith("prop_")]  #1812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #1806 (line in Coconut source)


@_coconut_tco  #1818 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1818 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #1823 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, prop) for name, prop in allProperties(module)]))  #1824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #1818 (line in Coconut source)


@_coconut_tco  #1827 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #1827 (line in Coconut source)
    _builtins.print("=== {_coconut_format_0} ===".format(_coconut_format_0=(name)))  #1828 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #1829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #1827 (line in Coconut source)


@_coconut_tco  #1832 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1832 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #1835 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, verbose(prop)) for name, prop in allProperties(module)]))  #1836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #1832 (line in Coconut source)


__all__ = ["Gen", "asGen", "choose", "elements", "oneof", "frequency", "sized", "getSize", "resize", "scale", "vectorOf", "listOf", "listOf1", "suchThat", "suchThatMaybe", "sublistOf", "shuffle", "generate", "sample_", "sample", "arbitrary", "vector", "shrinkIntegral", "shrinkList", "shrink", "Positive", "NonNegative", "NonZero", "NonEmptyList", "Property", "property", "forAllShrinkShow", "forAllShrink", "forAll", "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d", "counterexample", "label", "collect", "classify", "noShrinking", "withMaxSuccess", "once", "conjoin", "disjoin", "Args", "stdArgs", "Result", "Success", "GaveUp", "Failure", "isSuccess", "quickCheckWithResult", "quickCheckResult", "quickCheckWith", "quickCheck", "assertProperty", "chooseInt", "chooseInteger", "chooseEnum", "chooseBoundedIntegral", "chooseAny", "growingElements", "suchThatMap", "applyArbitrary2", "applyArbitrary3", "applyArbitrary4", "infiniteListOf", "infiniteList", "orderedList", "arbitrarySizedIntegral", "arbitrarySizedNatural", "arbitrarySizedFractional", "arbitraryBoundedEnum", "arbitraryBoundedIntegral", "arbitraryUnicodeChar", "arbitraryASCIIChar", "arbitraryPrintableChar", "genericShrink", "shrinkNothing", "shrinkMap", "shrinkMapBy", "shrinkRealFrac", "shrinkBoundedEnum", "Fun", "applyFun", "applyFun2", "applyFun3", "Negative", "NonPositive", "Blind", "Fixed", "OrderedList", "SortedList", "Large", "Small", "Shrink2", "InfiniteList", "ASCIIString", "UnicodeString", "PrintableString", "Discard", "discard", "forAllShow", "forAllBlind", "forAllShrinkBlind", "shrinking", "total", "ioProperty", "idempotentIOProperty", "verbose", "withNumTests", "withDiscardRatio", "withMaxSize", "withMaxShrinks", "within", "discardAfter", "again", "mapSize", "whenFail", "expectFailure", "tabulate", "cover", "coverTable", "Confidence", "stdConfidence", "checkCoverage", "checkCoverageWith", "notEqual", "bothProperties", "eitherProperty", "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e", "NoExpectedFailure", "recheck", "verboseCheck", "verboseCheckWith", "verboseCheckResult", "verboseCheckWithResult", "labelledExamples", "labelledExamplesWith", "quickCheckAll", "verboseCheckAll", "allProperties"]  #1839 (line in Coconut source)
