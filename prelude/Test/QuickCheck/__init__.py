#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46ab0b2d

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import Monadic  #37 (line in Coconut source)
from prelude.base.classes import asTypeOf  #37 (line in Coconut source)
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
    return _coconut_tail_call_of((asTypeOf))(g, Gen.__pure__(None))  #70 (line in Coconut source)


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


@_coconut_tco  #235 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #235 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #236 (line in Coconut source)
        return _coconut_tail_call_of(T.get_type_hints)(cls)  #236 (line in Coconut source)
    return {}  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #235 (line in Coconut source)


def _data_fields(cls: T.Any) -> T.List[T.Any]:  #239 (line in Coconut source)
    _coconut_where_hints_0 = _type_hints(cls)  #241 (line in Coconut source)


    return [_coconut_where_hints_0.get(name, T.Any) for name in cls._fields]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_fields)  #239 (line in Coconut source)


def _arbitrary_data(cls: T.Any) -> Gen:  #244 (line in Coconut source)
    return Gen(lambda n, r: cls(*(arbitrary(tp).run(n, r) for tp in _data_fields(cls))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #244 (line in Coconut source)


def arbitrary(tp: T.Any=int) -> Gen[T.Any]:  #248 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #255 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #257 (line in Coconut source)


    return _arbitrary_as(_coconut_where_origin_0, _coconut_where_args_0, tp)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #248 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #260 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #261 (line in Coconut source)
    def _arbitrary_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #260 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #260 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #260 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #260 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
        if not _coconut_match_check_0:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                origin = _coconut_sentinel  #263 (line in Coconut source)
                args = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_0 = True  #263 (line in Coconut source)
            if _coconut_match_check_0:  #263 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #263 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #263 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #263 (line in Coconut source)
                    args = _coconut_match_set_name_args  #263 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(origin, "__arbitrary__")):  #263 (line in Coconut source)
                _coconut_match_check_0 = False  #263 (line in Coconut source)

            if _coconut_match_check_0:  #263 (line in Coconut source)

                    if TYPE_CHECKING:  #263 (line in Coconut source)
                        assert (defines)(origin, "__arbitrary__")  #263 (line in Coconut source)
                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #263 (line in Coconut source)

        if not _coconut_match_check_0:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #264 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                origin = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_0 = True  #264 (line in Coconut source)
            if _coconut_match_check_0:  #264 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #264 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #264 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is T.Any or origin is int):  #264 (line in Coconut source)
                _coconut_match_check_0 = False  #264 (line in Coconut source)

            if _coconut_match_check_0:  #264 (line in Coconut source)

                    if TYPE_CHECKING:  #264 (line in Coconut source)
                        assert origin is T.Any or origin is int  #264 (line in Coconut source)
                    return Gen(lambda n, r: r.randint(-n, n))  #264 (line in Coconut source)

        if not _coconut_match_check_0:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
            if _coconut_match_args_len == 3:  #265 (line in Coconut source)
                if _coconut_match_args[0] == float:  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_0 = True  #265 (line in Coconut source)

            if _coconut_match_check_0:  #265 (line in Coconut source)

                    return Gen(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #265 (line in Coconut source)

        if not _coconut_match_check_0:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
            if _coconut_match_args_len == 3:  #266 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_0 = True  #266 (line in Coconut source)

            if _coconut_match_check_0:  #266 (line in Coconut source)

                    return Gen(lambda _, r: r.random() < 0.5)  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
            if _coconut_match_args_len == 3:  #267 (line in Coconut source)
                if _coconut_match_args[0] == str:  #267 (line in Coconut source)
                    if not _coconut_match_kwargs:  #267 (line in Coconut source)
                        _coconut_match_check_0 = True  #267 (line in Coconut source)

            if _coconut_match_check_0:  #267 (line in Coconut source)

                    return Gen(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #267 (line in Coconut source)

        if not _coconut_match_check_0:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #268 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #268 (line in Coconut source)
                origin = _coconut_sentinel  #268 (line in Coconut source)
                tp = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #268 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #268 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #268 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #268 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #268 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is type(None) or tp is None):  #268 (line in Coconut source)
                _coconut_match_check_0 = False  #268 (line in Coconut source)

            if _coconut_match_check_0:  #268 (line in Coconut source)

                    if TYPE_CHECKING:  #268 (line in Coconut source)
                        assert origin is type(None) or tp is None  #268 (line in Coconut source)
                    return _coconut_tail_call_of(Gen.__pure__)(None)  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #269 (line in Coconut source)
                args = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #269 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #269 (line in Coconut source)
                    args = _coconut_match_set_name_args  #269 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
            if _coconut_match_check_0:  #269 (line in Coconut source)

                    return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #269 (line in Coconut source)


        if not _coconut_match_check_0:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            _coconut_match_temp_1 = False  #271 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                elem_tp = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 3:  #271 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #271 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #271 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_2[1] == Ellipsis):  #271 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)  #271 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_2[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #271 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #271 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_1):  #271 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)

            if _coconut_match_check_0:  #271 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                args = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #272 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #272 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #272 (line in Coconut source)
                    args = _coconut_match_set_name_args  #272 (line in Coconut source)

            if _coconut_match_check_0:  #272 (line in Coconut source)

                    return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #272 (line in Coconut source)

        if not _coconut_match_check_0:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #273 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                origin = _coconut_sentinel  #273 (line in Coconut source)
                args = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #273 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #273 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #273 (line in Coconut source)
                    args = _coconut_match_set_name_args  #273 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #273 (line in Coconut source)
                _coconut_match_check_0 = False  #273 (line in Coconut source)

            if _coconut_match_check_0:  #273 (line in Coconut source)

                    if TYPE_CHECKING:  #273 (line in Coconut source)
                        assert origin in (list, _abc.Sequence, _abc.Iterable)  #273 (line in Coconut source)
                    return _coconut_tail_call_of(listOf)(arbitrary(args[0] if args else int))  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #276 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                origin = _coconut_sentinel  #276 (line in Coconut source)
                args = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #276 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #276 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #276 (line in Coconut source)
                    args = _coconut_match_set_name_args  #276 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (frozenset, set, _abc.Set)):  #276 (line in Coconut source)
                _coconut_match_check_0 = False  #276 (line in Coconut source)

            if _coconut_match_check_0:  #276 (line in Coconut source)

                    if TYPE_CHECKING:  #276 (line in Coconut source)
                        assert origin in (frozenset, set, _abc.Set)  #276 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(origin if origin in (frozenset, set) else frozenset, listOf(arbitrary(args[0] if args else int)))  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #279 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                origin = _coconut_sentinel  #279 (line in Coconut source)
                args = _coconut_sentinel  #279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #279 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #279 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #279 (line in Coconut source)
                    args = _coconut_match_set_name_args  #279 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (dict, _abc.Mapping)):  #279 (line in Coconut source)
                _coconut_match_check_0 = False  #279 (line in Coconut source)

            if _coconut_match_check_0:  #279 (line in Coconut source)

                    if TYPE_CHECKING:  #279 (line in Coconut source)
                        assert origin in (dict, _abc.Mapping)  #279 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #282 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                origin = _coconut_sentinel  #282 (line in Coconut source)
                args = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #282 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #282 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #282 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #282 (line in Coconut source)
                    args = _coconut_match_set_name_args  #282 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is Maybe or origin is Just):  #282 (line in Coconut source)
                _coconut_match_check_0 = False  #282 (line in Coconut source)

            if _coconut_match_check_0:  #282 (line in Coconut source)

                    if TYPE_CHECKING:  #282 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #282 (line in Coconut source)
                    return _coconut_tail_call_of(frequency)([(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #282 (line in Coconut source)

        if not _coconut_match_check_0:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                args = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #285 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_match_check_0:  #285 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #285 (line in Coconut source)
                    args = _coconut_match_set_name_args  #285 (line in Coconut source)

            if _coconut_match_check_0:  #285 (line in Coconut source)

                    return _coconut_tail_call_of(oneof)([(fmap)(Left, arbitrary(args[0] if args else int)), (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #285 (line in Coconut source)

        if not _coconut_match_check_0:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #291 (line in Coconut source)
                args = _coconut_sentinel  #291 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #291 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #291 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_0 = True  #291 (line in Coconut source)
            if _coconut_match_check_0:  #291 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #291 (line in Coconut source)
                    args = _coconut_match_set_name_args  #291 (line in Coconut source)

            if _coconut_match_check_0:  #291 (line in Coconut source)

                    return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #291 (line in Coconut source)

        if not _coconut_match_check_0:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #292 (line in Coconut source)
                origin = _coconut_sentinel  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_0 = True  #292 (line in Coconut source)
            if _coconut_match_check_0:  #292 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #292 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #292 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(origin, "_fields")):  #292 (line in Coconut source)
                _coconut_match_check_0 = False  #292 (line in Coconut source)

            if _coconut_match_check_0:  #292 (line in Coconut source)

                    if TYPE_CHECKING:  #292 (line in Coconut source)
                        assert (hasattr)(origin, "_fields")  #292 (line in Coconut source)
                    return _coconut_tail_call_of(_arbitrary_data)(origin)  #292 (line in Coconut source)

        if not _coconut_match_check_0:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #293 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #293 (line in Coconut source)
                tp = _coconut_sentinel  #293 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #293 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_0 = True  #293 (line in Coconut source)
            if _coconut_match_check_0:  #293 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #293 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #293 (line in Coconut source)

            if _coconut_match_check_0:  #293 (line in Coconut source)

                    raise TypeError("no Arbitrary instance for " + repr(tp))  #294 (line in Coconut source)



        if _coconut_match_check_0 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args)  #260 (line in Coconut source)




@_coconut_tco  #297 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen[T.List[T.Any]]:  #297 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #297 (line in Coconut source)


def _quot2(i: int) -> int:  #304 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #304 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #308 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #312 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #308 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #316 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)), lambda: (x / 2**k for k in range(1, 8))))))  #318 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #316 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #325 (line in Coconut source)
    if (isinstance)(xs, str):  #326 (line in Coconut source)
        return y  #326 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #325 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #329 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #334 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #336 (line in Coconut source)
    _coconut_where_removals_0 = (xs[:i] + xs[i + k:] for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0)) for i in range(0, _coconut_where_n_0 - k + 1, k))  #337 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (xs[:i] + _single(xs, y) + xs[i + 1:] for i, x in enumerate(xs) for y in shrink_elem(x))  #342 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #329 (line in Coconut source)


def _shrink_tuple(shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]) -> T.Iterator[T.Any]:  #349 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #349 (line in Coconut source)


def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #355 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #359 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #361 (line in Coconut source)


    return _shrink_as(_coconut_where_origin_1, _coconut_where_args_1, x)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #355 (line in Coconut source)


if TYPE_CHECKING:  #364 (line in Coconut source)
    @_coconut_tco  #364 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #364 (line in Coconut source)
        """shrink, given tp's origin and args."""  #364 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    @_coconut_tco  #364 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #365 (line in Coconut source)
    def _shrink_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #364 (line in Coconut source)
        """shrink, given tp's origin and args."""  #364 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #364 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #364 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #364 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #364 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #364 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #364 (line in Coconut source)
        if not _coconut_match_check_1:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #367 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                args = _coconut_sentinel  #367 (line in Coconut source)
                x = _coconut_sentinel  #367 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #367 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #367 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_4  #367 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #367 (line in Coconut source)
                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                    _coconut_match_check_1 = True  #367 (line in Coconut source)
            if _coconut_match_check_1:  #367 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #367 (line in Coconut source)
                    args = _coconut_match_set_name_args  #367 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #367 (line in Coconut source)
                    x = _coconut_match_set_name_x  #367 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(x, "__shrink__")):  #367 (line in Coconut source)
                _coconut_match_check_1 = False  #367 (line in Coconut source)

            if _coconut_match_check_1:  #367 (line in Coconut source)

                    if TYPE_CHECKING:  #367 (line in Coconut source)
                        assert (defines)(x, "__shrink__")  #367 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #367 (line in Coconut source)

        if not _coconut_match_check_1:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                x = _coconut_sentinel  #368 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #368 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #368 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                        _coconut_match_check_1 = True  #368 (line in Coconut source)
            if _coconut_match_check_1:  #368 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #368 (line in Coconut source)
                    x = _coconut_match_set_name_x  #368 (line in Coconut source)

            if _coconut_match_check_1:  #368 (line in Coconut source)

                    return [False,] if x else []  #368 (line in Coconut source)

        if not _coconut_match_check_1:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #369 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #369 (line in Coconut source)
                origin = _coconut_sentinel  #369 (line in Coconut source)
                x = _coconut_sentinel  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #369 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_1 = True  #369 (line in Coconut source)
            if _coconut_match_check_1:  #369 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #369 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #369 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #369 (line in Coconut source)
                    x = _coconut_match_set_name_x  #369 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is int or origin is T.Any and (isinstance)(x, int)):  #369 (line in Coconut source)
                _coconut_match_check_1 = False  #369 (line in Coconut source)

            if _coconut_match_check_1:  #369 (line in Coconut source)

                    if TYPE_CHECKING:  #369 (line in Coconut source)
                        assert origin is int or origin is T.Any and (isinstance)(x, int)  #369 (line in Coconut source)
                    if (isinstance)(x, bool):  #369 (line in Coconut source)
                        return []  #369 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #369 (line in Coconut source)

        if not _coconut_match_check_1:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #372 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #372 (line in Coconut source)
                x = _coconut_sentinel  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                if _coconut_match_args[0] == float:  #372 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #372 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #372 (line in Coconut source)
                        _coconut_match_check_1 = True  #372 (line in Coconut source)
            if _coconut_match_check_1:  #372 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #372 (line in Coconut source)
                    x = _coconut_match_set_name_x  #372 (line in Coconut source)

            if _coconut_match_check_1:  #372 (line in Coconut source)

                    return _coconut_tail_call_of(_shrink_float)(x)  #372 (line in Coconut source)

        if not _coconut_match_check_1:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #373 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #373 (line in Coconut source)
                x = _coconut_sentinel  #373 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                if _coconut_match_args[0] == str:  #373 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #373 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #373 (line in Coconut source)
                        _coconut_match_check_1 = True  #373 (line in Coconut source)
            if _coconut_match_check_1:  #373 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #373 (line in Coconut source)
                    x = _coconut_match_set_name_x  #373 (line in Coconut source)

            if _coconut_match_check_1:  #373 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #373 (line in Coconut source)

        if not _coconut_match_check_1:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #374 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #374 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                args = _coconut_sentinel  #374 (line in Coconut source)
                x = _coconut_sentinel  #374 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #374 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #374 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #374 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_10  #374 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #374 (line in Coconut source)
                    if not _coconut_match_kwargs:  #374 (line in Coconut source)
                        _coconut_match_check_1 = True  #374 (line in Coconut source)
            if _coconut_match_check_1:  #374 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #374 (line in Coconut source)
                    args = _coconut_match_set_name_args  #374 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #374 (line in Coconut source)
                    x = _coconut_match_set_name_x  #374 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
            if _coconut_match_check_1:  #374 (line in Coconut source)

                    return next((shrink(a, x) for a in args if _matches(a, x)), [])  #374 (line in Coconut source)


        if not _coconut_match_check_1:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #376 (line in Coconut source)
            _coconut_match_temp_12 = False  #376 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #376 (line in Coconut source)
            if TYPE_CHECKING:  #376 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #376 (line in Coconut source)
                elem_tp = _coconut_sentinel  #376 (line in Coconut source)
                x = _coconut_sentinel  #376 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #376 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #376 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #376 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2) and (_coconut_match_temp_13[1] == Ellipsis):  #376 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #376 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_13[0]  #376 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_1 = True  #376 (line in Coconut source)
            if _coconut_match_check_1:  #376 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #376 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #376 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #376 (line in Coconut source)
                    x = _coconut_match_set_name_x  #376 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_12):  #376 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #376 (line in Coconut source)

            if _coconut_match_check_1:  #376 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #376 (line in Coconut source)

        if not _coconut_match_check_1:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                args = _coconut_sentinel  #377 (line in Coconut source)
                x = _coconut_sentinel  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #377 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #377 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #377 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_15  #377 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_1 = True  #377 (line in Coconut source)
            if _coconut_match_check_1:  #377 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #377 (line in Coconut source)
                    args = _coconut_match_set_name_args  #377 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #377 (line in Coconut source)
                    x = _coconut_match_set_name_x  #377 (line in Coconut source)

            if _coconut_match_check_1:  #377 (line in Coconut source)

                    return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #377 (line in Coconut source)

        if not _coconut_match_check_1:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #378 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #378 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #378 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #378 (line in Coconut source)
                origin = _coconut_sentinel  #378 (line in Coconut source)
                args = _coconut_sentinel  #378 (line in Coconut source)
                x = _coconut_sentinel  #378 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #378 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #378 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #378 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #378 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #378 (line in Coconut source)
                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                    _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #378 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #378 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #378 (line in Coconut source)
                    args = _coconut_match_set_name_args  #378 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #378 (line in Coconut source)
                    x = _coconut_match_set_name_x  #378 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #378 (line in Coconut source)
                _coconut_match_check_1 = False  #378 (line in Coconut source)

            if _coconut_match_check_1:  #378 (line in Coconut source)

                    if TYPE_CHECKING:  #378 (line in Coconut source)
                        assert origin in (list, _abc.Sequence, _abc.Iterable)  #378 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, args[0] if args else int), x)  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #381 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #381 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #381 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #381 (line in Coconut source)
            if TYPE_CHECKING:  #381 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #381 (line in Coconut source)
                origin = _coconut_sentinel  #381 (line in Coconut source)
                args = _coconut_sentinel  #381 (line in Coconut source)
                x = _coconut_sentinel  #381 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #381 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #381 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #381 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_20  #381 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_21  #381 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_1 = True  #381 (line in Coconut source)
            if _coconut_match_check_1:  #381 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #381 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #381 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #381 (line in Coconut source)
                    args = _coconut_match_set_name_args  #381 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #381 (line in Coconut source)
                    x = _coconut_match_set_name_x  #381 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (frozenset, set, _abc.Set)):  #381 (line in Coconut source)
                _coconut_match_check_1 = False  #381 (line in Coconut source)

            if _coconut_match_check_1:  #381 (line in Coconut source)

                    if TYPE_CHECKING:  #381 (line in Coconut source)
                        assert origin in (frozenset, set, _abc.Set)  #381 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #384 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #384 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                origin = _coconut_sentinel  #384 (line in Coconut source)
                args = _coconut_sentinel  #384 (line in Coconut source)
                x = _coconut_sentinel  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #384 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #384 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_23  #384 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_24  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #384 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #384 (line in Coconut source)
                    args = _coconut_match_set_name_args  #384 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #384 (line in Coconut source)
                    x = _coconut_match_set_name_x  #384 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (dict, _abc.Mapping)):  #384 (line in Coconut source)
                _coconut_match_check_1 = False  #384 (line in Coconut source)

            if _coconut_match_check_1:  #384 (line in Coconut source)

                    if TYPE_CHECKING:  #384 (line in Coconut source)
                        assert origin in (dict, _abc.Mapping)  #384 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #387 (line in Coconut source)
            if not TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 3)  #387 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #387 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #387 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #387 (line in Coconut source)
                if TYPE_CHECKING:  #387 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #387 (line in Coconut source)
                    origin = _coconut_sentinel  #387 (line in Coconut source)
                    args = _coconut_sentinel  #387 (line in Coconut source)
                    y = _coconut_sentinel  #387 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #387 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #387 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2]  #387 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Just):  #387 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Just, 'Just', 1)  #387 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #387 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_27[0]  #387 (line in Coconut source)
                            if not _coconut_match_kwargs:  #387 (line in Coconut source)
                                _coconut_match_check_1 = True  #387 (line in Coconut source)
                if _coconut_match_check_1:  #387 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #387 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #387 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #387 (line in Coconut source)
                        args = _coconut_match_set_name_args  #387 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #387 (line in Coconut source)
                        y = _coconut_match_set_name_y  #387 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #387 (line in Coconut source)
                    _coconut_match_check_1 = False  #387 (line in Coconut source)

            if _coconut_match_check_1:  #387 (line in Coconut source)

                    if TYPE_CHECKING:  #387 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #387 (line in Coconut source)
                    return [nothing,] + [Just(z) for z in shrink(args[0] if args else int, y)]  #387 (line in Coconut source)

        if not _coconut_match_check_1:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #390 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #390 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_sentinel  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #390 (line in Coconut source)
                args = _coconut_sentinel  #390 (line in Coconut source)
                l = _coconut_sentinel  #390 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #390 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #390 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2]  #390 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Left):  #390 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Left, 'Left', 1)  #390 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #390 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_29[0]  #390 (line in Coconut source)
                            if not _coconut_match_kwargs:  #390 (line in Coconut source)
                                _coconut_match_check_1 = True  #390 (line in Coconut source)
            if _coconut_match_check_1:  #390 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #390 (line in Coconut source)
                    args = _coconut_match_set_name_args  #390 (line in Coconut source)
                if _coconut_match_set_name_l is not _coconut_sentinel:  #390 (line in Coconut source)
                    l = _coconut_match_set_name_l  #390 (line in Coconut source)

            if _coconut_match_check_1:  #390 (line in Coconut source)

                    return [Left(z) for z in shrink(args[0] if args else int, l)]  #390 (line in Coconut source)

        if not _coconut_match_check_1:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #391 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #391 (line in Coconut source)
                args = _coconut_sentinel  #391 (line in Coconut source)
                r = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #391 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #391 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2]  #391 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Right):  #391 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Right, 'Right', 1)  #391 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #391 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_31[0]  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_match_check_1:  #391 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #391 (line in Coconut source)
                    args = _coconut_match_set_name_args  #391 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #391 (line in Coconut source)
                    r = _coconut_match_set_name_r  #391 (line in Coconut source)

            if _coconut_match_check_1:  #391 (line in Coconut source)

                    return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #391 (line in Coconut source)

        if not _coconut_match_check_1:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #392 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #392 (line in Coconut source)
                origin = _coconut_sentinel  #392 (line in Coconut source)
                x = _coconut_sentinel  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #392 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #392 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #392 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #392 (line in Coconut source)
                    x = _coconut_match_set_name_x  #392 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "_fields") and (isinstance)(x, origin)):  #392 (line in Coconut source)
                _coconut_match_check_1 = False  #392 (line in Coconut source)

            if _coconut_match_check_1:  #392 (line in Coconut source)

                    if TYPE_CHECKING:  #392 (line in Coconut source)
                        assert (hasattr)(origin, "_fields") and (isinstance)(x, origin)  #392 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda xs: T.cast(T.Any, origin)(*xs), _shrink_tuple([_coconut_partial(shrink, a) for a in _data_fields(origin)], tuple(x)))  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #395 (line in Coconut source)
            if _coconut_match_args_len == 3:  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_1 = True  #395 (line in Coconut source)

            if _coconut_match_check_1:  #395 (line in Coconut source)

                    return []  #395 (line in Coconut source)



        if _coconut_match_check_1 is False:  #364 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args)  #364 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #398 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #399 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #398 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #405 (line in Coconut source)
if TYPE_CHECKING:  #405 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_17'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_17]):  #405 (line in Coconut source)
        __match_args__ = ('getPositive',)  #405 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_17'):  #405 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #405 (line in Coconut source)
        @_coconut.property  #405 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_17':  #405 (line in Coconut source)
            raise _coconut.NotImplementedError()  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_17')]), _coconut.typing.Generic[_coconut_typevar_A_17]):  #405 (line in Coconut source)
        __slots__ = ()  #405 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_17], _coconut.typing.Generic[_coconut_typevar_A_17]):  #405 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #409 (line in Coconut source)

    __slots__ = ()  #405 (line in Coconut source)
    _coconut_is_data = True  #405 (line in Coconut source)
    __match_args__ = ('getPositive',)  #405 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #405 (line in Coconut source)
    def __eq__(self, other):  #405 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #405 (line in Coconut source)
    def __hash__(self):  #405 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #405 (line in Coconut source)
    if not TYPE_CHECKING:  #405 (line in Coconut source)
        getPositive: _coconut_typevar_A_17  #405 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #405 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #405 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #405 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #405 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #405 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #405 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #405 (line in Coconut source)

    @classmethod  #411 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #412 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #413 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #415 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #416 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #416 (line in Coconut source)

_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #419 (line in Coconut source)
if TYPE_CHECKING:  #419 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_18'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #419 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #419 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_18'):  #419 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #419 (line in Coconut source)
        @_coconut.property  #419 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_18':  #419 (line in Coconut source)
            raise _coconut.NotImplementedError()  #419 (line in Coconut source)
else:  #419 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_18')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #419 (line in Coconut source)
        __slots__ = ()  #419 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #419 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #422 (line in Coconut source)

    __slots__ = ()  #419 (line in Coconut source)
    _coconut_is_data = True  #419 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #419 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #419 (line in Coconut source)
    def __eq__(self, other):  #419 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #419 (line in Coconut source)
    def __hash__(self):  #419 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #419 (line in Coconut source)
    if not TYPE_CHECKING:  #419 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_18  #419 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #419 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #419 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #419 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #419 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #419 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #419 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #419 (line in Coconut source)

    @classmethod  #424 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #425 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #426 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #428 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #429 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #429 (line in Coconut source)

_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #432 (line in Coconut source)
if TYPE_CHECKING:  #432 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #432 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #432 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_19'):  #432 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #432 (line in Coconut source)
        @_coconut.property  #432 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_19':  #432 (line in Coconut source)
            raise _coconut.NotImplementedError()  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #432 (line in Coconut source)
        __slots__ = ()  #432 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #432 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #435 (line in Coconut source)

    __slots__ = ()  #432 (line in Coconut source)
    _coconut_is_data = True  #432 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #432 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #432 (line in Coconut source)
    def __eq__(self, other):  #432 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #432 (line in Coconut source)
    def __hash__(self):  #432 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #432 (line in Coconut source)
    if not TYPE_CHECKING:  #432 (line in Coconut source)
        getNonZero: _coconut_typevar_A_19  #432 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #432 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #432 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #432 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #432 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #432 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #432 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #432 (line in Coconut source)

    @classmethod  #437 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #438 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #439 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #441 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #442 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #442 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #445 (line in Coconut source)
if TYPE_CHECKING:  #445 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #445 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #445 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_20]'):  #445 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #445 (line in Coconut source)
        @_coconut.property  #445 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_20]':  #445 (line in Coconut source)
            raise _coconut.NotImplementedError()  #445 (line in Coconut source)
else:  #445 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #445 (line in Coconut source)
        __slots__ = ()  #445 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #445 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #449 (line in Coconut source)

    __slots__ = ()  #445 (line in Coconut source)
    _coconut_is_data = True  #445 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #445 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #445 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #445 (line in Coconut source)
    def __eq__(self, other):  #445 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #445 (line in Coconut source)
    def __hash__(self):  #445 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #445 (line in Coconut source)
    if not TYPE_CHECKING:  #445 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_20]  #445 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #445 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #445 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #445 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #445 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #445 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #445 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #445 (line in Coconut source)

    @classmethod  #451 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #452 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #453 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #455 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #456 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #456 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #462 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #476 (line in Coconut source)


    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #462 (line in Coconut source)
        args: T.Tuple[str, ...]  #462 (line in Coconut source)
        labels: T.Tuple[str, ...]  #462 (line in Coconut source)
        messages: T.Tuple[str, ...]  #462 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #462 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #462 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #462 (line in Coconut source)
        options: T.Dict[str, T.Any]  #462 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #462 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)
    def __new__(cls, ok: _coconut.typing.Optional[bool], args: T.Tuple[str, ...]=(), labels: T.Tuple[str, ...]=(), messages: T.Tuple[str, ...]=(), error: _coconut.typing.Optional[BaseException]=None, reason: _coconut.typing.Optional[str]=None, tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(), options: T.Dict[str, T.Any]={}, on_failure: T.Tuple[IO[T.Any], ...]=()):  #462 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #462 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #462 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #462 (line in Coconut source)

class Discard(Exception):  #479 (line in Coconut source)
    """What discard raises."""  #480 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #483 (line in Coconut source)
    __slots__ = ()  #483 (line in Coconut source)
    _coconut_is_data = True  #483 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #483 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
    def __eq__(self, other):  #483 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #483 (line in Coconut source)
    def __hash__(self):  #483 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        outcome: _Outcome  #483 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #483 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #483 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #483 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #483 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #483 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #483 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #486 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #490 (line in Coconut source)
    __slots__ = ()  #486 (line in Coconut source)
    _coconut_is_data = True  #486 (line in Coconut source)
    __match_args__ = ('rose',)  #486 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #486 (line in Coconut source)
    def __eq__(self, other):  #486 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #486 (line in Coconut source)
    def __hash__(self):  #486 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #486 (line in Coconut source)
    if not TYPE_CHECKING:  #486 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #486 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #486 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #486 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #486 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #486 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #486 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #486 (line in Coconut source)

    def __repr__(self) -> str:  #491 (line in Coconut source)
        return "<Property>"  #491 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #491 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #494 (line in Coconut source)
    return _Rose(_Outcome(ok))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #494 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #498 (line in Coconut source)
    try:  #499 (line in Coconut source)
        result = func()  #500 (line in Coconut source)
    except Discard:  #501 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #502 (line in Coconut source)
    except Exception as err:  #503 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #504 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #498 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #508 (line in Coconut source)
    import inspect  #509 (line in Coconut source)
    hints = T.get_type_hints(func)  #510 (line in Coconut source)
    return [hints.get(p.name, T.Any) for p in inspect.signature(func).parameters.values() if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #508 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def _function_property(func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()) -> Property:  #518 (line in Coconut source)
    if not types:  #521 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #521 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(arbitrary(types[0]), _coconut_partial(shrink, types[0]), lambda x: _function_property(func, types[1:], args + (x,)))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #518 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def property(prop: T.Any) -> Property:  #528 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None (success), or a function
    --  whose parameters are annotated with the types to generate; a
    --  function that raises (e.g. on a failed assert) fails
    """  #534 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #535 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #536 (line in Coconut source)
    if TYPE_CHECKING:  #536 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #536 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #536 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #536 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #536 (line in Coconut source)
            _coconut_case_match_check_0 = True  #536 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #536 (line in Coconut source)
        return prop  #537 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #538 (line in Coconut source)
        if TYPE_CHECKING:  #538 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #538 (line in Coconut source)
        _coconut_case_match_check_0 = True  #538 (line in Coconut source)
        if _coconut_case_match_check_0:  #538 (line in Coconut source)
            _coconut_case_match_check_0 = False  #538 (line in Coconut source)
            if not _coconut_case_match_check_0:  #538 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #538 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #538 (line in Coconut source)

            if not _coconut_case_match_check_0:  #538 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #538 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #538 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #538 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #539 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #540 (line in Coconut source)
        _coconut_case_match_check_0 = True  #540 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #540 (line in Coconut source)
            _coconut_case_match_check_0 = False  #540 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #540 (line in Coconut source)
            if TYPE_CHECKING:  #540 (line in Coconut source)
                assert callable(prop)  #540 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #541 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #535 (line in Coconut source)
        if TYPE_CHECKING:  #535 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #535 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None:  #535 (line in Coconut source)
                _coconut.match_already_handled()  #535 (line in Coconut source)
            else:  #535 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #535 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #535 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #528 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #545 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #545 (line in Coconut source)


def _rose_for(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, seed: int, x: T.Any,) -> _Rose:  #549 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #557 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #559 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda _coconut_where_rose_0: _with_arg(show_arg(x), _coconut_where_rose_0), _coconut_where_rose_0)  #561 (line in Coconut source)


    return _coconut_where_tagged_0._replace(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #549 (line in Coconut source)


def _for_all_rose(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, r: _random.Random) -> _Rose:  #564 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #573 (line in Coconut source)


    return _rose_for(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #564 (line in Coconut source)


def forAllShrinkShow(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #576 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #584 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #576 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def forAllShrink(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #588 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #588 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #597 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #597 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #605 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #605 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #609 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #609 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #613 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #613 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #617 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #617 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #621 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #625 (line in Coconut source)
    if cond:  #626 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #626 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #626 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #621 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #632 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #637 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #632 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #643 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #643 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #651 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #651 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #659 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #659 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #667 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #670 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #667 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #674 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #677 (line in Coconut source)
    if cond:  #678 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #678 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #681 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #681 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #688 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #688 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def once(prop: T.Any) -> Property:  #695 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #698 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #695 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #702 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #709 (line in Coconut source)


    return (_Rose(_Outcome(None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True, labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)), tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)), options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #702 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #712 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #716 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #712 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #720 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #722 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #720 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #725 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #729 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #730 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #725 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #736 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #749 (line in Coconut source)


    __slots__ = ()  #736 (line in Coconut source)
    _coconut_is_data = True  #736 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #736 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #736 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #736 (line in Coconut source)
    def __eq__(self, other):  #736 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #736 (line in Coconut source)
    def __hash__(self):  #736 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #736 (line in Coconut source)
    if not TYPE_CHECKING:  #736 (line in Coconut source)
        maxSuccess: int  #736 (line in Coconut source)
        maxDiscardRatio: int  #736 (line in Coconut source)
        maxSize: int  #736 (line in Coconut source)
        maxShrinks: int  #736 (line in Coconut source)
        chatty: bool  #736 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #736 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #736 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #736 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #736 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #736 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #736 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #736 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #736 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #736 (line in Coconut source)
    def __new__(cls, maxSuccess: int=100, maxDiscardRatio: int=10, maxSize: int=100, maxShrinks: int=1000, chatty: bool=True, seed: _coconut.typing.Optional[int]=None, replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #736 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #736 (line in Coconut source)
    if not TYPE_CHECKING:  #736 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #736 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #736 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #736 (line in Coconut source)

stdArgs = Args()  #752 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #755 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #758 (line in Coconut source)
    __slots__ = ()  #755 (line in Coconut source)
    if TYPE_CHECKING:  #755 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #755 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #755 (line in Coconut source)
    else:  #755 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #755 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #755 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #759 (line in Coconut source)
    __slots__ = ()  #759 (line in Coconut source)
    _coconut_is_data = True  #759 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #759 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #759 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #759 (line in Coconut source)
    def __eq__(self, other):  #759 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #759 (line in Coconut source)
    def __hash__(self):  #759 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #759 (line in Coconut source)
    if not TYPE_CHECKING:  #759 (line in Coconut source)
        numTests: int  #759 (line in Coconut source)
        labels: T.Dict[str, int]  #759 (line in Coconut source)
        output: str  #759 (line in Coconut source)
        numDiscarded: int  #759 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #759 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #759 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #759 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #759 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #759 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #759 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #759 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #759 (line in Coconut source)
    def __new__(cls, numTests: int, labels: T.Dict[str, int], output: str, numDiscarded: int=0, tables: T.Dict[str, T.Dict[str, int]]={}):  #759 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #759 (line in Coconut source)
    if not TYPE_CHECKING:  #759 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #759 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #759 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #759 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #766 (line in Coconut source)
    __slots__ = ()  #766 (line in Coconut source)
    _coconut_is_data = True  #766 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #766 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #766 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #766 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #766 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #766 (line in Coconut source)
    def __eq__(self, other):  #766 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #766 (line in Coconut source)
    def __hash__(self):  #766 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #766 (line in Coconut source)
    if not TYPE_CHECKING:  #766 (line in Coconut source)
        numTests: int  #766 (line in Coconut source)
        numDiscarded: int  #766 (line in Coconut source)
        output: str  #766 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #766 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #766 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #766 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #766 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #766 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #766 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #766 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #766 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #767 (line in Coconut source)
    __slots__ = ()  #767 (line in Coconut source)
    _coconut_is_data = True  #767 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #767 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #767 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #767 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #767 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #767 (line in Coconut source)
    def __eq__(self, other):  #767 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #767 (line in Coconut source)
    def __hash__(self):  #767 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #767 (line in Coconut source)
    if not TYPE_CHECKING:  #767 (line in Coconut source)
        numTests: int  #767 (line in Coconut source)
        numShrinks: int  #767 (line in Coconut source)
        failingTestCase: T.List[str]  #767 (line in Coconut source)
        reason: str  #767 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #767 (line in Coconut source)
        output: str  #767 (line in Coconut source)
        usedSeed: int  #767 (line in Coconut source)
        usedSize: int  #767 (line in Coconut source)
        numDiscarded: int  #767 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #767 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #767 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #767 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #767 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #767 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #767 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #767 (line in Coconut source)
    def __new__(cls, numTests: int, numShrinks: int, failingTestCase: T.List[str], reason: str, theException: _coconut.typing.Optional[BaseException], output: str, usedSeed: int=0, usedSize: int=0, numDiscarded: int=0):  #767 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #767 (line in Coconut source)
    if not TYPE_CHECKING:  #767 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #767 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #767 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #767 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #778 (line in Coconut source)
    __slots__ = ()  #778 (line in Coconut source)
    _coconut_is_data = True  #778 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #778 (line in Coconut source)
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
        output: str  #778 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #778 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #778 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #778 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #778 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #778 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #778 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #778 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #778 (line in Coconut source)


if TYPE_CHECKING:  #755 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #755 (line in Coconut source)
else:  #755 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #755 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #755 (line in Coconut source)
    Result = _coconut_union_Result  #755 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #781 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #784 (line in Coconut source)
    return (isinstance)(result, Success)  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #781 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #788 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #788 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #792 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #794 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #792 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #797 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #797 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #801 (line in Coconut source)
    return "{_coconut_format_0:.4g}%".format(_coconut_format_0=(100 * k / max(n, 1)))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #801 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #804 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #804 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #808 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in _by_frequency(labels)))  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #808 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #812 (line in Coconut source)
    return "".join(("\n\n{_coconut_format_0} ({_coconut_format_1} in total):".format(_coconut_format_0=(name), _coconut_format_1=(total)) + "".join(("\n{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(_percent(k, total)), _coconut_format_1=(value)) for value, k in _by_frequency(counts))) for name, counts in tables.items() for total in [sum(counts.values()),]))  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #812 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #822 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #830 (line in Coconut source)

    __slots__ = ()  #822 (line in Coconut source)
    _coconut_is_data = True  #822 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #822 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #822 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #822 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #822 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #822 (line in Coconut source)
    def __eq__(self, other):  #822 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #822 (line in Coconut source)
    def __hash__(self):  #822 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #822 (line in Coconut source)
    if not TYPE_CHECKING:  #822 (line in Coconut source)
        passed: int  #822 (line in Coconut source)
        discarded: int  #822 (line in Coconut source)
        labels: T.Dict[str, int]  #822 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #822 (line in Coconut source)
        options: T.Dict[str, T.Any]  #822 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #822 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #822 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #822 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #822 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #822 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #822 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #822 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #822 (line in Coconut source)
    def __new__(cls, passed: int=0, discarded: int=0, labels: T.Dict[str, int]={}, tables: T.Dict[str, T.Dict[str, int]]={}, options: T.Dict[str, T.Any]={}, result: _coconut.typing.Optional[Result]=None):  #822 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #822 (line in Coconut source)
    if not TYPE_CHECKING:  #822 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #822 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #822 (line in Coconut source)

    @_coconut_tco  #832 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #832 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #832 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #832 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #835 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #835 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #839 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #843 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #844 (line in Coconut source)
    _coconut_where_failed_0 = ident(_coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #845 (line in Coconut source)
    _coconut_where_reason_0 = (("Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #846 (line in Coconut source)
    _coconut_where_output_0 = ("*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test") + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):" + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #847 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(_coconut_where_tests_0, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #839 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #857 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #862 (line in Coconut source)


    __slots__ = ()  #857 (line in Coconut source)
    _coconut_is_data = True  #857 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #857 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #857 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #857 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #857 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #857 (line in Coconut source)
    def __eq__(self, other):  #857 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #857 (line in Coconut source)
    def __hash__(self):  #857 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #857 (line in Coconut source)
    if not TYPE_CHECKING:  #857 (line in Coconut source)
        certainty: int  #857 (line in Coconut source)
        tolerance: float  #857 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #857 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #857 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #857 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #857 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #857 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #857 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #857 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #857 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #865 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #868 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #869 (line in Coconut source)

    __slots__ = ()  #868 (line in Coconut source)
    _coconut_is_data = True  #868 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #868 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #868 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #868 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #868 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #868 (line in Coconut source)
    def __eq__(self, other):  #868 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #868 (line in Coconut source)
    def __hash__(self):  #868 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #868 (line in Coconut source)
    if not TYPE_CHECKING:  #868 (line in Coconut source)
        what: str  #868 (line in Coconut source)
        count: int  #868 (line in Coconut source)
        total: int  #868 (line in Coconut source)
        wanted: float  #868 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #868 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #868 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #868 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #868 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #868 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #868 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #868 (line in Coconut source)

    def bound(self, p: float) -> float:  #871 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #872 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #874 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #875 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #876 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #873 (line in Coconut source)


    def warning(self) -> str:  #878 (line in Coconut source)
        return "Only {_coconut_format_0} {_coconut_format_1}, but expected {_coconut_format_2:.4g}%".format(_coconut_format_0=(_percent(self.count, self.total)), _coconut_format_1=(self.what), _coconut_format_2=(self.wanted))  #878 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #878 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #881 (line in Coconut source)
    return [_Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted) for (table, value), wanted in run.options.get("cover", {}).items() for counts in [run.tables.get(table, {}),]]  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #881 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #890 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #891 (line in Coconut source)
    return "".join(("\n" + c.warning() for c in _coverage(run) if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #890 (line in Coconut source)


def _surely_covered(run: _Run) -> bool:  #899 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #902 (line in Coconut source)


    return _builtins.all((c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #899 (line in Coconut source)


def _passed(run: _Run) -> Result:  #905 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #906 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(("\n" + c.warning() for c in _coverage(run) if c.count < c.total * c.wanted / 100))  #916 (line in Coconut source)


    return Success(run.passed, dict(run.labels), "+++ OK, passed " + _plural(run.passed, "test") + ("." if not run.labels else ":" + _label_lines(run.labels, run.passed)) + _table_lines(run.tables) + _coconut_where_warnings_0, run.discarded, run.tables)  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #905 (line in Coconut source)


if TYPE_CHECKING:  #919 (line in Coconut source)
    @_coconut_tco  #919 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #919 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #919 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #919 (line in Coconut source)
else:  #919 (line in Coconut source)
    @_coconut_tco  #919 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #920 (line in Coconut source)
    def _enough_passed(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #919 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #919 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #919 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #919 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #919 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #919 (line in Coconut source)
        if TYPE_CHECKING:  #919 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #919 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #919 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #919 (line in Coconut source)
        if not _coconut_match_check_2:  #922 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #922 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #922 (line in Coconut source)
            if TYPE_CHECKING:  #922 (line in Coconut source)
                run = _coconut_sentinel  #922 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #922 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #922 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_34  #922 (line in Coconut source)
                if not _coconut_match_kwargs:  #922 (line in Coconut source)
                    _coconut_match_check_2 = True  #922 (line in Coconut source)
            if _coconut_match_check_2:  #922 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #922 (line in Coconut source)
                    run = _coconut_match_set_name_run  #922 (line in Coconut source)
            if _coconut_match_check_2 and not (not run.options.get("expect", True)):  #922 (line in Coconut source)
                _coconut_match_check_2 = False  #922 (line in Coconut source)

            if _coconut_match_check_2:  #922 (line in Coconut source)

                    if TYPE_CHECKING:  #922 (line in Coconut source)
                        assert not run.options.get("expect", True)  #922 (line in Coconut source)
                    return _coconut_tail_call_of(run.finish)(NoExpectedFailure(run.passed, "*** Failed! Passed {_coconut_format_0} (expected failure).".format(_coconut_format_0=(_plural(run.passed, 'test')))))  #922 (line in Coconut source)

        if not _coconut_match_check_2:  #925 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #925 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #925 (line in Coconut source)
            if TYPE_CHECKING:  #925 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #925 (line in Coconut source)
                run = _coconut_sentinel  #925 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #925 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #925 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_35  #925 (line in Coconut source)
                if not _coconut_match_kwargs:  #925 (line in Coconut source)
                    _coconut_match_check_2 = True  #925 (line in Coconut source)
            if _coconut_match_check_2:  #925 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #925 (line in Coconut source)
                    run = _coconut_match_set_name_run  #925 (line in Coconut source)
            if _coconut_match_check_2 and not ("checkCoverage" not in run.options):  #925 (line in Coconut source)
                _coconut_match_check_2 = False  #925 (line in Coconut source)

            if _coconut_match_check_2:  #925 (line in Coconut source)

                    if TYPE_CHECKING:  #925 (line in Coconut source)
                        assert "checkCoverage" not in run.options  #925 (line in Coconut source)
                    return _coconut_tail_call_of(run.finish)(_passed(run))  #925 (line in Coconut source)

        if not _coconut_match_check_2:  #926 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #926 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #926 (line in Coconut source)
            if TYPE_CHECKING:  #926 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #926 (line in Coconut source)
                run = _coconut_sentinel  #926 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #926 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #926 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_36  #926 (line in Coconut source)
                if not _coconut_match_kwargs:  #926 (line in Coconut source)
                    _coconut_match_check_2 = True  #926 (line in Coconut source)
            if _coconut_match_check_2:  #926 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #926 (line in Coconut source)
                    run = _coconut_match_set_name_run  #926 (line in Coconut source)
            if _coconut_match_check_2 and not (_not_covered(run)):  #926 (line in Coconut source)
                _coconut_match_check_2 = False  #926 (line in Coconut source)

            if _coconut_match_check_2:  #926 (line in Coconut source)

                    if TYPE_CHECKING:  #926 (line in Coconut source)
                        assert _not_covered(run)  #926 (line in Coconut source)
                    return _coconut_tail_call_of(run.finish)(Failure(run.passed, 0, [], "Insufficient coverage", None, "*** Failed! Insufficient coverage (after {_coconut_format_0}):".format(_coconut_format_0=(_plural(run.passed, 'test'))) + _not_covered(run)))  #926 (line in Coconut source)

        if not _coconut_match_check_2:  #936 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #936 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #936 (line in Coconut source)
            if TYPE_CHECKING:  #936 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #936 (line in Coconut source)
                run = _coconut_sentinel  #936 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #936 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #936 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37  #936 (line in Coconut source)
                if not _coconut_match_kwargs:  #936 (line in Coconut source)
                    _coconut_match_check_2 = True  #936 (line in Coconut source)
            if _coconut_match_check_2:  #936 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #936 (line in Coconut source)
                    run = _coconut_match_set_name_run  #936 (line in Coconut source)
            if _coconut_match_check_2 and not (_surely_covered(run)):  #936 (line in Coconut source)
                _coconut_match_check_2 = False  #936 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
            if _coconut_match_check_2:  #936 (line in Coconut source)

                    if TYPE_CHECKING:  #936 (line in Coconut source)
                        assert _surely_covered(run)  #936 (line in Coconut source)
                    return _coconut_tail_call_of(run.finish)(_passed(run))  #936 (line in Coconut source)


        if not _coconut_match_check_2:  #938 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #938 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #938 (line in Coconut source)
            if TYPE_CHECKING:  #938 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #938 (line in Coconut source)
                run = _coconut_sentinel  #938 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #938 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #938 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_38  #938 (line in Coconut source)
                if not _coconut_match_kwargs:  #938 (line in Coconut source)
                    _coconut_match_check_2 = True  #938 (line in Coconut source)
            if _coconut_match_check_2:  #938 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #938 (line in Coconut source)
                    run = _coconut_match_set_name_run  #938 (line in Coconut source)

            if _coconut_match_check_2:  #938 (line in Coconut source)

                    return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #938 (line in Coconut source)



        if _coconut_match_check_2 is False:  #919 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args)  #919 (line in Coconut source)




if TYPE_CHECKING:  #941 (line in Coconut source)
    @_coconut_tco  #941 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #941 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #941 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #941 (line in Coconut source)
else:  #941 (line in Coconut source)
    @_coconut_tco  #941 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #942 (line in Coconut source)
    def _test_once(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #941 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #941 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #941 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #941 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #941 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #941 (line in Coconut source)
        if TYPE_CHECKING:  #941 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #941 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #941 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #941 (line in Coconut source)
        if not _coconut_match_check_3:  #944 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #944 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #944 (line in Coconut source)
            if TYPE_CHECKING:  #944 (line in Coconut source)
                run = _coconut_sentinel  #944 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #944 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #944 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_39  #944 (line in Coconut source)
                if not _coconut_match_kwargs:  #944 (line in Coconut source)
                    _coconut_match_check_3 = True  #944 (line in Coconut source)
            if _coconut_match_check_3:  #944 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #944 (line in Coconut source)
                    run = _coconut_match_set_name_run  #944 (line in Coconut source)
            if _coconut_match_check_3 and not (run.passed >= run.options["maxSuccess"]):  #944 (line in Coconut source)
                _coconut_match_check_3 = False  #944 (line in Coconut source)

            if _coconut_match_check_3:  #944 (line in Coconut source)

                    if TYPE_CHECKING:  #944 (line in Coconut source)
                        assert run.passed >= run.options["maxSuccess"]  #944 (line in Coconut source)
                    return _coconut_tail_call_of(_enough_passed)(run)  #944 (line in Coconut source)

        if not _coconut_match_check_3:  #945 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #945 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #945 (line in Coconut source)
            if TYPE_CHECKING:  #945 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #945 (line in Coconut source)
                run = _coconut_sentinel  #945 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #945 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #945 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_40  #945 (line in Coconut source)
                if not _coconut_match_kwargs:  #945 (line in Coconut source)
                    _coconut_match_check_3 = True  #945 (line in Coconut source)
            if _coconut_match_check_3:  #945 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #945 (line in Coconut source)
                    run = _coconut_match_set_name_run  #945 (line in Coconut source)
            if _coconut_match_check_3 and not (run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]):  #945 (line in Coconut source)
                _coconut_match_check_3 = False  #945 (line in Coconut source)

            if _coconut_match_check_3:  #945 (line in Coconut source)

                    if TYPE_CHECKING:  #945 (line in Coconut source)
                        assert run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]  #945 (line in Coconut source)
                    return _coconut_tail_call_of(run.finish)(GaveUp(run.passed, run.discarded, "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(run.discarded) + " discarded tests."))  #945 (line in Coconut source)

        if not _coconut_match_check_3:  #954 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #954 (line in Coconut source)
            _coconut_match_set_name_rng = _coconut_sentinel  #954 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #954 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #954 (line in Coconut source)
            if TYPE_CHECKING:  #954 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #954 (line in Coconut source)
                rng = _coconut_sentinel  #954 (line in Coconut source)
                p = _coconut_sentinel  #954 (line in Coconut source)
                run = _coconut_sentinel  #954 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #954 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #954 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #954 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #954 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_41  #954 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_42  #954 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_43  #954 (line in Coconut source)
                if not _coconut_match_kwargs:  #954 (line in Coconut source)
                    _coconut_match_check_3 = True  #954 (line in Coconut source)
            if _coconut_match_check_3:  #954 (line in Coconut source)
                if _coconut_match_set_name_rng is not _coconut_sentinel:  #954 (line in Coconut source)
                    rng = _coconut_match_set_name_rng  #954 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #954 (line in Coconut source)
                    p = _coconut_match_set_name_p  #954 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #954 (line in Coconut source)
                    run = _coconut_match_set_name_run  #954 (line in Coconut source)

            if _coconut_match_check_3:  #954 (line in Coconut source)

                    max_size = run.options["maxSize"]  #955 (line in Coconut source)
                    size = min(max_size, (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #956 (line in Coconut source)
                    first = run.passed == run.discarded == 0  #957 (line in Coconut source)
                    used_seed, used_size = (run.options["replay"] if first and run.options["replay"] else (rng.getrandbits(64), size))  #958 (line in Coconut source)
                    rose = p.rose(used_size, _random.Random(used_seed))  #961 (line in Coconut source)
                    return _coconut_tail_call_of(_after_test)(rose, used_seed, used_size, run._replace(options=run.options | rose.outcome.options))  #962 (line in Coconut source)



        if _coconut_match_check_3 is False:  #941 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args)  #941 (line in Coconut source)




@_coconut_tco  #965 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #965 (line in Coconut source)
    outcome = rose.outcome  #966 (line in Coconut source)
    if run.options.get("verbose"):  #967 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[outcome.ok]  #968 (line in Coconut source)
        _builtins.print(shown + ":" + "".join(("\n" + line for line in outcome.args)) + "\n")  #969 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #970 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #971 (line in Coconut source)
    if TYPE_CHECKING:  #971 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #971 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #971 (line in Coconut source)
        _coconut_case_match_check_1 = True  #971 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #971 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #971 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #972 (line in Coconut source)
        if TYPE_CHECKING:  #972 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #972 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #972 (line in Coconut source)
            _coconut_case_match_check_1 = True  #972 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #972 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(passed=run.passed + 1, labels=_tally(run.labels, outcome.labels), tables=reduce(lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])}, outcome.tables, run.tables))  #972 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #981 (line in Coconut source)
        if TYPE_CHECKING:  #981 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #981 (line in Coconut source)
        _coconut_case_match_check_1 = True  #981 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #981 (line in Coconut source)
            _coconut_case_match_check_1 = False  #981 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #981 (line in Coconut source)
            if TYPE_CHECKING:  #981 (line in Coconut source)
                assert not run.options.get("expect", True)  #981 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(Success(run.passed + 1, {}, "+++ OK, failed as expected (after {_coconut_format_0}).".format(_coconut_format_0=(_plural(run.passed + 1, 'test'))), run.discarded))  #981 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #965 (line in Coconut source)


@_coconut_tco  #987 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #987 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result, (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None, iterate(_coconut_partial(_test_once, _random.Random(args.seed), property(prop)), _Run(options=args._asdict())))), (0))).result)  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #987 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #997 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #997 (line in Coconut source)


@_coconut_tco  #1001 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1001 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1004 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1005 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1001 (line in Coconut source)


@_coconut_tco  #1008 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1008 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1011 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1012 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1008 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1015 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1018 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1015 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1022 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1027 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1022 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #1031 (line in Coconut source)
    result = _check(args, prop)  #1032 (line in Coconut source)
    if not isSuccess(result):  #1033 (line in Coconut source)
        raise AssertionError(result.output)  #1034 (line in Coconut source)
    return ()  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1031 (line in Coconut source)


@_coconut_tco  #1038 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #1038 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1043 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1044 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1038 (line in Coconut source)


chooseInt = choose  #1051 (line in Coconut source)
chooseInteger = choose  #1052 (line in Coconut source)
chooseBoundedIntegral = choose  #1053 (line in Coconut source)


@_coconut_tco  #1056 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1056 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1059 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1060 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1061 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1056 (line in Coconut source)


def chooseAny(tp: T.Any) -> Gen[T.Any]:  #1064 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1068 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1069 (line in Coconut source)
    from prelude.System.Random import random  #1069 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1064 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1073 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_21]) -> Gen[_coconut_typevar_A_21]:  #1073 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1078 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1079 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1073 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1082 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1082 (line in Coconut source)

@_coconut_tco  #1082 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_22], func: _coconut.typing.Callable[[_coconut_typevar_A_22], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1082 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1086 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1087 (line in Coconut source)
        return bool(m)  #1087 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1087 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(lambda m: T.cast(T.Any, m).x, suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1082 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1090 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1090 (line in Coconut source)


@_coconut_tco  #1094 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1094 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1098 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1099 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1094 (line in Coconut source)


@_coconut_tco  #1102 (line in Coconut source)
def applyArbitrary3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any) -> Gen[T.Any]:  #1102 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1105 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1102 (line in Coconut source)


@_coconut_tco  #1109 (line in Coconut source)
def applyArbitrary4(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any, d: T.Any) -> Gen[T.Any]:  #1109 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1114 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1109 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1118 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_23]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_23]]:  #1118 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1122 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1118 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1126 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_24], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #1126 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1128 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1126 (line in Coconut source)


@_coconut_tco  #1127 (line in Coconut source)
def infiniteList(tp: T.Any=int) -> Gen[_coconut.typing.Iterable[T.Any]]:  #1131 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1134 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1131 (line in Coconut source)


@_coconut_tco  #1138 (line in Coconut source)
def orderedList(tp: T.Any=int) -> Gen[T.List[T.Any]]:  #1138 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1141 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1142 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1138 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1146 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1149 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1152 (line in Coconut source)


@_coconut_tco  #1155 (line in Coconut source)
def arbitraryBoundedEnum(tp: T.Any) -> Gen[T.Any]:  #1155 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1158 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1155 (line in Coconut source)


@_coconut_tco  #1162 (line in Coconut source)
def arbitraryBoundedIntegral(tp: T.Any) -> Gen[T.Any]:  #1162 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1166 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1162 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1170 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1170 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1170 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat((fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1174 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1177 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1180 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1186 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1189 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1192 (line in Coconut source)
    return []  #1193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1189 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1196 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1196 (line in Coconut source)

@_coconut_tco  #1196 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_25], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut.typing.Iterable[_coconut_typevar_A_25]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1196 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1200 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1196 (line in Coconut source)


@_coconut_tco  #1204 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #1204 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1208 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1204 (line in Coconut source)


@_coconut_tco  #1212 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1212 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1215 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1212 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1219 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1223 (line in Coconut source)
    return ((list)((takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()), enumFrom(minBound(type(x))))))  #1224 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1219 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1234 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1234 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_26, _coconut_typevar_B_3]):  #1234 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1241 (line in Coconut source)

    def __init__(self, known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])], default: T.Any, result_type: T.Any, choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None,) -> None:  #1243 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1250 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1251 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1252 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1253 (line in Coconut source)


    @classmethod  #1255 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1256 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1258 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1257 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1260 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1261 (line in Coconut source)
        if key not in self._known:  #1262 (line in Coconut source)
            if self._choose is None:  #1263 (line in Coconut source)
                return self._default  #1264 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1265 (line in Coconut source)
        return self._known[key][1]  #1266 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]]:  #1268 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1269 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((self._with({}, self._default),) if self._known else ()), lambda: (self._with(dict(entries), self._default) for entries in shrinkList(shrinkNothing, list(self._known.items()))), lambda: (self._with(self._known | {key: (args, z)}, self._default) for key, (args, y) in self._known.items() for z in shrink(self._result_type, y)), lambda: (self._with(self._known, z) for z in shrink(self._result_type, self._default))))))  #1270 (line in Coconut source)


    def _with(self, known: T.Mapping[str, T.Any], default: T.Any) -> Fun[_coconut_typevar_A_26, _coconut_typevar_B_3]:  #1284 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1284 (line in Coconut source)


    def __show__(self) -> str:  #1286 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(self._default) + "}"  #1287 (line in Coconut source)


    @_coconut_tco  #1291 (line in Coconut source)
    def __repr__(self) -> str:  #1291 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1291 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1291 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1294 (line in Coconut source)
    return lambda key: results.run(n, _random.Random("{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(seed), _coconut_format_1=(key))))  #1295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1294 (line in Coconut source)


@_coconut_tco  #1298 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1298 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1302 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1298 (line in Coconut source)


@_coconut_tco  #1306 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1306 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1309 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1306 (line in Coconut source)


@_coconut_tco  #1313 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1313 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1316 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1317 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1313 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1323 (line in Coconut source)
if TYPE_CHECKING:  #1323 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_27'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #1323 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1323 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_27'):  #1323 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1323 (line in Coconut source)
        @_coconut.property  #1323 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_27':  #1323 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1323 (line in Coconut source)
else:  #1323 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_27')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #1323 (line in Coconut source)
        __slots__ = ()  #1323 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #1323 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1326 (line in Coconut source)

    __slots__ = ()  #1323 (line in Coconut source)
    _coconut_is_data = True  #1323 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1323 (line in Coconut source)
    def __eq__(self, other):  #1323 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1323 (line in Coconut source)
    def __hash__(self):  #1323 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1323 (line in Coconut source)
    if not TYPE_CHECKING:  #1323 (line in Coconut source)
        getNegative: _coconut_typevar_A_27  #1323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1323 (line in Coconut source)

    @classmethod  #1328 (line in Coconut source)
    @_coconut_tco  #1329 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1329 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1330 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1332 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, self.getNegative) if y < 0)  #1333 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1333 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1336 (line in Coconut source)
if TYPE_CHECKING:  #1336 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1336 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1336 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_28'):  #1336 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1336 (line in Coconut source)
        @_coconut.property  #1336 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_28':  #1336 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1336 (line in Coconut source)
else:  #1336 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1336 (line in Coconut source)
        __slots__ = ()  #1336 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_28], _coconut.typing.Generic[_coconut_typevar_A_28]):  #1336 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1339 (line in Coconut source)

    __slots__ = ()  #1336 (line in Coconut source)
    _coconut_is_data = True  #1336 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1336 (line in Coconut source)
    def __eq__(self, other):  #1336 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1336 (line in Coconut source)
    def __hash__(self):  #1336 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1336 (line in Coconut source)
    if not TYPE_CHECKING:  #1336 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_28  #1336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1336 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1336 (line in Coconut source)

    @classmethod  #1341 (line in Coconut source)
    @_coconut_tco  #1342 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1342 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1343 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1345 (line in Coconut source)
        return (NonPositive(y) for y in shrink(tp, self.getNonPositive) if y <= 0)  #1346 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1346 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1349 (line in Coconut source)
if TYPE_CHECKING:  #1349 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #1349 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1349 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_29'):  #1349 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1349 (line in Coconut source)
        @_coconut.property  #1349 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_29':  #1349 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1349 (line in Coconut source)
else:  #1349 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #1349 (line in Coconut source)
        __slots__ = ()  #1349 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #1349 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1353 (line in Coconut source)

    __slots__ = ()  #1349 (line in Coconut source)
    _coconut_is_data = True  #1349 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1349 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1349 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1349 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1349 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1349 (line in Coconut source)
    def __eq__(self, other):  #1349 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1349 (line in Coconut source)
    def __hash__(self):  #1349 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1349 (line in Coconut source)
    if not TYPE_CHECKING:  #1349 (line in Coconut source)
        getBlind: _coconut_typevar_A_29  #1349 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1349 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1349 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1349 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1349 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1349 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1349 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1349 (line in Coconut source)

    @classmethod  #1355 (line in Coconut source)
    @_coconut_tco  #1356 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1356 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1356 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1358 (line in Coconut source)
        return []  #1358 (line in Coconut source)


    def __show__(self) -> str:  #1360 (line in Coconut source)
        return "(*)"  #1360 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1360 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1363 (line in Coconut source)
if TYPE_CHECKING:  #1363 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_30'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #1363 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1363 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_30'):  #1363 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1363 (line in Coconut source)
        @_coconut.property  #1363 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_30':  #1363 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1363 (line in Coconut source)
else:  #1363 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_30')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #1363 (line in Coconut source)
        __slots__ = ()  #1363 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_30], _coconut.typing.Generic[_coconut_typevar_A_30]):  #1363 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1367 (line in Coconut source)

    __slots__ = ()  #1363 (line in Coconut source)
    _coconut_is_data = True  #1363 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1363 (line in Coconut source)
    def __eq__(self, other):  #1363 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1363 (line in Coconut source)
    def __hash__(self):  #1363 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1363 (line in Coconut source)
    if not TYPE_CHECKING:  #1363 (line in Coconut source)
        getFixed: _coconut_typevar_A_30  #1363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1363 (line in Coconut source)

    @classmethod  #1369 (line in Coconut source)
    @_coconut_tco  #1370 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1370 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1370 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1372 (line in Coconut source)
        return []  #1372 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1372 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1375 (line in Coconut source)
if TYPE_CHECKING:  #1375 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_31]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_31]):  #1375 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1375 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_31]'):  #1375 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1375 (line in Coconut source)
        @_coconut.property  #1375 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_31]':  #1375 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1375 (line in Coconut source)
else:  #1375 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_31]')]), _coconut.typing.Generic[_coconut_typevar_A_31]):  #1375 (line in Coconut source)
        __slots__ = ()  #1375 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_31], _coconut.typing.Generic[_coconut_typevar_A_31]):  #1375 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1378 (line in Coconut source)

    __slots__ = ()  #1375 (line in Coconut source)
    _coconut_is_data = True  #1375 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1375 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1375 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1375 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1375 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1375 (line in Coconut source)
    def __eq__(self, other):  #1375 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1375 (line in Coconut source)
    def __hash__(self):  #1375 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1375 (line in Coconut source)
    if not TYPE_CHECKING:  #1375 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_31]  #1375 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1375 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1375 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1375 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1375 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1375 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1375 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1375 (line in Coconut source)

    @classmethod  #1380 (line in Coconut source)
    @_coconut_tco  #1381 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1381 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(OrderedList, orderedList(tp))  #1381 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1383 (line in Coconut source)
        return (OrderedList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered) if ys == sorted(ys))  #1384 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1384 (line in Coconut source)

SortedList = OrderedList  #1387 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #1390 (line in Coconut source)
if TYPE_CHECKING:  #1390 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_32'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #1390 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1390 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_32'):  #1390 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1390 (line in Coconut source)
        @_coconut.property  #1390 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_32':  #1390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1390 (line in Coconut source)
else:  #1390 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_32')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #1390 (line in Coconut source)
        __slots__ = ()  #1390 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_32], _coconut.typing.Generic[_coconut_typevar_A_32]):  #1390 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1394 (line in Coconut source)

    __slots__ = ()  #1390 (line in Coconut source)
    _coconut_is_data = True  #1390 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1390 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1390 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1390 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1390 (line in Coconut source)
    def __eq__(self, other):  #1390 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1390 (line in Coconut source)
    def __hash__(self):  #1390 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1390 (line in Coconut source)
    if not TYPE_CHECKING:  #1390 (line in Coconut source)
        getLarge: _coconut_typevar_A_32  #1390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1390 (line in Coconut source)

    @classmethod  #1396 (line in Coconut source)
    @_coconut_tco  #1397 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1397 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Large, choose((-(2**63), 2**63 - 1)))  #1397 (line in Coconut source)


    @_coconut_tco  #1399 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1399 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1399 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1399 (line in Coconut source)

_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1402 (line in Coconut source)
if TYPE_CHECKING:  #1402 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_33'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_33]):  #1402 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1402 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_33'):  #1402 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1402 (line in Coconut source)
        @_coconut.property  #1402 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_33':  #1402 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1402 (line in Coconut source)
else:  #1402 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_33')]), _coconut.typing.Generic[_coconut_typevar_A_33]):  #1402 (line in Coconut source)
        __slots__ = ()  #1402 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_33], _coconut.typing.Generic[_coconut_typevar_A_33]):  #1402 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1406 (line in Coconut source)

    __slots__ = ()  #1402 (line in Coconut source)
    _coconut_is_data = True  #1402 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1402 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1402 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1402 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1402 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1402 (line in Coconut source)
    def __eq__(self, other):  #1402 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1402 (line in Coconut source)
    def __hash__(self):  #1402 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1402 (line in Coconut source)
    if not TYPE_CHECKING:  #1402 (line in Coconut source)
        getSmall: _coconut_typevar_A_33  #1402 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1402 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1402 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1402 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1402 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1402 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1402 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1402 (line in Coconut source)

    @classmethod  #1408 (line in Coconut source)
    @_coconut_tco  #1409 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1409 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1409 (line in Coconut source)


    @_coconut_tco  #1411 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1411 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1411 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1411 (line in Coconut source)

_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1414 (line in Coconut source)
if TYPE_CHECKING:  #1414 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_34'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #1414 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1414 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_34'):  #1414 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1414 (line in Coconut source)
        @_coconut.property  #1414 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_34':  #1414 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1414 (line in Coconut source)
else:  #1414 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_34')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #1414 (line in Coconut source)
        __slots__ = ()  #1414 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_34], _coconut.typing.Generic[_coconut_typevar_A_34]):  #1414 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1418 (line in Coconut source)

    __slots__ = ()  #1414 (line in Coconut source)
    _coconut_is_data = True  #1414 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1414 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1414 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1414 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1414 (line in Coconut source)
    def __eq__(self, other):  #1414 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1414 (line in Coconut source)
    def __hash__(self):  #1414 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1414 (line in Coconut source)
    if not TYPE_CHECKING:  #1414 (line in Coconut source)
        getShrink2: _coconut_typevar_A_34  #1414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1414 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1414 (line in Coconut source)

    @classmethod  #1420 (line in Coconut source)
    @_coconut_tco  #1421 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1421 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1421 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1423 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y)))))  #1424 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1424 (line in Coconut source)

_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1427 (line in Coconut source)
if TYPE_CHECKING:  #1427 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_35]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_35]):  #1427 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1427 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_35]', shown: 'int'):  #1427 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1427 (line in Coconut source)
        @_coconut.property  #1427 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_35]':  #1427 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1427 (line in Coconut source)
        @_coconut.property  #1427 (line in Coconut source)
        def shown(self) -> 'int':  #1427 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1427 (line in Coconut source)
else:  #1427 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_35]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_35]):  #1427 (line in Coconut source)
        __slots__ = ()  #1427 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_35], _coconut.typing.Generic[_coconut_typevar_A_35]):  #1427 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1431 (line in Coconut source)

    __slots__ = ()  #1427 (line in Coconut source)
    _coconut_is_data = True  #1427 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1427 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1427 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1427 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1427 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1427 (line in Coconut source)
    def __eq__(self, other):  #1427 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1427 (line in Coconut source)
    def __hash__(self):  #1427 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1427 (line in Coconut source)
    if not TYPE_CHECKING:  #1427 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35]  #1427 (line in Coconut source)
        shown: int  #1427 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1427 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1427 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1427 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1427 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1427 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1427 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1427 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_35], shown: int=10):  #1427 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1427 (line in Coconut source)
    if not TYPE_CHECKING:  #1427 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1427 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1427 (line in Coconut source)

    @classmethod  #1433 (line in Coconut source)
    @_coconut_tco  #1434 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1434 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(InfiniteList, infiniteList(tp))  #1434 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1436 (line in Coconut source)
        return []  #1436 (line in Coconut source)


    def __show__(self) -> str:  #1438 (line in Coconut source)
        return show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ..."  #1438 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1438 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1441 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1444 (line in Coconut source)

    __slots__ = ()  #1441 (line in Coconut source)
    _coconut_is_data = True  #1441 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1441 (line in Coconut source)
    def __eq__(self, other):  #1441 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1441 (line in Coconut source)
    def __hash__(self):  #1441 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1441 (line in Coconut source)
    if not TYPE_CHECKING:  #1441 (line in Coconut source)
        getASCIIString: str  #1441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1441 (line in Coconut source)

    @classmethod  #1446 (line in Coconut source)
    @_coconut_tco  #1447 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1447 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (ASCIIString, 0, False)), listOf(arbitraryASCIIChar))  #1447 (line in Coconut source)


    @_coconut_tco  #1449 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1449 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1449 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1449 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1452 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1455 (line in Coconut source)

    __slots__ = ()  #1452 (line in Coconut source)
    _coconut_is_data = True  #1452 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1452 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1452 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1452 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1452 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1452 (line in Coconut source)
    def __eq__(self, other):  #1452 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1452 (line in Coconut source)
    def __hash__(self):  #1452 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1452 (line in Coconut source)
    if not TYPE_CHECKING:  #1452 (line in Coconut source)
        getUnicodeString: str  #1452 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1452 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1452 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1452 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1452 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1452 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1452 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1452 (line in Coconut source)

    @classmethod  #1457 (line in Coconut source)
    @_coconut_tco  #1458 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1458 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (UnicodeString, 0, False)), listOf(arbitraryUnicodeChar))  #1458 (line in Coconut source)


    @_coconut_tco  #1460 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1460 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1460 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1460 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1463 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1466 (line in Coconut source)

    __slots__ = ()  #1463 (line in Coconut source)
    _coconut_is_data = True  #1463 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1463 (line in Coconut source)
    def __eq__(self, other):  #1463 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1463 (line in Coconut source)
    def __hash__(self):  #1463 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1463 (line in Coconut source)
    if not TYPE_CHECKING:  #1463 (line in Coconut source)
        getPrintableString: str  #1463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1463 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1463 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1463 (line in Coconut source)

    @classmethod  #1468 (line in Coconut source)
    @_coconut_tco  #1469 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1469 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (PrintableString, 0, False)), listOf(arbitraryPrintableChar))  #1469 (line in Coconut source)


    @_coconut_tco  #1471 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1471 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(PrintableString, shrink(str, self.getPrintableString))  #1471 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1471 (line in Coconut source)

def discard() -> T.NoReturn:  #1479 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1483 (line in Coconut source)
    raise Discard()  #1484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1479 (line in Coconut source)


@_coconut_tco  #1487 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1487 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1490 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1487 (line in Coconut source)


@_coconut_tco  #1494 (line in Coconut source)
def forAllShrinkBlind(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1494 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1498 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(args=o.args[1:]), forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1494 (line in Coconut source)


@_coconut_tco  #1502 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1502 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1505 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1502 (line in Coconut source)


@_coconut_tco  #1509 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1509 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1513 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1509 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1517 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1522 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1523 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1517 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1527 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1531 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1527 (line in Coconut source)


idempotentIOProperty = ioProperty  #1535 (line in Coconut source)


@_coconut_tco  #1538 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1538 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1542 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1538 (line in Coconut source)


withNumTests = withMaxSuccess  #1546 (line in Coconut source)


@_coconut_tco  #1549 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1549 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1552 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1549 (line in Coconut source)


@_coconut_tco  #1556 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1556 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1559 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1556 (line in Coconut source)


@_coconut_tco  #1563 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1563 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1566 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1563 (line in Coconut source)


@_coconut_tco  #1570 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1570 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1574 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1570 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1578 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1581 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1578 (line in Coconut source)


@_coconut_tco  #1585 (line in Coconut source)
def _within(microseconds: int, prop: T.Any, late: _Rose, n: int, r: _random.Random) -> _Rose:  #1585 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(late, ident, unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1585 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1589 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1594 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(_Outcome(False, reason="Timeout of {_coconut_format_0} microseconds exceeded.".format(_coconut_format_0=(microseconds))))))  #1595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1589 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1600 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1604 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1600 (line in Coconut source)


@_coconut_tco  #1608 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1608 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1612 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1608 (line in Coconut source)


@_coconut_tco  #1616 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1616 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1620 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1616 (line in Coconut source)


@_coconut_tco  #1624 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1624 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1628 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1624 (line in Coconut source)


@_coconut_tco  #1632 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1632 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {"cover": o.options.get("cover", {}) | wanted}), prop)  #1633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1632 (line in Coconut source)


@_coconut_tco  #1636 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1636 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1641 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1636 (line in Coconut source)


@_coconut_tco  #1645 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1645 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1649 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1645 (line in Coconut source)


@_coconut_tco  #1653 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1653 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1656 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1653 (line in Coconut source)


@_coconut_tco  #1660 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1660 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1665 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1660 (line in Coconut source)


@_coconut_tco  #1669 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1669 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1673 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" /= " if x != y else " == ") + show(y), x != y)  #1674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1669 (line in Coconut source)


@_coconut_tco  #1677 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1677 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1680 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1677 (line in Coconut source)


@_coconut_tco  #1684 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1684 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1687 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1684 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1691 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1695 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1691 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1703 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1704 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1705 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1706 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1712 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1712 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1715 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1712 (line in Coconut source)


@_coconut_tco  #1719 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1719 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1722 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1719 (line in Coconut source)


@_coconut_tco  #1726 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1726 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1729 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1726 (line in Coconut source)


@_coconut_tco  #1733 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1733 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1737 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1733 (line in Coconut source)


if TYPE_CHECKING:  #1741 (line in Coconut source)
    @_coconut_tco  #1741 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1741 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1741 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1741 (line in Coconut source)
else:  #1741 (line in Coconut source)
    @_coconut_tco  #1741 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #1745 (line in Coconut source)
    def recheck(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1741 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1741 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1741 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #1741 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #1741 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1741 (line in Coconut source)
        if TYPE_CHECKING:  #1741 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1741 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1741 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1741 (line in Coconut source)
        if not _coconut_match_check_4:  #1747 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1747 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #1747 (line in Coconut source)
            _coconut_match_set_name_prop = _coconut_sentinel  #1747 (line in Coconut source)
            if TYPE_CHECKING:  #1747 (line in Coconut source)
                result = _coconut_sentinel  #1747 (line in Coconut source)
                prop = _coconut_sentinel  #1747 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1747 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #1747 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1747 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_44, Failure):  #1747 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_44  #1747 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_45  #1747 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1747 (line in Coconut source)
                        _coconut_match_check_4 = True  #1747 (line in Coconut source)
            if _coconut_match_check_4:  #1747 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #1747 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1747 (line in Coconut source)
                if _coconut_match_set_name_prop is not _coconut_sentinel:  #1747 (line in Coconut source)
                    prop = _coconut_match_set_name_prop  #1747 (line in Coconut source)

            if _coconut_match_check_4:  #1747 (line in Coconut source)

                    return _coconut_tail_call_of(quickCheckWith)(stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #1747 (line in Coconut source)

        if not _coconut_match_check_4:  #1750 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1750 (line in Coconut source)
            _coconut_match_set_name_prop = _coconut_sentinel  #1750 (line in Coconut source)
            if TYPE_CHECKING:  #1750 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1750 (line in Coconut source)
                prop = _coconut_sentinel  #1750 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1750 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1750 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_46  #1750 (line in Coconut source)
                if not _coconut_match_kwargs:  #1750 (line in Coconut source)
                    _coconut_match_check_4 = True  #1750 (line in Coconut source)
            if _coconut_match_check_4:  #1750 (line in Coconut source)
                if _coconut_match_set_name_prop is not _coconut_sentinel:  #1750 (line in Coconut source)
                    prop = _coconut_match_set_name_prop  #1750 (line in Coconut source)

            if _coconut_match_check_4:  #1750 (line in Coconut source)

                    return _coconut_tail_call_of(quickCheck)(prop)  #1750 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1741 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args)  #1741 (line in Coconut source)




@_coconut_tco  #1753 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #1753 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #1756 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: [_builtins.print(line) for line in _labelled_examples(args, property(prop))]))  #1757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #1753 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #1760 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #1766 (line in Coconut source)
    _coconut_where_roses_2 = [prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1) for i in range(args.maxSuccess)]  #1767 (line in Coconut source)
    _coconut_where_examples_0 = {name: rose for rose in reversed(_coconut_where_roses_2) if rose.outcome.ok for name in rose.outcome.labels}  #1768 (line in Coconut source)


    return ["*** Found example of {_coconut_format_0}".format(_coconut_format_0=(name)) + "".join(("\n" + line for line in smallest.outcome.args)) + "\n" for name, rose in _coconut_where_examples_0.items() for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #1761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #1760 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #1771 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #1772 (line in Coconut source)
    def _coconut_where_step_0(_coconut_where_r_0: T.Any) -> T.Any:  #1773 (line in Coconut source)
        return next((c for c in _coconut_where_r_0.children() if c.outcome.ok and name in c.outcome.labels), None)  #1774 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, {"T": lambda: T})  #1774 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #1773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #1771 (line in Coconut source)


@_coconut_tco  #1773 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #1779 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #1783 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #1784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #1779 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #1787 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #1792 (line in Coconut source)
    return [(name, property(x)) for name, x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items() if name.startswith("prop_")]  #1793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #1787 (line in Coconut source)


@_coconut_tco  #1799 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1799 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #1804 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, prop) for name, prop in allProperties(module)]))  #1805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #1799 (line in Coconut source)


@_coconut_tco  #1808 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #1808 (line in Coconut source)
    _builtins.print("=== {_coconut_format_0} ===".format(_coconut_format_0=(name)))  #1809 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #1810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #1808 (line in Coconut source)


@_coconut_tco  #1813 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1813 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #1816 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, verbose(prop)) for name, prop in allProperties(module)]))  #1817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #1813 (line in Coconut source)


__all__ = ["Gen", "asGen", "choose", "elements", "oneof", "frequency", "sized", "getSize", "resize", "scale", "vectorOf", "listOf", "listOf1", "suchThat", "suchThatMaybe", "sublistOf", "shuffle", "generate", "sample_", "sample", "arbitrary", "vector", "shrinkIntegral", "shrinkList", "shrink", "Positive", "NonNegative", "NonZero", "NonEmptyList", "Property", "property", "forAllShrinkShow", "forAllShrink", "forAll", "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d", "counterexample", "label", "collect", "classify", "noShrinking", "withMaxSuccess", "once", "conjoin", "disjoin", "Args", "stdArgs", "Result", "Success", "GaveUp", "Failure", "isSuccess", "quickCheckWithResult", "quickCheckResult", "quickCheckWith", "quickCheck", "assertProperty", "chooseInt", "chooseInteger", "chooseEnum", "chooseBoundedIntegral", "chooseAny", "growingElements", "suchThatMap", "applyArbitrary2", "applyArbitrary3", "applyArbitrary4", "infiniteListOf", "infiniteList", "orderedList", "arbitrarySizedIntegral", "arbitrarySizedNatural", "arbitrarySizedFractional", "arbitraryBoundedEnum", "arbitraryBoundedIntegral", "arbitraryUnicodeChar", "arbitraryASCIIChar", "arbitraryPrintableChar", "genericShrink", "shrinkNothing", "shrinkMap", "shrinkMapBy", "shrinkRealFrac", "shrinkBoundedEnum", "Fun", "applyFun", "applyFun2", "applyFun3", "Negative", "NonPositive", "Blind", "Fixed", "OrderedList", "SortedList", "Large", "Small", "Shrink2", "InfiniteList", "ASCIIString", "UnicodeString", "PrintableString", "Discard", "discard", "forAllShow", "forAllBlind", "forAllShrinkBlind", "shrinking", "total", "ioProperty", "idempotentIOProperty", "verbose", "withNumTests", "withDiscardRatio", "withMaxSize", "withMaxShrinks", "within", "discardAfter", "again", "mapSize", "whenFail", "expectFailure", "tabulate", "cover", "coverTable", "Confidence", "stdConfidence", "checkCoverage", "checkCoverageWith", "notEqual", "bothProperties", "eitherProperty", "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e", "NoExpectedFailure", "recheck", "verboseCheck", "verboseCheckWith", "verboseCheckResult", "verboseCheckWithResult", "labelledExamples", "labelledExamplesWith", "quickCheckAll", "verboseCheckAll", "allProperties"]  #1820 (line in Coconut source)
