#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x838342d6

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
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
from prelude.typevars import TypeForm  #36 (line in Coconut source)
from prelude.util import type_parts  #37 (line in Coconut source)
from prelude.util import field_types  #37 (line in Coconut source)
from prelude.util import _union_variants  #37 (line in Coconut source)
from prelude.base.classes import Monadic  #38 (line in Coconut source)
from prelude.base.classes import asActionOf  #38 (line in Coconut source)
from prelude.base.classes import fmap  #38 (line in Coconut source)
from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.types import maybe  #39 (line in Coconut source)
from prelude.base.show import show  #40 (line in Coconut source)
from prelude.base.io import IO  #41 (line in Coconut source)
from prelude.base.io import unIO  #41 (line in Coconut source)
from prelude.base.enum import minBound  #42 (line in Coconut source)
from prelude.base.enum import maxBound  #42 (line in Coconut source)
from prelude.base.enum import enumFrom  #42 (line in Coconut source)
from prelude.base.foldable import find  #43 (line in Coconut source)
from prelude.System.Timeout import timeout as _timeout  #44 (line in Coconut source)


# Generators:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.Tuple['_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('run',)  #50 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class Gen(_coconut_data_fields_Gen[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #54 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('run',)  #50 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        run: _coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    @staticmethod  #55 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #56 (line in Coconut source)
        return Gen(const(x))  #56 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Gen:  #58 (line in Coconut source)
        return Gen(lambda n, r: func(self.run(n, r)))  #59 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Gen[_coconut_typevar_B_0]]) -> Gen[_coconut_typevar_B_0]:  #61 (line in Coconut source)
        return Gen(lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return "<Gen>"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #64 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def asGen(g: Gen[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #67 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, Gen.__pure__(None))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #67 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #75 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #79 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #81 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #75 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #84 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #87 (line in Coconut source)
    return Gen(lambda _, r: r.choice(xs))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)

def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #91 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #94 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choice(gens)).run(n, r))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #91 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #98 (line in Coconut source)

def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #98 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #102 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #98 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #106 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #109 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #110 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #106 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #117 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #117 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #120 (line in Coconut source)
    return Gen(lambda _, r: g.run(n, r))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #117 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #124 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #124 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #127 (line in Coconut source)
    return Gen(lambda n, r: g.run(func(n), r))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #124 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #131 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #131 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #134 (line in Coconut source)
    return Gen(lambda n, r: [g.run(n, r) for _ in range(k)])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #131 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #138 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #138 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #142 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #138 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #146 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #146 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #150 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #146 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #154 (line in Coconut source)
    return (  #155 (line in Coconut source)
        (next)(  #159 (line in Coconut source)
        (filter)(pred,  #158 (line in Coconut source)
        (fmap)(lambda k: g.run(k, r),  #157 (line in Coconut source)
        iterate(lambda k: k + 1, n)))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #154 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #163 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #163 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #167 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #163 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #171 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #171 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #175 (line in Coconut source)
    return Gen(lambda n, r: find(pred, map(lambda k: g.run(k, r), range(n, 2 * n + 20))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #171 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #179 (line in Coconut source)

def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #179 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #182 (line in Coconut source)
    return Gen(lambda _, r: [x for x in xs if r.random() < 0.5])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #179 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #186 (line in Coconut source)

def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #186 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #189 (line in Coconut source)
    return Gen(lambda _, r: r.sample(list(xs), len(xs)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #186 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def generate(g: Gen[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #193 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #193 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def sample_(g: Gen[_coconut_typevar_A_16]) -> IO[T.List[_coconut_typevar_A_16]]:  #201 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #201 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #209 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #209 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def sample(g: Gen[T.Any]) -> IO[Unit]:  #213 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #218 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #213 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #227 (line in Coconut source)
    if r.random() < 0.9:  #228 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #228 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #227 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _mentions(tp: T.Any, owner: T.Any) -> bool:  #231 (line in Coconut source)
    """Whether a field of type tp can hold an owner."""  #232 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #234 (line in Coconut source)


    if _coconut_where_origin_0 is owner:  #233 (line in Coconut source)
        return True  #233 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(((_mentions)(arg, owner) for arg in _coconut_where_args_0))  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #231 (line in Coconut source)


def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #237 (line in Coconut source)
    """A cls, which is owner or a variant of it, with smaller sizes for the fields that are (or contain) owners."""  #238 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #240 (line in Coconut source)
    _coconut_where_field_0 = lambda tp: _arbitrary_inside(*type_parts(tp), tp) if (_mentions)(tp, owner) else arbitrary(tp)  #241 (line in Coconut source)


    return Gen(lambda n, r: cls(*(_coconut_where_field_0(tp).run(n, r) for tp in _coconut_where_types_0)))  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #237 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _arbitrary_inside(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #244 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #244 (line in Coconut source)

        _coconut_case_item_0 = origin  #250 (line in Coconut source)
        _coconut_case_item_1 = args  #250 (line in Coconut source)
        if _coconut.bool():  #250 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #250 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #250 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #250 (line in Coconut source)
            _coconut_case_elem_tp_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #250 (line in Coconut source)
            return _sharing(_coconut_case_elem_tp_0, tuple)  #250 (line in Coconut source)
        _coconut_case_item_3 = args  #251 (line in Coconut source)
        if _coconut.bool():  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #251 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #251 (line in Coconut source)
            _coconut_case_origin_0 = origin  #251 (line in Coconut source)
            _coconut_case_elem_tp_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            if _coconut_case_origin_0 in (list, _abc.Sequence, _abc.Iterable):  #251 (line in Coconut source)
                return _sharing(_coconut_case_elem_tp_1, list)  #251 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_case_args_0 = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping) and _coconut_case_args_0:  # type: ignore  #252 (line in Coconut source)
            return _sharing(tuple[_coconut_case_args_0], dict)  # type: ignore  #252 (line in Coconut source)
        return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #253 (line in Coconut source)


else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #248 (line in Coconut source)
    def _arbitrary_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #244 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if not _coconut_match_check_0:  #250 (line in Coconut source)
            if _coconut_match_args_len == 3:  #250 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #250 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #250 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] == Ellipsis):  #250 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_0[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #250 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #250 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)

                return _coconut_tail_call_of(_sharing)(elem_tp, tuple)  #250 (line in Coconut source)

        if not _coconut_match_check_0:  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #251 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #251 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[1])  #251 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) >= 1:  #251 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_1[0]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #251 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #251 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #251 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(elem_tp, list)  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_0 = False  #251 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #252 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #252 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #252 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #252 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #252 (line in Coconut source)
                if origin in (dict, _abc.Mapping) and args:  # type: ignore  #252 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(tuple[args], dict)  # type: ignore  #252 (line in Coconut source)
                else:  # type: ignore  #252 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #252 (line in Coconut source)

        if not _coconut_match_check_0:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #253 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #253 (line in Coconut source)

                return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #253 (line in Coconut source)



        if _coconut_match_check_0 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_inside:', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




def _sharing(elem_tp: T.Any, build: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Gen:  #256 (line in Coconut source)
    return Gen(lambda n, r: (lambda k: build([arbitrary(elem_tp).run((n - 1) // k, r) for _ in range(k)]))(r.randint(0, n)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sharing)  #256 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #260 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #261 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #263 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #264 (line in Coconut source)
    _coconut_where_simple_0 = [  #265 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #266 (line in Coconut source)
        if not _builtins.any(((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #267 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #260 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def arbitrary(tp: TypeForm[_coconut_typevar_A_17]=int) -> Gen[_coconut_typevar_A_17]:  #271 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #279 (line in Coconut source)
    _load_instances()  #281 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #282 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_1, _coconut_where_args_1, tp)  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #271 (line in Coconut source)


@memoize()  #285 (line in Coconut source)
def _load_instances() -> None:  #286 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #287 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_instances)  #285 (line in Coconut source)


if TYPE_CHECKING:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #291 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #291 (line in Coconut source)

        _coconut_case_origin_2 = origin  #294 (line in Coconut source)
        if (defines)(_coconut_case_origin_2, "__arbitrary__"):  #294 (line in Coconut source)
            return method(_coconut_case_origin_2, "__arbitrary__")(*args)  #294 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #295 (line in Coconut source)
        if _coconut_case_origin_3 is T.Any or _coconut_case_origin_3 is int:  #295 (line in Coconut source)
            return Gen(lambda n, r: r.randint(-n, n))  #295 (line in Coconut source)
        _coconut_case_item_4 = origin  #296 (line in Coconut source)
        if _coconut.bool():  #296 (line in Coconut source)
            return Gen(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #296 (line in Coconut source)
        _coconut_case_item_5 = origin  #297 (line in Coconut source)
        if _coconut.bool():  #297 (line in Coconut source)
            return Gen(lambda _, r: r.random() < 0.5)  #297 (line in Coconut source)
        _coconut_case_item_6 = origin  #298 (line in Coconut source)
        if _coconut.bool():  #298 (line in Coconut source)
            return Gen(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #298 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #299 (line in Coconut source)
        _coconut_case_tp_0 = tp  #299 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_0 is None:  #299 (line in Coconut source)
            return Gen.__pure__(None)  #299 (line in Coconut source)
        if _coconut.bool():  #300 (line in Coconut source)
            return oneof([arbitrary(a) for a in args])  #300 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_7 = origin  #302 (line in Coconut source)
        _coconut_case_item_8 = args  #302 (line in Coconut source)
        if _coconut.bool():  #302 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #302 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #302 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            elem_tp = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #302 (line in Coconut source)
        _coconut_case_item_10 = origin  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #303 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #304 (line in Coconut source)
        if _coconut_case_origin_5 in (list, _abc.Sequence, _abc.Iterable):  #304 (line in Coconut source)
            return listOf(  #304 (line in Coconut source)
                arbitrary(args[0] if args else int))  #305 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #307 (line in Coconut source)
        if _coconut_case_origin_6 in (frozenset, set, _abc.Set):  #307 (line in Coconut source)
            return (fmap)(_coconut_case_origin_6 if  #307 (line in Coconut source)
                _coconut_case_origin_6 in (frozenset, set) else frozenset,  #308 (line in Coconut source)
                listOf(arbitrary(args[0] if args else int)))  #307 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  # type: ignore  #310 (line in Coconut source)
        if _coconut_case_origin_7 in (dict, _abc.Mapping):  # type: ignore  #310 (line in Coconut source)
            return ((fmap)(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int]))))  # type: ignore  #310 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #313 (line in Coconut source)
        if _coconut_case_origin_8 is Maybe or _coconut_case_origin_8 is Just:  #313 (line in Coconut source)
            return frequency(  #313 (line in Coconut source)
                [(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #314 (line in Coconut source)
        _coconut_case_item_11 = origin  #316 (line in Coconut source)
        if _coconut.bool():  #316 (line in Coconut source)
            return oneof([  #316 (line in Coconut source)
                    (fmap)(Left,  #318 (line in Coconut source)
                    arbitrary(args[  #319 (line in Coconut source)
                    0] if args else int)),  #318 (line in Coconut source)
                    (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #319 (line in Coconut source)
        if _coconut.bool():  #322 (line in Coconut source)
            return Fun.__arbitrary__(*(args or (int, int)))  #322 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #323 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_9, "_fields"):  #323 (line in Coconut source)
            return _arbitrary_data(_coconut_case_origin_9, args, _coconut_case_origin_9)  #323 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #324 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_10, type) and _union_variants(_coconut_case_origin_10):  #324 (line in Coconut source)
            return _arbitrary_union(_coconut_case_origin_10, args)  #324 (line in Coconut source)
        raise TypeError("no Arbitrary instance for " + repr(tp))  #326 (line in Coconut source)


else:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #292 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #291 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #291 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #291 (line in Coconut source)
        if not _coconut_match_check_1:  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #294 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #294 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #294 (line in Coconut source)
                args = _coconut_match_set_name_args  #294 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #294 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #294 (line in Coconut source)
                else:  #294 (line in Coconut source)
                    _coconut_match_check_1 = False  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #295 (line in Coconut source)
                if origin is T.Any or origin is int:  #295 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #295 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_1 = False  #295 (line in Coconut source)

        if not _coconut_match_check_1:  #296 (line in Coconut source)
            if _coconut_match_args_len == 3:  #296 (line in Coconut source)
                if _coconut_match_args[0] == float:  #296 (line in Coconut source)
                    if not _coconut_match_kwargs:  #296 (line in Coconut source)
                        _coconut_match_check_1 = True  #296 (line in Coconut source)
            if _coconut_match_check_1:  #296 (line in Coconut source)

                return Gen(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #296 (line in Coconut source)

        if not _coconut_match_check_1:  #297 (line in Coconut source)
            if _coconut_match_args_len == 3:  #297 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #297 (line in Coconut source)
                    if not _coconut_match_kwargs:  #297 (line in Coconut source)
                        _coconut_match_check_1 = True  #297 (line in Coconut source)
            if _coconut_match_check_1:  #297 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #297 (line in Coconut source)

        if not _coconut_match_check_1:  #298 (line in Coconut source)
            if _coconut_match_args_len == 3:  #298 (line in Coconut source)
                if _coconut_match_args[0] == str:  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_1 = True  #298 (line in Coconut source)
            if _coconut_match_check_1:  #298 (line in Coconut source)

                return Gen(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #298 (line in Coconut source)

        if not _coconut_match_check_1:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #299 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_1 = True  #299 (line in Coconut source)
            if _coconut_match_check_1:  #299 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #299 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #299 (line in Coconut source)
                if origin is type(None) or tp is None:  #299 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #299 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut_match_check_1 = False  #299 (line in Coconut source)

        if not _coconut_match_check_1:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #300 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #300 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #300 (line in Coconut source)
                    if not _coconut_match_kwargs:  #300 (line in Coconut source)
                        _coconut_match_check_1 = True  #300 (line in Coconut source)
            if _coconut_match_check_1:  #300 (line in Coconut source)
                args = _coconut_match_set_name_args  #300 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #300 (line in Coconut source)


        if not _coconut_match_check_1:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 3:  #302 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #302 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[1] == Ellipsis):  #302 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_4[0]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #302 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #302 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #302 (line in Coconut source)

        if not _coconut_match_check_1:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #303 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_1 = True  #303 (line in Coconut source)
            if _coconut_match_check_1:  #303 (line in Coconut source)
                args = _coconut_match_set_name_args  #303 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #303 (line in Coconut source)

        if not _coconut_match_check_1:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #304 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #304 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_1 = True  #304 (line in Coconut source)
            if _coconut_match_check_1:  #304 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #304 (line in Coconut source)
                args = _coconut_match_set_name_args  #304 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #304 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #304 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #305 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    _coconut_match_check_1 = False  #304 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #307 (line in Coconut source)
                args = _coconut_match_set_name_args  #307 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #307 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #307 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #308 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_1 = False  #307 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #310 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #310 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #310 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #310 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #310 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #310 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #310 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #310 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #310 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #310 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  # type: ignore  #310 (line in Coconut source)
                else:  # type: ignore  #310 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #310 (line in Coconut source)

        if not _coconut_match_check_1:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #313 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_1 = True  #313 (line in Coconut source)
            if _coconut_match_check_1:  #313 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #313 (line in Coconut source)
                args = _coconut_match_set_name_args  #313 (line in Coconut source)
                if origin is Maybe or origin is Just:  #313 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)(  #313 (line in Coconut source)
                        [(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #314 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_1 = False  #313 (line in Coconut source)

        if not _coconut_match_check_1:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #316 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_1 = True  #316 (line in Coconut source)
            if _coconut_match_check_1:  #316 (line in Coconut source)
                args = _coconut_match_set_name_args  #316 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #316 (line in Coconut source)
                        [(fmap)(Left,  #318 (line in Coconut source)
                        arbitrary(args[  #319 (line in Coconut source)
                        0] if args else int)),  #318 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #319 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #322 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)
                args = _coconut_match_set_name_args  #322 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #322 (line in Coconut source)

        if not _coconut_match_check_1:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #323 (line in Coconut source)
                args = _coconut_match_set_name_args  #323 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #323 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut_match_check_1 = False  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #324 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #324 (line in Coconut source)
                if not _coconut_match_kwargs:  #324 (line in Coconut source)
                    _coconut_match_check_1 = True  #324 (line in Coconut source)
            if _coconut_match_check_1:  #324 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #324 (line in Coconut source)
                args = _coconut_match_set_name_args  #324 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #324 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #324 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    _coconut_match_check_1 = False  #324 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #325 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #325 (line in Coconut source)
                if not _coconut_match_kwargs:  #325 (line in Coconut source)
                    _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #325 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #326 (line in Coconut source)



        if _coconut_match_check_1 is False:  #291 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)




_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def vector(tp: TypeForm[_coconut_typevar_A_18], k: int) -> Gen[T.List[_coconut_typevar_A_18]]:  #329 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #329 (line in Coconut source)


def _quot2(i: int) -> int:  #336 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #336 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #340 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #344 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #340 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #348 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #350 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #351 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #352 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #353 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #348 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #357 (line in Coconut source)
    if (isinstance)(xs, str):  #358 (line in Coconut source)
        return y  #358 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #357 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #361 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #366 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #368 (line in Coconut source)
    _coconut_where_removals_0 = (  #369 (line in Coconut source)
        xs[:i] + xs[i + k:]  #370 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #371 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #372 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #374 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #375 (line in Coconut source)
        for i, x in enumerate(xs)  #376 (line in Coconut source)
        for y in shrink_elem(x))  #377 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #361 (line in Coconut source)


def _shrink_tuple(  #381 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]  #382 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #383 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #381 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #387 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def shrink(tp: T.Any, x: _coconut_typevar_A_19) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #387 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #391 (line in Coconut source)
    _load_instances()  #393 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #394 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_2, _coconut_where_args_2, x)  #392 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #387 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #397 (line in Coconut source)
        """shrink, given tp's origin and args."""  #397 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        _coconut_case_x_0 = x  #400 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__shrink__"):  #400 (line in Coconut source)
            return method(_coconut_case_x_0, "__shrink__")(*args)  #400 (line in Coconut source)
        _coconut_case_item_12 = origin  #401 (line in Coconut source)
        if _coconut.bool():  #401 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #401 (line in Coconut source)
            return [False,] if _coconut_case_x_1 else []  #401 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #402 (line in Coconut source)
        _coconut_case_origin_11 = origin  #402 (line in Coconut source)
        if _coconut_case_origin_11 is int or _coconut_case_origin_11 is T.Any and (isinstance)(_coconut_case_x_2, int):  #402 (line in Coconut source)
            return ([] if (isinstance)(_coconut_case_x_2, bool) else shrinkIntegral(_coconut_case_x_2))  #403 (line in Coconut source)
        _coconut_case_item_13 = origin  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #405 (line in Coconut source)
            return _shrink_float(_coconut_case_x_3)  #405 (line in Coconut source)
        _coconut_case_item_14 = origin  #406 (line in Coconut source)
        if _coconut.bool():  #406 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #406 (line in Coconut source)
            return shrinkList(lambda c: ["a",] if c != "a" else [], _coconut_case_x_4)  #406 (line in Coconut source)
        if _coconut.bool():  #407 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #407 (line in Coconut source)
            return next((shrink(a, _coconut_case_x_5) for a in args if _matches(a, _coconut_case_x_5)), [])  #407 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_15 = origin  #409 (line in Coconut source)
        _coconut_case_item_16 = args  #409 (line in Coconut source)
        if _coconut.bool():  #409 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #409 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #409 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #409 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #409 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #409 (line in Coconut source)
            return shrinkList(_coconut_partial(shrink, elem_tp), _coconut_case_x_6)  #409 (line in Coconut source)
        _coconut_case_item_18 = origin  #410 (line in Coconut source)
        if _coconut.bool():  #410 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #410 (line in Coconut source)
            return _shrink_tuple([_coconut_partial(shrink, a) for a in args], _coconut_case_x_7)  #410 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #411 (line in Coconut source)
        _coconut_case_origin_12 = origin  #411 (line in Coconut source)
        if _coconut_case_origin_12 in (list, _abc.Sequence, _abc.Iterable):  #411 (line in Coconut source)
            return shrinkList(  #411 (line in Coconut source)
                _coconut_partial(shrink, args[0] if args else int), _coconut_case_x_8)  #412 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #414 (line in Coconut source)
        _coconut_case_origin_13 = origin  #414 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #414 (line in Coconut source)
            return ((fmap)(type(_coconut_case_x_9), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(_coconut_case_x_9, key=repr))))  #415 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #417 (line in Coconut source)
        _coconut_case_origin_14 = origin  #417 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #417 (line in Coconut source)
            return ((fmap)(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(_coconut_case_x_10.items()))))  #418 (line in Coconut source)
        _coconut_case_item_19 = x  #420 (line in Coconut source)
        if _coconut.bool():  #420 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Just)  #420 (line in Coconut source)
            _coconut_case_origin_15 = origin  #420 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(_coconut_case_item_19)[0]  #420 (line in Coconut source)
            if _coconut_case_origin_15 is Maybe or _coconut_case_origin_15 is Just:  #420 (line in Coconut source)
                return [nothing,] + [  #420 (line in Coconut source)
                    Just(z) for z in shrink(args[0] if args else int, _coconut_case_y_0)]  #421 (line in Coconut source)
        _coconut_case_item_20 = origin  #423 (line in Coconut source)
        _coconut_case_item_21 = x  #423 (line in Coconut source)
        if _coconut.bool():  #423 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, Left)  #423 (line in Coconut source)
            l = _coconut.fields_of(Left)(_coconut_case_item_21)[0]  #423 (line in Coconut source)
            return [Left(z) for z in shrink(args[0] if args else int, l)]  #423 (line in Coconut source)
        _coconut_case_item_22 = origin  #424 (line in Coconut source)
        _coconut_case_item_23 = x  #424 (line in Coconut source)
        if _coconut.bool():  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Right)  #424 (line in Coconut source)
            r = _coconut.fields_of(Right)(_coconut_case_item_23)[0]  #424 (line in Coconut source)
            return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #424 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_x_11 = _coconut_sentinel  #425 (line in Coconut source)
        if (hasattr)(_coconut_case_x_11, "_fields") and (isinstance)(_coconut_case_x_11, _coconut_case_origin_16):  #425 (line in Coconut source)
            _coconut_where_fields_0 = tuple((getattr(_coconut_case_x_11, name) for name in _coconut_case_x_11._fields))  #429 (line in Coconut source)
            _coconut_where_types_1 = (tuple)(field_types(type(_coconut_case_x_11), args, _coconut_case_origin_16).values())  #430 (line in Coconut source)
            return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is _coconut_case_origin_16),  #426 (line in Coconut source)
                lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(_coconut_case_x_11))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #427 (line in Coconut source)

        return []  #431 (line in Coconut source)


else:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #398 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)
        """shrink, given tp's origin and args."""  #397 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #397 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #397 (line in Coconut source)
        if not _coconut_match_check_2:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #400 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #400 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #400 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #400 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_6  #400 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #400 (line in Coconut source)
                if not _coconut_match_kwargs:  #400 (line in Coconut source)
                    _coconut_match_check_2 = True  #400 (line in Coconut source)
            if _coconut_match_check_2:  #400 (line in Coconut source)
                args = _coconut_match_set_name_args  #400 (line in Coconut source)
                x = _coconut_match_set_name_x  #400 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #400 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #400 (line in Coconut source)
                else:  #400 (line in Coconut source)
                    _coconut_match_check_2 = False  #400 (line in Coconut source)

        if not _coconut_match_check_2:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #401 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #401 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_2 = True  #401 (line in Coconut source)
            if _coconut_match_check_2:  #401 (line in Coconut source)
                x = _coconut_match_set_name_x  #401 (line in Coconut source)

                return [False,] if x else []  #401 (line in Coconut source)

        if not _coconut_match_check_2:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #402 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_2 = True  #402 (line in Coconut source)
            if _coconut_match_check_2:  #402 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #402 (line in Coconut source)
                x = _coconut_match_set_name_x  #402 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #402 (line in Coconut source)

                    if (isinstance)(x, bool):  #403 (line in Coconut source)
                        return []  #403 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #403 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut_match_check_2 = False  #402 (line in Coconut source)

        if not _coconut_match_check_2:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                if _coconut_match_args[0] == float:  #405 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #405 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_2 = True  #405 (line in Coconut source)
            if _coconut_match_check_2:  #405 (line in Coconut source)
                x = _coconut_match_set_name_x  #405 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #405 (line in Coconut source)

        if not _coconut_match_check_2:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                if _coconut_match_args[0] == str:  #406 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #406 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #406 (line in Coconut source)
                    if not _coconut_match_kwargs:  #406 (line in Coconut source)
                        _coconut_match_check_2 = True  #406 (line in Coconut source)
            if _coconut_match_check_2:  #406 (line in Coconut source)
                x = _coconut_match_set_name_x  #406 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #406 (line in Coconut source)

        if not _coconut_match_check_2:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #407 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #407 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #407 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_12  #407 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_2 = True  #407 (line in Coconut source)
            if _coconut_match_check_2:  #407 (line in Coconut source)
                args = _coconut_match_set_name_args  #407 (line in Coconut source)
                x = _coconut_match_set_name_x  #407 (line in Coconut source)

                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #407 (line in Coconut source)


        if not _coconut_match_check_2:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #409 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #409 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #409 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2) and (_coconut_match_temp_14[1] == Ellipsis):  #409 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_14[0]  #409 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_2 = True  #409 (line in Coconut source)
            if _coconut_match_check_2:  #409 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #409 (line in Coconut source)
                x = _coconut_match_set_name_x  #409 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #409 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #409 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #409 (line in Coconut source)

        if not _coconut_match_check_2:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #410 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #410 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #410 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_16  #410 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #410 (line in Coconut source)
                    if not _coconut_match_kwargs:  #410 (line in Coconut source)
                        _coconut_match_check_2 = True  #410 (line in Coconut source)
            if _coconut_match_check_2:  #410 (line in Coconut source)
                args = _coconut_match_set_name_args  #410 (line in Coconut source)
                x = _coconut_match_set_name_x  #410 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #410 (line in Coconut source)

        if not _coconut_match_check_2:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #411 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #411 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #411 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #411 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #411 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_2 = True  #411 (line in Coconut source)
            if _coconut_match_check_2:  #411 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #411 (line in Coconut source)
                args = _coconut_match_set_name_args  #411 (line in Coconut source)
                x = _coconut_match_set_name_x  #411 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #411 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #411 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #412 (line in Coconut source)
                else:  #411 (line in Coconut source)
                    _coconut_match_check_2 = False  #411 (line in Coconut source)

        if not _coconut_match_check_2:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #414 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #414 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #414 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #414 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_21  #414 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_22  #414 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #414 (line in Coconut source)
                if not _coconut_match_kwargs:  #414 (line in Coconut source)
                    _coconut_match_check_2 = True  #414 (line in Coconut source)
            if _coconut_match_check_2:  #414 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #414 (line in Coconut source)
                args = _coconut_match_set_name_args  #414 (line in Coconut source)
                x = _coconut_match_set_name_x  #414 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #414 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #415 (line in Coconut source)
                else:  #414 (line in Coconut source)
                    _coconut_match_check_2 = False  #414 (line in Coconut source)

        if not _coconut_match_check_2:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #417 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #417 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #417 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_24  #417 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_25  #417 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #417 (line in Coconut source)
                if not _coconut_match_kwargs:  #417 (line in Coconut source)
                    _coconut_match_check_2 = True  #417 (line in Coconut source)
            if _coconut_match_check_2:  #417 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #417 (line in Coconut source)
                args = _coconut_match_set_name_args  #417 (line in Coconut source)
                x = _coconut_match_set_name_x  #417 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #417 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #418 (line in Coconut source)
                else:  #417 (line in Coconut source)
                    _coconut_match_check_2 = False  #417 (line in Coconut source)

        if not _coconut_match_check_2:  #420 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #420 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #420 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #420 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #420 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just):  #420 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #420 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28[0]  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_2 = True  #420 (line in Coconut source)
            if _coconut_match_check_2:  #420 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #420 (line in Coconut source)
                args = _coconut_match_set_name_args  #420 (line in Coconut source)
                y = _coconut_match_set_name_y  #420 (line in Coconut source)
                if origin is Maybe or origin is Just:  #420 (line in Coconut source)

                    return [nothing,] + [  #420 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #421 (line in Coconut source)
                else:  #420 (line in Coconut source)
                    _coconut_match_check_2 = False  #420 (line in Coconut source)

        if not _coconut_match_check_2:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #423 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #423 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2]  #423 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Left):  #423 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Left, 'Left', 1)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #423 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_30[0]  #423 (line in Coconut source)
                            if not _coconut_match_kwargs:  #423 (line in Coconut source)
                                _coconut_match_check_2 = True  #423 (line in Coconut source)
            if _coconut_match_check_2:  #423 (line in Coconut source)
                args = _coconut_match_set_name_args  #423 (line in Coconut source)
                l = _coconut_match_set_name_l  #423 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #423 (line in Coconut source)

        if not _coconut_match_check_2:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #424 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #424 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #424 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2]  #424 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Right):  #424 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #424 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_32[0]  #424 (line in Coconut source)
                            if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                _coconut_match_check_2 = True  #424 (line in Coconut source)
            if _coconut_match_check_2:  #424 (line in Coconut source)
                args = _coconut_match_set_name_args  #424 (line in Coconut source)
                r = _coconut_match_set_name_r  #424 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #424 (line in Coconut source)

        if not _coconut_match_check_2:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #425 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #425 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #425 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_33  #425 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_34  #425 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_2 = True  #425 (line in Coconut source)
            if _coconut_match_check_2:  #425 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #425 (line in Coconut source)
                args = _coconut_match_set_name_args  #425 (line in Coconut source)
                x = _coconut_match_set_name_x  #425 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #425 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #429 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #430 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #426 (line in Coconut source)
                        lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #427 (line in Coconut source)

                else:  #425 (line in Coconut source)
                    _coconut_match_check_2 = False  #425 (line in Coconut source)

        if not _coconut_match_check_2:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 3:  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_2 = True  #431 (line in Coconut source)
            if _coconut_match_check_2:  #431 (line in Coconut source)

                return []  #431 (line in Coconut source)



        if _coconut_match_check_2 is False:  #397 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args, _coconut_match_kwargs)  #397 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #434 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #435 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #434 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #441 (line in Coconut source)
if TYPE_CHECKING:  #441 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_20'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #441 (line in Coconut source)
        __match_args__ = ('getPositive',)  #441 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_20'):  #441 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #441 (line in Coconut source)
        @_coconut.property  #441 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_20':  #441 (line in Coconut source)
            raise _coconut.NotImplementedError()  #441 (line in Coconut source)
else:  #441 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_20')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #441 (line in Coconut source)
        __slots__ = ()  #441 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #441 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #445 (line in Coconut source)

    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ('getPositive',)  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        getPositive: _coconut_typevar_A_20  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)

    @classmethod  #447 (line in Coconut source)
    @_coconut_tco  #448 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #448 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #449 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #451 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, T.cast(T.Any, self.getPositive)) if y > 0)  #452 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #452 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #455 (line in Coconut source)
if TYPE_CHECKING:  #455 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_21'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #455 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #455 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_21'):  #455 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #455 (line in Coconut source)
        @_coconut.property  #455 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_21':  #455 (line in Coconut source)
            raise _coconut.NotImplementedError()  #455 (line in Coconut source)
else:  #455 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_21')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #455 (line in Coconut source)
        __slots__ = ()  #455 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_21], _coconut.typing.Generic[_coconut_typevar_A_21]):  #455 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #458 (line in Coconut source)

    __slots__ = ()  #455 (line in Coconut source)
    _coconut_is_data = True  #455 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #455 (line in Coconut source)
    def __eq__(self, other):  #455 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #455 (line in Coconut source)
    def __hash__(self):  #455 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #455 (line in Coconut source)
    if not TYPE_CHECKING:  #455 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_21  #455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #455 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #455 (line in Coconut source)

    @classmethod  #460 (line in Coconut source)
    @_coconut_tco  #461 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #461 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #462 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #464 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, T.cast(T.Any, self.getNonNegative)) if y >= 0)  #465 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #465 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #468 (line in Coconut source)
if TYPE_CHECKING:  #468 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_22'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #468 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #468 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_22'):  #468 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #468 (line in Coconut source)
        @_coconut.property  #468 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_22':  #468 (line in Coconut source)
            raise _coconut.NotImplementedError()  #468 (line in Coconut source)
else:  #468 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_22')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #468 (line in Coconut source)
        __slots__ = ()  #468 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_22], _coconut.typing.Generic[_coconut_typevar_A_22]):  #468 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #471 (line in Coconut source)

    __slots__ = ()  #468 (line in Coconut source)
    _coconut_is_data = True  #468 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #468 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
    def __eq__(self, other):  #468 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #468 (line in Coconut source)
    def __hash__(self):  #468 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        getNonZero: _coconut_typevar_A_22  #468 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #468 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #468 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #468 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)

    @classmethod  #473 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #474 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #475 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #477 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #478 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #478 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #481 (line in Coconut source)
if TYPE_CHECKING:  #481 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #481 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #481 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_23]'):  #481 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #481 (line in Coconut source)
        @_coconut.property  #481 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_23]':  #481 (line in Coconut source)
            raise _coconut.NotImplementedError()  #481 (line in Coconut source)
else:  #481 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #481 (line in Coconut source)
        __slots__ = ()  #481 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #481 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #485 (line in Coconut source)

    __slots__ = ()  #481 (line in Coconut source)
    _coconut_is_data = True  #481 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #481 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #481 (line in Coconut source)
    def __eq__(self, other):  #481 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #481 (line in Coconut source)
    def __hash__(self):  #481 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #481 (line in Coconut source)
    if not TYPE_CHECKING:  #481 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_23]  #481 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #481 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #481 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #481 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #481 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #481 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #481 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #481 (line in Coconut source)

    @classmethod  #487 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #488 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #489 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #491 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #492 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #492 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #498 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #512 (line in Coconut source)


    __slots__ = ()  #498 (line in Coconut source)
    _coconut_is_data = True  #498 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #498 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #498 (line in Coconut source)
    def __eq__(self, other):  #498 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #498 (line in Coconut source)
    def __hash__(self):  #498 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #498 (line in Coconut source)
    if not TYPE_CHECKING:  #498 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #498 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]  #498 (line in Coconut source)
        labels: T.Tuple[str, ...]  #498 (line in Coconut source)
        messages: T.Tuple[str, ...]  #498 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #498 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #498 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #498 (line in Coconut source)
        options: T.Dict[str, T.Any]  #498 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #498 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #498 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #498 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #498 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #498 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #498 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #498 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #498 (line in Coconut source)
    def __new__(cls,  #498 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #499 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]=(),  #500 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #501 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #502 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #503 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #504 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #505 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #506 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #507 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #498 (line in Coconut source)
    if not TYPE_CHECKING:  #498 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #498 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #498 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #498 (line in Coconut source)

class Discard(Exception):  #515 (line in Coconut source)
    """What discard raises."""  #516 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #519 (line in Coconut source)
    __slots__ = ()  #519 (line in Coconut source)
    _coconut_is_data = True  #519 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #519 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
    def __eq__(self, other):  #519 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #519 (line in Coconut source)
    def __hash__(self):  #519 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        outcome: _Outcome  #519 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #519 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #519 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #519 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #519 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #519 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #519 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #522 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #526 (line in Coconut source)
    __slots__ = ()  #522 (line in Coconut source)
    _coconut_is_data = True  #522 (line in Coconut source)
    __match_args__ = ('rose',)  #522 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #522 (line in Coconut source)
    def __eq__(self, other):  #522 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #522 (line in Coconut source)
    def __hash__(self):  #522 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #522 (line in Coconut source)
    if not TYPE_CHECKING:  #522 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #522 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #522 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #522 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #522 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #522 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #522 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #522 (line in Coconut source)

    def __repr__(self) -> str:  #527 (line in Coconut source)
        return "<Property>"  #527 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #527 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #530 (line in Coconut source)
    return _Rose(_Outcome(ok))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #530 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #534 (line in Coconut source)
    try:  #535 (line in Coconut source)
        result = func()  #536 (line in Coconut source)
    except Discard:  #537 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #538 (line in Coconut source)
    except Exception as err:  #539 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #540 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #534 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #544 (line in Coconut source)
    import inspect  #545 (line in Coconut source)
    hints = T.get_type_hints(func)  #546 (line in Coconut source)
    return [  #547 (line in Coconut source)
        hints.get(p.name, T.Any)  #548 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #549 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #544 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def _function_property(  #554 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()  #555 (line in Coconut source)
    ) -> Property:  #556 (line in Coconut source)
    if not types:  #557 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #557 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #557 (line in Coconut source)
        arbitrary(types[0]),  #558 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #559 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #554 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def property(prop: T.Any) -> Property:  #564 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #571 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #572 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #573 (line in Coconut source)
    if TYPE_CHECKING:  #573 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #573 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #573 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #573 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #573 (line in Coconut source)
            _coconut_case_match_check_0 = True  #573 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #573 (line in Coconut source)
        if TYPE_CHECKING:  #573 (line in Coconut source)
            try: assert _coconut.isinstance(prop, Property)  #573 (line in Coconut source)
            finally: pass  #573 (line in Coconut source)
        return prop  #574 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #575 (line in Coconut source)
        if TYPE_CHECKING:  #575 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #575 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, Property)  #575 (line in Coconut source)
            finally: pass  #575 (line in Coconut source)
        _coconut_case_match_check_0 = True  #575 (line in Coconut source)
        if _coconut_case_match_check_0:  #575 (line in Coconut source)
            _coconut_case_match_check_0 = False  #575 (line in Coconut source)
            if not _coconut_case_match_check_0:  #575 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #575 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #575 (line in Coconut source)

            if not _coconut_case_match_check_0:  #575 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #575 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #575 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #575 (line in Coconut source)
            if TYPE_CHECKING:  #575 (line in Coconut source)
                try: assert _coconut.isinstance(prop, bool) or prop is None  #575 (line in Coconut source)
                finally: pass  #575 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #576 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #577 (line in Coconut source)
        if TYPE_CHECKING:  #577 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #577 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, bool) and prop is not None  #577 (line in Coconut source)
            finally: pass  #577 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #577 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut_matched_fields  #577 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #577 (line in Coconut source)
                _coconut_case_match_check_0 = True  #577 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #577 (line in Coconut source)
            if TYPE_CHECKING:  #577 (line in Coconut source)
                try: assert _coconut.isinstance(prop, IO)  #577 (line in Coconut source)
                finally: pass  #577 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #578 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #579 (line in Coconut source)
        if TYPE_CHECKING:  #579 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #579 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #579 (line in Coconut source)
            finally: pass  #579 (line in Coconut source)
        _coconut_case_match_check_0 = True  #579 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #579 (line in Coconut source)
            _coconut_case_match_check_0 = False  #579 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #579 (line in Coconut source)
            if TYPE_CHECKING:  #579 (line in Coconut source)
                assert type(prop) is tuple and not prop  #579 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #580 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #581 (line in Coconut source)
        if TYPE_CHECKING:  #581 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #581 (line in Coconut source)
        _coconut_case_match_check_0 = True  #581 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #581 (line in Coconut source)
            _coconut_case_match_check_0 = False  #581 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #581 (line in Coconut source)
            if TYPE_CHECKING:  #581 (line in Coconut source)
                assert callable(prop)  #581 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #582 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #572 (line in Coconut source)
        if TYPE_CHECKING:  #572 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #572 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #572 (line in Coconut source)
                _coconut.match_already_handled()  #572 (line in Coconut source)
            else:  #572 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #572 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #572 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #564 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def _with_arg(show_arg: _coconut.typing.Callable[[], str], rose: _Rose) -> _Rose:  #586 (line in Coconut source)
    """An argument for a test, which is only shown now if the test failed (most of them don't)."""  #587 (line in Coconut source)
    _coconut_where_arg_0 = show_arg() if rose.outcome.ok is False else show_arg  #589 (line in Coconut source)


    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(_coconut_where_arg_0,) + rose.outcome.args))  #588 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #586 (line in Coconut source)


def _shown_args(outcome: _Outcome) -> T.List[str]:  #592 (line in Coconut source)
    return [arg if (isinstance)(arg, str) else arg() for arg in outcome.args]  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_args)  #592 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def _rose_for(  #596 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #597 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #598 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #599 (line in Coconut source)
    n: int,  #600 (line in Coconut source)
    seed: int,  #601 (line in Coconut source)
    x: T.Any,  #602 (line in Coconut source)
    ) -> _Rose:  #603 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #604 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #606 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(_coconut_partial(show_arg, x), rose), _coconut_where_rose_0)  #608 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #596 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def _for_all_rose(  #611 (line in Coconut source)
    gen: Gen,  #612 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #613 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #614 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #615 (line in Coconut source)
    n: int,  #616 (line in Coconut source)
    r: _random.Random  #617 (line in Coconut source)
    ) -> _Rose:  #618 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #620 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #611 (line in Coconut source)


def forAllShrinkShow(  #623 (line in Coconut source)
    gen: Gen,  #624 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #625 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #626 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #627 (line in Coconut source)
    ) -> Property:  #628 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #631 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #623 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def forAllShrink(  #635 (line in Coconut source)
    gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]  #636 (line in Coconut source)
    ) -> Property:  #637 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #635 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #644 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #644 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #652 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #652 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #656 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #656 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #660 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #660 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #664 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #664 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #668 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #672 (line in Coconut source)
    if cond:  #673 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #673 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #673 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #668 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #679 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #684 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #679 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #690 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #694 (line in Coconut source)
    if x == y:  #695 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #695 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " /= " + show(y), False)  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #690 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #698 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #698 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #706 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #706 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #714 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #714 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #721 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #724 (line in Coconut source)
    if cond:  #725 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #725 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #721 (line in Coconut source)


@_coconut_tco  #728 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #728 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #728 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #735 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #735 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def once(prop: T.Any) -> Property:  #742 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #742 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #749 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #756 (line in Coconut source)


    return (_Rose(_Outcome(  #750 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #751 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #752 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #753 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #754 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #750 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #749 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #759 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #763 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #759 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #767 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #769 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #768 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #767 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #772 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #776 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #777 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #772 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #783 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #796 (line in Coconut source)


    __slots__ = ()  #783 (line in Coconut source)
    _coconut_is_data = True  #783 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #783 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #783 (line in Coconut source)
    def __eq__(self, other):  #783 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #783 (line in Coconut source)
    def __hash__(self):  #783 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #783 (line in Coconut source)
    if not TYPE_CHECKING:  #783 (line in Coconut source)
        maxSuccess: int  #783 (line in Coconut source)
        maxDiscardRatio: int  #783 (line in Coconut source)
        maxSize: int  #783 (line in Coconut source)
        maxShrinks: int  #783 (line in Coconut source)
        chatty: bool  #783 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #783 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #783 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #783 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #783 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #783 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #783 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #783 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #783 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #783 (line in Coconut source)
    def __new__(cls,  #783 (line in Coconut source)
        maxSuccess: int=100,  #784 (line in Coconut source)
        maxDiscardRatio: int=10,  #785 (line in Coconut source)
        maxSize: int=100,  #786 (line in Coconut source)
        maxShrinks: int=1000,  #787 (line in Coconut source)
        chatty: bool=True,  #788 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #789 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #790 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #783 (line in Coconut source)
    if not TYPE_CHECKING:  #783 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #783 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #783 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #783 (line in Coconut source)

stdArgs = Args()  #799 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #802 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #805 (line in Coconut source)
    __slots__ = ()  #802 (line in Coconut source)
    if TYPE_CHECKING:  #802 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #802 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #802 (line in Coconut source)
    else:  #802 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #802 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #802 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #806 (line in Coconut source)
    __slots__ = ()  #806 (line in Coconut source)
    _coconut_is_data = True  #806 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #806 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #806 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #806 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #806 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #806 (line in Coconut source)
    def __eq__(self, other):  #806 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #806 (line in Coconut source)
    def __hash__(self):  #806 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #806 (line in Coconut source)
    if not TYPE_CHECKING:  #806 (line in Coconut source)
        numTests: int  #806 (line in Coconut source)
        labels: T.Dict[str, int]  #806 (line in Coconut source)
        output: str  #806 (line in Coconut source)
        numDiscarded: int  #806 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #806 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #806 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #806 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #806 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #806 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #806 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #806 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #806 (line in Coconut source)
    def __new__(cls,  #806 (line in Coconut source)
        numTests: int,  #807 (line in Coconut source)
        labels: T.Dict[str, int],  #808 (line in Coconut source)
        output: str,  #809 (line in Coconut source)
        numDiscarded: int=0,  #810 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #811 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #806 (line in Coconut source)
    if not TYPE_CHECKING:  #806 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #806 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #806 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #806 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #813 (line in Coconut source)
    __slots__ = ()  #813 (line in Coconut source)
    _coconut_is_data = True  #813 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #813 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #813 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #813 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #813 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #813 (line in Coconut source)
    def __eq__(self, other):  #813 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #813 (line in Coconut source)
    def __hash__(self):  #813 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #813 (line in Coconut source)
    if not TYPE_CHECKING:  #813 (line in Coconut source)
        numTests: int  #813 (line in Coconut source)
        numDiscarded: int  #813 (line in Coconut source)
        output: str  #813 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #813 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #813 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #813 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #813 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #813 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #813 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #813 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #813 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #814 (line in Coconut source)
    __slots__ = ()  #814 (line in Coconut source)
    _coconut_is_data = True  #814 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #814 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #814 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #814 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #814 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #814 (line in Coconut source)
    def __eq__(self, other):  #814 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #814 (line in Coconut source)
    def __hash__(self):  #814 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #814 (line in Coconut source)
    if not TYPE_CHECKING:  #814 (line in Coconut source)
        numTests: int  #814 (line in Coconut source)
        numShrinks: int  #814 (line in Coconut source)
        failingTestCase: T.List[str]  #814 (line in Coconut source)
        reason: str  #814 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #814 (line in Coconut source)
        output: str  #814 (line in Coconut source)
        usedSeed: int  #814 (line in Coconut source)
        usedSize: int  #814 (line in Coconut source)
        numDiscarded: int  #814 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #814 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #814 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #814 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #814 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #814 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #814 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #814 (line in Coconut source)
    def __new__(cls,  #814 (line in Coconut source)
        numTests: int,  #815 (line in Coconut source)
        numShrinks: int,  #816 (line in Coconut source)
        failingTestCase: T.List[str],  #817 (line in Coconut source)
        reason: str,  #818 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #819 (line in Coconut source)
        output: str,  #820 (line in Coconut source)
        usedSeed: int=0,  #821 (line in Coconut source)
        usedSize: int=0,  #822 (line in Coconut source)
        numDiscarded: int=0):  #823 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #814 (line in Coconut source)
    if not TYPE_CHECKING:  #814 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #814 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #814 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #814 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #825 (line in Coconut source)
    __slots__ = ()  #825 (line in Coconut source)
    _coconut_is_data = True  #825 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #825 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #825 (line in Coconut source)
    def __eq__(self, other):  #825 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #825 (line in Coconut source)
    def __hash__(self):  #825 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        numTests: int  #825 (line in Coconut source)
        output: str  #825 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #825 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #825 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #825 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #825 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #825 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #825 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #825 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #825 (line in Coconut source)


if TYPE_CHECKING:  #802 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #802 (line in Coconut source)
else:  #802 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #802 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #802 (line in Coconut source)
    Result = _coconut_union_Result  #802 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #828 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #831 (line in Coconut source)
    return (isinstance)(result, Success)  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #828 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #835 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #835 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #839 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #841 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #840 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #839 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #844 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #844 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #848 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #848 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #851 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #851 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #855 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in _by_frequency(labels)))  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #855 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #859 (line in Coconut source)
    return "".join(  #860 (line in Coconut source)
        (f"\n\n{name} ({total} in total):" + "".join(  #861 (line in Coconut source)
            (f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)))  #862 (line in Coconut source)
        for name, counts in tables.items()  #864 (line in Coconut source)
        for total in [sum(counts.values()),]))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #859 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #869 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #877 (line in Coconut source)

    __slots__ = ()  #869 (line in Coconut source)
    _coconut_is_data = True  #869 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #869 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #869 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #869 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #869 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #869 (line in Coconut source)
    def __eq__(self, other):  #869 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #869 (line in Coconut source)
    def __hash__(self):  #869 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #869 (line in Coconut source)
    if not TYPE_CHECKING:  #869 (line in Coconut source)
        passed: int  #869 (line in Coconut source)
        discarded: int  #869 (line in Coconut source)
        labels: T.Dict[str, int]  #869 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #869 (line in Coconut source)
        options: T.Dict[str, T.Any]  #869 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #869 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #869 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #869 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #869 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #869 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #869 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #869 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #869 (line in Coconut source)
    def __new__(cls,  #869 (line in Coconut source)
        passed: int=0,  #870 (line in Coconut source)
        discarded: int=0,  #871 (line in Coconut source)
        labels: T.Dict[str, int]={},  #872 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #873 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #874 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #875 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #869 (line in Coconut source)
    if not TYPE_CHECKING:  #869 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #869 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #869 (line in Coconut source)

    @_coconut_tco  #879 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #879 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #879 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #879 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #882 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #882 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #886 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #890 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #891 (line in Coconut source)
    _coconut_where_failed_0 = ident(_coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #892 (line in Coconut source)
    _coconut_where_shown_0 = _shown_args(_coconut_where_failed_0)  #893 (line in Coconut source)
    _coconut_where_reason_0 = (("Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #894 (line in Coconut source)
    _coconut_where_output_0 = (  #895 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #896 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #897 (line in Coconut source)
        + "".join(("\n" + line for line in _coconut_where_shown_0 + list(_coconut_where_failed_0.messages))))  #898 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #887 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, _coconut_where_shown_0, _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #888 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #886 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #905 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #910 (line in Coconut source)


    __slots__ = ()  #905 (line in Coconut source)
    _coconut_is_data = True  #905 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #905 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #905 (line in Coconut source)
    def __eq__(self, other):  #905 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #905 (line in Coconut source)
    def __hash__(self):  #905 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #905 (line in Coconut source)
    if not TYPE_CHECKING:  #905 (line in Coconut source)
        certainty: int  #905 (line in Coconut source)
        tolerance: float  #905 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #905 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #905 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #905 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #905 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #905 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #905 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #905 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #905 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #913 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #916 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #917 (line in Coconut source)

    __slots__ = ()  #916 (line in Coconut source)
    _coconut_is_data = True  #916 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #916 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #916 (line in Coconut source)
    def __eq__(self, other):  #916 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #916 (line in Coconut source)
    def __hash__(self):  #916 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #916 (line in Coconut source)
    if not TYPE_CHECKING:  #916 (line in Coconut source)
        what: str  #916 (line in Coconut source)
        count: int  #916 (line in Coconut source)
        total: int  #916 (line in Coconut source)
        wanted: float  #916 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #916 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #916 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #916 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #916 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #916 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #916 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #916 (line in Coconut source)

    def bound(self, p: float) -> float:  #919 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #920 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #922 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #923 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #924 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #921 (line in Coconut source)


    def warning(self) -> str:  #926 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #926 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #926 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #929 (line in Coconut source)
    return [  #930 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #931 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #932 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #933 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #929 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #938 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #939 (line in Coconut source)
    return "".join(  #940 (line in Coconut source)
        ("\n" + c.warning()  #941 (line in Coconut source)
        for c in _coverage(run)  #942 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #943 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #938 (line in Coconut source)


@_coconut_tco  #947 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #947 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #950 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #947 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #948 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #947 (line in Coconut source)


def _passed(run: _Run) -> Result:  #953 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #954 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(("\n" + c.warning() for c in _coverage(run) if c.count < c.total * c.wanted / 100))  #964 (line in Coconut source)


    return Success(  #955 (line in Coconut source)
        run.passed,  #956 (line in Coconut source)
        dict(run.labels),  #957 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #958 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #959 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #960 (line in Coconut source)
        run.discarded,  #961 (line in Coconut source)
        run.tables)  #962 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #953 (line in Coconut source)


if TYPE_CHECKING:  #967 (line in Coconut source)
    @_coconut_tco  #967 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #967 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #967 (line in Coconut source)

        if not run.options.get("expect", True):  #970 (line in Coconut source)
            return run.finish(  #970 (line in Coconut source)
                NoExpectedFailure(run.passed, f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #971 (line in Coconut source)
        if "checkCoverage" not in run.options:  #973 (line in Coconut source)
            return run.finish(_passed(run))  #973 (line in Coconut source)
        if _not_covered(run):  #974 (line in Coconut source)
            return run.finish(  #974 (line in Coconut source)
                Failure(  #975 (line in Coconut source)
                    run.passed,  #976 (line in Coconut source)
                    0, [],  #977 (line in Coconut source)
                    "Insufficient coverage",  #979 (line in Coconut source)
                    None,  #980 (line in Coconut source)
                    f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(run)))  #981 (line in Coconut source)
        _coconut_case_run_0 = _coconut_sentinel  #984 (line in Coconut source)
        if _surely_covered(_coconut_case_run_0):  #984 (line in Coconut source)
            return _coconut_case_run_0.finish(_passed(_coconut_case_run_0))  #984 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
        _coconut_case_run_1 = _coconut_sentinel  #986 (line in Coconut source)
        return _coconut_case_run_1._replace(options=_coconut_case_run_1.options | {"maxSuccess": 2 * _coconut_case_run_1.passed})  #986 (line in Coconut source)


else:  #967 (line in Coconut source)
    @_coconut_tco  #967 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #968 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #967 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #967 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #967 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #967 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #967 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #967 (line in Coconut source)
        if not _coconut_match_check_3:  #970 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #970 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #970 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #970 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_38  #970 (line in Coconut source)
                if not _coconut_match_kwargs:  #970 (line in Coconut source)
                    _coconut_match_check_3 = True  #970 (line in Coconut source)
            if _coconut_match_check_3:  #970 (line in Coconut source)
                run = _coconut_match_set_name_run  #970 (line in Coconut source)
                if not run.options.get("expect", True):  #970 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #970 (line in Coconut source)
                        NoExpectedFailure(run.passed, f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #971 (line in Coconut source)
                else:  #970 (line in Coconut source)
                    _coconut_match_check_3 = False  #970 (line in Coconut source)

        if not _coconut_match_check_3:  #973 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #973 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #973 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #973 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_39  #973 (line in Coconut source)
                if not _coconut_match_kwargs:  #973 (line in Coconut source)
                    _coconut_match_check_3 = True  #973 (line in Coconut source)
            if _coconut_match_check_3:  #973 (line in Coconut source)
                run = _coconut_match_set_name_run  #973 (line in Coconut source)
                if "checkCoverage" not in run.options:  #973 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #973 (line in Coconut source)
                else:  #973 (line in Coconut source)
                    _coconut_match_check_3 = False  #973 (line in Coconut source)

        if not _coconut_match_check_3:  #974 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #974 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #974 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #974 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_40  #974 (line in Coconut source)
                if not _coconut_match_kwargs:  #974 (line in Coconut source)
                    _coconut_match_check_3 = True  #974 (line in Coconut source)
            if _coconut_match_check_3:  #974 (line in Coconut source)
                run = _coconut_match_set_name_run  #974 (line in Coconut source)
                if _not_covered(run):  #974 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #974 (line in Coconut source)
                        Failure(  #975 (line in Coconut source)
                            run.passed,  #976 (line in Coconut source)
                            0, [],  #977 (line in Coconut source)
                            "Insufficient coverage",  #979 (line in Coconut source)
                            None,  #980 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(run)))  #981 (line in Coconut source)
                else:  #974 (line in Coconut source)
                    _coconut_match_check_3 = False  #974 (line in Coconut source)

        if not _coconut_match_check_3:  #984 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #984 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #984 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #984 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_41  #984 (line in Coconut source)
                if not _coconut_match_kwargs:  #984 (line in Coconut source)
                    _coconut_match_check_3 = True  #984 (line in Coconut source)
            if _coconut_match_check_3:  #984 (line in Coconut source)
                run = _coconut_match_set_name_run  #984 (line in Coconut source)
                if _surely_covered(run):  #984 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #984 (line in Coconut source)

                else:  #984 (line in Coconut source)
                    _coconut_match_check_3 = False  #984 (line in Coconut source)

        if not _coconut_match_check_3:  #986 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #986 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #986 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #986 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_42  #986 (line in Coconut source)
                if not _coconut_match_kwargs:  #986 (line in Coconut source)
                    _coconut_match_check_3 = True  #986 (line in Coconut source)
            if _coconut_match_check_3:  #986 (line in Coconut source)
                run = _coconut_match_set_name_run  #986 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #986 (line in Coconut source)



        if _coconut_match_check_3 is False:  #967 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args, _coconut_match_kwargs)  #967 (line in Coconut source)




if TYPE_CHECKING:  #989 (line in Coconut source)
    @_coconut_tco  #989 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #989 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #989 (line in Coconut source)

        if run.passed >= run.options["maxSuccess"]:  #992 (line in Coconut source)
            return _enough_passed(run)  #992 (line in Coconut source)
        if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #993 (line in Coconut source)
            return run.finish(  #993 (line in Coconut source)
                GaveUp(  #994 (line in Coconut source)
                    run.passed,  #995 (line in Coconut source)
                    run.discarded,  #996 (line in Coconut source)
                    "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #997 (line in Coconut source)
                        run.discarded  #998 (line in Coconut source)
                    ) + " discarded tests."))  #999 (line in Coconut source)
        max_size = run.options["maxSize"]  #1003 (line in Coconut source)
        size = min(max_size, (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1004 (line in Coconut source)
        first = run.passed == run.discarded == 0  #1005 (line in Coconut source)
        used_seed, used_size = (  #1006 (line in Coconut source)
            run.options["replay"] if first and run.options["replay"] else (rng.getrandbits(64), size))  #1007 (line in Coconut source)
        rose = p.rose(used_size, _random.Random(used_seed))  #1009 (line in Coconut source)
        return _after_test(rose, used_seed, used_size, run._replace(options=run.options | rose.outcome.options))  #1010 (line in Coconut source)


else:  #989 (line in Coconut source)
    @_coconut_tco  #989 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #990 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #989 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #989 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #989 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #989 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #989 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #989 (line in Coconut source)
        if not _coconut_match_check_4:  #992 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #992 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #992 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #992 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_43  #992 (line in Coconut source)
                if not _coconut_match_kwargs:  #992 (line in Coconut source)
                    _coconut_match_check_4 = True  #992 (line in Coconut source)
            if _coconut_match_check_4:  #992 (line in Coconut source)
                run = _coconut_match_set_name_run  #992 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #992 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #992 (line in Coconut source)
                else:  #992 (line in Coconut source)
                    _coconut_match_check_4 = False  #992 (line in Coconut source)

        if not _coconut_match_check_4:  #993 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #993 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #993 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #993 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #993 (line in Coconut source)
                if not _coconut_match_kwargs:  #993 (line in Coconut source)
                    _coconut_match_check_4 = True  #993 (line in Coconut source)
            if _coconut_match_check_4:  #993 (line in Coconut source)
                run = _coconut_match_set_name_run  #993 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #993 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #993 (line in Coconut source)
                        GaveUp(  #994 (line in Coconut source)
                            run.passed,  #995 (line in Coconut source)
                            run.discarded,  #996 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #997 (line in Coconut source)
                                run.discarded  #998 (line in Coconut source)
                            ) + " discarded tests."))  #999 (line in Coconut source)
                else:  #993 (line in Coconut source)
                    _coconut_match_check_4 = False  #993 (line in Coconut source)

        if not _coconut_match_check_4:  #1002 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1002 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1002 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #1002 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1002 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1002 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_45  #1002 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_46  #1002 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_47  #1002 (line in Coconut source)
                if not _coconut_match_kwargs:  #1002 (line in Coconut source)
                    _coconut_match_check_4 = True  #1002 (line in Coconut source)
            if _coconut_match_check_4:  #1002 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #1002 (line in Coconut source)
                p = _coconut_match_set_name_p  #1002 (line in Coconut source)
                run = _coconut_match_set_name_run  #1002 (line in Coconut source)

                max_size = run.options["maxSize"]  #1003 (line in Coconut source)
                size = min(max_size, (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1004 (line in Coconut source)
                first = run.passed == run.discarded == 0  #1005 (line in Coconut source)
                used_seed, used_size = (  #1006 (line in Coconut source)
                    run.options["replay"] if first and run.options["replay"] else (rng.getrandbits(64), size))  #1007 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #1009 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(rose, used_seed, used_size, run._replace(options=run.options | rose.outcome.options))  #1010 (line in Coconut source)



        if _coconut_match_check_4 is False:  #989 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args, _coconut_match_kwargs)  #989 (line in Coconut source)




@_coconut_tco  #1013 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #1013 (line in Coconut source)
    outcome = rose.outcome  #1014 (line in Coconut source)
    if run.options.get("verbose"):  #1015 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[outcome.ok]  #1016 (line in Coconut source)
        _builtins.print(shown + ":" + "".join(("\n" + line for line in _shown_args(outcome))) + "\n")  #1017 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #1018 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1019 (line in Coconut source)
    if TYPE_CHECKING:  #1019 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1019 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #1019 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1019 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1019 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #1019 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1020 (line in Coconut source)
        if TYPE_CHECKING:  #1020 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1020 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #1020 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1020 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1020 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #1020 (line in Coconut source)
                passed=run.passed + 1,  #1021 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #1022 (line in Coconut source)
                tables=reduce(  #1023 (line in Coconut source)
                    lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])},  #1024 (line in Coconut source)
                    outcome.tables,  #1025 (line in Coconut source)
                    run.tables))  #1026 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1029 (line in Coconut source)
        if TYPE_CHECKING:  #1029 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1029 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1029 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1029 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1029 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1029 (line in Coconut source)
            if TYPE_CHECKING:  #1029 (line in Coconut source)
                assert not run.options.get("expect", True)  #1029 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1029 (line in Coconut source)
                Success(run.passed + 1, {}, f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).", run.discarded))  #1030 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1032 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #1013 (line in Coconut source)


@_coconut_tco  #1035 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #1035 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result,  #1036 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1038 (line in Coconut source)
        iterate(_coconut_partial(_test_once, _random.Random(args.seed), property(prop)), _Run(options=args._asdict())))), (0)))  #1037 (line in Coconut source)
        .result)  #1040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1035 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1045 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1046 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1045 (line in Coconut source)


@_coconut_tco  #1049 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1049 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1052 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1049 (line in Coconut source)


@_coconut_tco  #1056 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1056 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1059 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1060 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1056 (line in Coconut source)


@_coconut_tco  #1063 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1063 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1066 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1067 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1063 (line in Coconut source)


@_coconut_tco  #1070 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1070 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1075 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1070 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1079 (line in Coconut source)
    result = _check(args, prop)  #1080 (line in Coconut source)
    if not isSuccess(result):  #1081 (line in Coconut source)
        raise AssertionError(result.output)  #1082 (line in Coconut source)
    return ()  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1079 (line in Coconut source)


@_coconut_tco  #1086 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1086 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1091 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1092 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1086 (line in Coconut source)


chooseInt = choose  #1099 (line in Coconut source)
chooseInteger = choose  #1100 (line in Coconut source)
chooseBoundedIntegral = choose  #1101 (line in Coconut source)


@_coconut_tco  #1104 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1104 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1107 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1108 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1104 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1112 (line in Coconut source)

def chooseAny(tp: TypeForm[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #1112 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1116 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1117 (line in Coconut source)
    from prelude.System.Random import random  #1117 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1112 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1121 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_A_25]:  #1121 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1126 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1121 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1130 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1130 (line in Coconut source)

@_coconut_tco  #1130 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_26], func: _coconut.typing.Callable[[_coconut_typevar_A_26], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1130 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1134 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1135 (line in Coconut source)
        return bool(m)  #1135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1135 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(lambda m: T.cast(T.Any, m).x, suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1130 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1138 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1138 (line in Coconut source)


@_coconut_tco  #1142 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1142 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1146 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1142 (line in Coconut source)


@_coconut_tco  #1150 (line in Coconut source)
def applyArbitrary3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any) -> Gen[T.Any]:  #1150 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1153 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1150 (line in Coconut source)


@_coconut_tco  #1157 (line in Coconut source)
def applyArbitrary4(  #1157 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any], a: T.Any, b: T.Any, c: T.Any, d: T.Any  #1158 (line in Coconut source)
    ) -> Gen[T.Any]:  #1159 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1162 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1157 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1166 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_27]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_27]]:  #1166 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1170 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1166 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1174 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_28], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #1174 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1176 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1174 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1179 (line in Coconut source)

@_coconut_tco  #1179 (line in Coconut source)
def infiniteList(tp: TypeForm[_coconut_typevar_A_29]=int) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_29]]:  #1179 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1182 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1179 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1186 (line in Coconut source)

@_coconut_tco  #1186 (line in Coconut source)
def orderedList(tp: TypeForm[_coconut_typevar_A_30]=int) -> Gen[T.List[_coconut_typevar_A_30]]:  #1186 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1189 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1190 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1186 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1194 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1197 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1200 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1203 (line in Coconut source)

@_coconut_tco  #1203 (line in Coconut source)
def arbitraryBoundedEnum(tp: TypeForm[_coconut_typevar_A_31]) -> Gen[_coconut_typevar_A_31]:  #1203 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1206 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1203 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", bound='int', infer_variance=True)  #1210 (line in Coconut source)

@_coconut_tco  #1210 (line in Coconut source)
def arbitraryBoundedIntegral(tp: type[_coconut_typevar_A_32]) -> Gen[_coconut_typevar_A_32]:  #1210 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1214 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1210 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1218 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1218 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1218 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat((fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1222 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1225 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1228 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1234 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1237 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1240 (line in Coconut source)
    return []  #1241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1237 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1244 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1244 (line in Coconut source)

@_coconut_tco  #1244 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_33], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut.typing.Iterable[_coconut_typevar_A_33]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1244 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1248 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1244 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1252 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1252 (line in Coconut source)

@_coconut_tco  #1252 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[_coconut_typevar_A_34], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_34], tp: TypeForm[_coconut_typevar_A_34], x: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #1252 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1256 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1252 (line in Coconut source)


@_coconut_tco  #1260 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1260 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1263 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1260 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1267 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1271 (line in Coconut source)
    return (  #1272 (line in Coconut source)
        (list)(  #1275 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1274 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1273 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1267 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1282 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1282 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_35, _coconut_typevar_B_4]):  #1282 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1289 (line in Coconut source)

    def __init__(  #1291 (line in Coconut source)
        self,  #1292 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1293 (line in Coconut source)
        default: T.Any,  #1294 (line in Coconut source)
        result_type: T.Any,  #1295 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None,  #1296 (line in Coconut source)
        ) -> None:  #1297 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1298 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1299 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1300 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1301 (line in Coconut source)


    @classmethod  #1303 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1304 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1306 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1305 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1308 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1309 (line in Coconut source)
        if key not in self._known:  #1310 (line in Coconut source)
            if self._choose is None:  #1311 (line in Coconut source)
                return self._default  #1312 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1313 (line in Coconut source)
        return self._known[key][1]  #1314 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]]:  #1316 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1317 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #1318 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1319 (line in Coconut source)
            lambda: (  #1320 (line in Coconut source)
                self._with(dict(entries), self._default)  #1321 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1322 (line in Coconut source)
            lambda: (  #1324 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1325 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1326 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1327 (line in Coconut source)
            lambda: (self._with(self._known, z) for z in shrink(self._result_type, self._default))))))  #1329 (line in Coconut source)


    def _with(self, known: T.Mapping[str, T.Any], default: T.Any) -> Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]:  #1332 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1332 (line in Coconut source)


    def __show__(self) -> str:  #1334 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(  #1335 (line in Coconut source)
            self._default  #1336 (line in Coconut source)
            ) + "}"  #1337 (line in Coconut source)


    @_coconut_tco  #1339 (line in Coconut source)
    def __repr__(self) -> str:  #1339 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1339 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1339 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1342 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1342 (line in Coconut source)


@_coconut_tco  #1346 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1346 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1350 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1346 (line in Coconut source)


@_coconut_tco  #1354 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1354 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1357 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1354 (line in Coconut source)


@_coconut_tco  #1361 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1361 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1364 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1365 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1361 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1371 (line in Coconut source)
if TYPE_CHECKING:  #1371 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_36'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #1371 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1371 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_36'):  #1371 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1371 (line in Coconut source)
        @_coconut.property  #1371 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_36':  #1371 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1371 (line in Coconut source)
else:  #1371 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_36')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #1371 (line in Coconut source)
        __slots__ = ()  #1371 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #1371 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1374 (line in Coconut source)

    __slots__ = ()  #1371 (line in Coconut source)
    _coconut_is_data = True  #1371 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1371 (line in Coconut source)
    def __eq__(self, other):  #1371 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1371 (line in Coconut source)
    def __hash__(self):  #1371 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1371 (line in Coconut source)
    if not TYPE_CHECKING:  #1371 (line in Coconut source)
        getNegative: _coconut_typevar_A_36  #1371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1371 (line in Coconut source)

    @classmethod  #1376 (line in Coconut source)
    @_coconut_tco  #1377 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1377 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1378 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1380 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, T.cast(T.Any, self.getNegative)) if y < 0)  #1381 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1381 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #1384 (line in Coconut source)
if TYPE_CHECKING:  #1384 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_37'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_37]):  #1384 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1384 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_37'):  #1384 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1384 (line in Coconut source)
        @_coconut.property  #1384 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_37':  #1384 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1384 (line in Coconut source)
else:  #1384 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_37')]), _coconut.typing.Generic[_coconut_typevar_A_37]):  #1384 (line in Coconut source)
        __slots__ = ()  #1384 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_37], _coconut.typing.Generic[_coconut_typevar_A_37]):  #1384 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1387 (line in Coconut source)

    __slots__ = ()  #1384 (line in Coconut source)
    _coconut_is_data = True  #1384 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1384 (line in Coconut source)
    def __eq__(self, other):  #1384 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1384 (line in Coconut source)
    def __hash__(self):  #1384 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1384 (line in Coconut source)
    if not TYPE_CHECKING:  #1384 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_37  #1384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1384 (line in Coconut source)

    @classmethod  #1389 (line in Coconut source)
    @_coconut_tco  #1390 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1390 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1391 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1393 (line in Coconut source)
        return (NonPositive(y) for y in shrink(tp, T.cast(T.Any, self.getNonPositive)) if y <= 0)  #1394 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1394 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #1397 (line in Coconut source)
if TYPE_CHECKING:  #1397 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_38'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_38]):  #1397 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1397 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_38'):  #1397 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1397 (line in Coconut source)
        @_coconut.property  #1397 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_38':  #1397 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1397 (line in Coconut source)
else:  #1397 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_38')]), _coconut.typing.Generic[_coconut_typevar_A_38]):  #1397 (line in Coconut source)
        __slots__ = ()  #1397 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_38], _coconut.typing.Generic[_coconut_typevar_A_38]):  #1397 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1401 (line in Coconut source)

    __slots__ = ()  #1397 (line in Coconut source)
    _coconut_is_data = True  #1397 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1397 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1397 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1397 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1397 (line in Coconut source)
    def __eq__(self, other):  #1397 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1397 (line in Coconut source)
    def __hash__(self):  #1397 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1397 (line in Coconut source)
    if not TYPE_CHECKING:  #1397 (line in Coconut source)
        getBlind: _coconut_typevar_A_38  #1397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1397 (line in Coconut source)

    @classmethod  #1403 (line in Coconut source)
    @_coconut_tco  #1404 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1404 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1404 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1406 (line in Coconut source)
        return []  #1406 (line in Coconut source)


    def __show__(self) -> str:  #1408 (line in Coconut source)
        return "(*)"  #1408 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1408 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #1411 (line in Coconut source)
if TYPE_CHECKING:  #1411 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_39'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_39]):  #1411 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1411 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_39'):  #1411 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1411 (line in Coconut source)
        @_coconut.property  #1411 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_39':  #1411 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1411 (line in Coconut source)
else:  #1411 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_39')]), _coconut.typing.Generic[_coconut_typevar_A_39]):  #1411 (line in Coconut source)
        __slots__ = ()  #1411 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_39], _coconut.typing.Generic[_coconut_typevar_A_39]):  #1411 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1415 (line in Coconut source)

    __slots__ = ()  #1411 (line in Coconut source)
    _coconut_is_data = True  #1411 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1411 (line in Coconut source)
    def __eq__(self, other):  #1411 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1411 (line in Coconut source)
    def __hash__(self):  #1411 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1411 (line in Coconut source)
    if not TYPE_CHECKING:  #1411 (line in Coconut source)
        getFixed: _coconut_typevar_A_39  #1411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1411 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1411 (line in Coconut source)

    @classmethod  #1417 (line in Coconut source)
    @_coconut_tco  #1418 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1418 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1418 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1420 (line in Coconut source)
        return []  #1420 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1420 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #1423 (line in Coconut source)
if TYPE_CHECKING:  #1423 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_40]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_40]):  #1423 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1423 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_40]'):  #1423 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1423 (line in Coconut source)
        @_coconut.property  #1423 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_40]':  #1423 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1423 (line in Coconut source)
else:  #1423 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_40]')]), _coconut.typing.Generic[_coconut_typevar_A_40]):  #1423 (line in Coconut source)
        __slots__ = ()  #1423 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_40], _coconut.typing.Generic[_coconut_typevar_A_40]):  #1423 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1426 (line in Coconut source)

    __slots__ = ()  #1423 (line in Coconut source)
    _coconut_is_data = True  #1423 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1423 (line in Coconut source)
    def __eq__(self, other):  #1423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1423 (line in Coconut source)
    def __hash__(self):  #1423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1423 (line in Coconut source)
    if not TYPE_CHECKING:  #1423 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_40]  #1423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1423 (line in Coconut source)

    @classmethod  #1428 (line in Coconut source)
    @_coconut_tco  #1429 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1429 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(OrderedList, orderedList(tp))  #1429 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1431 (line in Coconut source)
        return (OrderedList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered) if ys == sorted(ys))  #1432 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1432 (line in Coconut source)

SortedList = OrderedList  #1435 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #1438 (line in Coconut source)
if TYPE_CHECKING:  #1438 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_41'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_41]):  #1438 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1438 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_41'):  #1438 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1438 (line in Coconut source)
        @_coconut.property  #1438 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_41':  #1438 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1438 (line in Coconut source)
else:  #1438 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_41')]), _coconut.typing.Generic[_coconut_typevar_A_41]):  #1438 (line in Coconut source)
        __slots__ = ()  #1438 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_41], _coconut.typing.Generic[_coconut_typevar_A_41]):  #1438 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1442 (line in Coconut source)

    __slots__ = ()  #1438 (line in Coconut source)
    _coconut_is_data = True  #1438 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1438 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1438 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1438 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1438 (line in Coconut source)
    def __eq__(self, other):  #1438 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1438 (line in Coconut source)
    def __hash__(self):  #1438 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1438 (line in Coconut source)
    if not TYPE_CHECKING:  #1438 (line in Coconut source)
        getLarge: _coconut_typevar_A_41  #1438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1438 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1438 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1438 (line in Coconut source)

    @classmethod  #1444 (line in Coconut source)
    @_coconut_tco  #1445 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1445 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Large, choose((-(2**63), 2**63 - 1)))  #1445 (line in Coconut source)


    @_coconut_tco  #1447 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1447 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1447 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1447 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #1450 (line in Coconut source)
if TYPE_CHECKING:  #1450 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_42'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_42]):  #1450 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1450 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_42'):  #1450 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1450 (line in Coconut source)
        @_coconut.property  #1450 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_42':  #1450 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1450 (line in Coconut source)
else:  #1450 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_42')]), _coconut.typing.Generic[_coconut_typevar_A_42]):  #1450 (line in Coconut source)
        __slots__ = ()  #1450 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_42], _coconut.typing.Generic[_coconut_typevar_A_42]):  #1450 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1454 (line in Coconut source)

    __slots__ = ()  #1450 (line in Coconut source)
    _coconut_is_data = True  #1450 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1450 (line in Coconut source)
    def __eq__(self, other):  #1450 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1450 (line in Coconut source)
    def __hash__(self):  #1450 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1450 (line in Coconut source)
    if not TYPE_CHECKING:  #1450 (line in Coconut source)
        getSmall: _coconut_typevar_A_42  #1450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1450 (line in Coconut source)

    @classmethod  #1456 (line in Coconut source)
    @_coconut_tco  #1457 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1457 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1457 (line in Coconut source)


    @_coconut_tco  #1459 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1459 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1459 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1459 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #1462 (line in Coconut source)
if TYPE_CHECKING:  #1462 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_43'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_43]):  #1462 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1462 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_43'):  #1462 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1462 (line in Coconut source)
        @_coconut.property  #1462 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_43':  #1462 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1462 (line in Coconut source)
else:  #1462 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_43')]), _coconut.typing.Generic[_coconut_typevar_A_43]):  #1462 (line in Coconut source)
        __slots__ = ()  #1462 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_43], _coconut.typing.Generic[_coconut_typevar_A_43]):  #1462 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1466 (line in Coconut source)

    __slots__ = ()  #1462 (line in Coconut source)
    _coconut_is_data = True  #1462 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1462 (line in Coconut source)
    def __eq__(self, other):  #1462 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1462 (line in Coconut source)
    def __hash__(self):  #1462 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1462 (line in Coconut source)
    if not TYPE_CHECKING:  #1462 (line in Coconut source)
        getShrink2: _coconut_typevar_A_43  #1462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1462 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1462 (line in Coconut source)

    @classmethod  #1468 (line in Coconut source)
    @_coconut_tco  #1469 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1469 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1469 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1471 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1472 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1472 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #1475 (line in Coconut source)
if TYPE_CHECKING:  #1475 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_44]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #1475 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1475 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_44]', shown: 'int'):  #1475 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1475 (line in Coconut source)
        @_coconut.property  #1475 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_44]':  #1475 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1475 (line in Coconut source)
        @_coconut.property  #1475 (line in Coconut source)
        def shown(self) -> 'int':  #1475 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1475 (line in Coconut source)
else:  #1475 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_44]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #1475 (line in Coconut source)
        __slots__ = ()  #1475 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #1475 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1479 (line in Coconut source)

    __slots__ = ()  #1475 (line in Coconut source)
    _coconut_is_data = True  #1475 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1475 (line in Coconut source)
    def __eq__(self, other):  #1475 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1475 (line in Coconut source)
    def __hash__(self):  #1475 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1475 (line in Coconut source)
    if not TYPE_CHECKING:  #1475 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44]  #1475 (line in Coconut source)
        shown: int  #1475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1475 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44], shown: int=10):  #1475 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1475 (line in Coconut source)
    if not TYPE_CHECKING:  #1475 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1475 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1475 (line in Coconut source)

    @classmethod  #1481 (line in Coconut source)
    @_coconut_tco  #1482 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1482 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(InfiniteList, infiniteList(tp))  #1482 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1484 (line in Coconut source)
        return []  #1484 (line in Coconut source)


    def __show__(self) -> str:  #1486 (line in Coconut source)
        return show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ..."  #1486 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1486 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1489 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1492 (line in Coconut source)

    __slots__ = ()  #1489 (line in Coconut source)
    _coconut_is_data = True  #1489 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1489 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1489 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1489 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1489 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1489 (line in Coconut source)
    def __eq__(self, other):  #1489 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1489 (line in Coconut source)
    def __hash__(self):  #1489 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1489 (line in Coconut source)
    if not TYPE_CHECKING:  #1489 (line in Coconut source)
        getASCIIString: str  #1489 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1489 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1489 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1489 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1489 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1489 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1489 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1489 (line in Coconut source)

    @classmethod  #1494 (line in Coconut source)
    @_coconut_tco  #1495 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1495 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (ASCIIString, 0, False)), listOf(arbitraryASCIIChar))  #1495 (line in Coconut source)


    @_coconut_tco  #1497 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1497 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1497 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1497 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1500 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1503 (line in Coconut source)

    __slots__ = ()  #1500 (line in Coconut source)
    _coconut_is_data = True  #1500 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1500 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1500 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1500 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1500 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1500 (line in Coconut source)
    def __eq__(self, other):  #1500 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1500 (line in Coconut source)
    def __hash__(self):  #1500 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1500 (line in Coconut source)
    if not TYPE_CHECKING:  #1500 (line in Coconut source)
        getUnicodeString: str  #1500 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1500 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1500 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1500 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1500 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1500 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1500 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1500 (line in Coconut source)

    @classmethod  #1505 (line in Coconut source)
    @_coconut_tco  #1506 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1506 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (UnicodeString, 0, False)), listOf(arbitraryUnicodeChar))  #1506 (line in Coconut source)


    @_coconut_tco  #1508 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1508 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1508 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1508 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1511 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1514 (line in Coconut source)

    __slots__ = ()  #1511 (line in Coconut source)
    _coconut_is_data = True  #1511 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1511 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1511 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1511 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1511 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1511 (line in Coconut source)
    def __eq__(self, other):  #1511 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1511 (line in Coconut source)
    def __hash__(self):  #1511 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1511 (line in Coconut source)
    if not TYPE_CHECKING:  #1511 (line in Coconut source)
        getPrintableString: str  #1511 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1511 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1511 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1511 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1511 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1511 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1511 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1511 (line in Coconut source)

    @classmethod  #1516 (line in Coconut source)
    @_coconut_tco  #1517 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1517 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose("".join, (PrintableString, 0, False)), listOf(arbitraryPrintableChar))  #1517 (line in Coconut source)


    @_coconut_tco  #1519 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1519 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1519 (line in Coconut source)
            PrintableString,  #1520 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1519 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1519 (line in Coconut source)

def discard() -> T.NoReturn:  #1527 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1531 (line in Coconut source)
    raise Discard()  #1532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1527 (line in Coconut source)


@_coconut_tco  #1535 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1535 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1538 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1535 (line in Coconut source)


@_coconut_tco  #1542 (line in Coconut source)
def forAllShrinkBlind(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1542 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1546 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(args=o.args[1:]), forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1542 (line in Coconut source)


@_coconut_tco  #1550 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1550 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1553 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1550 (line in Coconut source)


@_coconut_tco  #1557 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1557 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1561 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1557 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1565 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1570 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1571 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1565 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1575 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1579 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1575 (line in Coconut source)


idempotentIOProperty = ioProperty  #1583 (line in Coconut source)


@_coconut_tco  #1586 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1586 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1590 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1586 (line in Coconut source)


withNumTests = withMaxSuccess  #1594 (line in Coconut source)


@_coconut_tco  #1597 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1597 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1600 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1597 (line in Coconut source)


@_coconut_tco  #1604 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1604 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1607 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1604 (line in Coconut source)


@_coconut_tco  #1611 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1611 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1614 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1611 (line in Coconut source)


@_coconut_tco  #1618 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1618 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1622 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1618 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1626 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1629 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1626 (line in Coconut source)


@_coconut_tco  #1633 (line in Coconut source)
def _within(microseconds: int, prop: T.Any, late: _Rose, n: int, r: _random.Random) -> _Rose:  #1633 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(late, ident, unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1633 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1637 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1642 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1643 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1637 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1648 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1652 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1648 (line in Coconut source)


@_coconut_tco  #1656 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1656 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1660 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1656 (line in Coconut source)


@_coconut_tco  #1664 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1664 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1668 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1664 (line in Coconut source)


@_coconut_tco  #1672 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1672 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1676 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1672 (line in Coconut source)


@_coconut_tco  #1680 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1680 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {"cover": o.options.get("cover", {}) | wanted}), prop)  #1681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1680 (line in Coconut source)


@_coconut_tco  #1684 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1684 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1689 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1684 (line in Coconut source)


@_coconut_tco  #1693 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1693 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1697 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1693 (line in Coconut source)


@_coconut_tco  #1701 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1701 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1704 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1701 (line in Coconut source)


@_coconut_tco  #1708 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1708 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1713 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1708 (line in Coconut source)


@_coconut_tco  #1717 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1717 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1721 (line in Coconut source)
    if x != y:  #1722 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #1722 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " == " + show(y), False)  #1722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1717 (line in Coconut source)


@_coconut_tco  #1725 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1725 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1728 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1725 (line in Coconut source)


@_coconut_tco  #1732 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1732 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1735 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1732 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1739 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1743 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1739 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1751 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1752 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1753 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1754 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1760 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1760 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1763 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1760 (line in Coconut source)


@_coconut_tco  #1767 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1767 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1770 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1767 (line in Coconut source)


@_coconut_tco  #1774 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1774 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1777 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1774 (line in Coconut source)


@_coconut_tco  #1781 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1781 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1785 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1781 (line in Coconut source)


if TYPE_CHECKING:  #1789 (line in Coconut source)
    @_coconut_tco  #1789 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1789 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1789 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #1795 (line in Coconut source)
            _coconut_case_result_0 = result  #1795 (line in Coconut source)
            return quickCheckWith(  #1795 (line in Coconut source)
                stdArgs._replace(replay=(_coconut_case_result_0.usedSeed, _coconut_case_result_0.usedSize)), once(prop))  #1796 (line in Coconut source)
        return quickCheck(prop)  #1798 (line in Coconut source)


else:  #1789 (line in Coconut source)
    @_coconut_tco  #1789 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #1793 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1789 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1789 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1789 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1789 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1789 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1789 (line in Coconut source)
        if not _coconut_match_check_5:  #1795 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1795 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1795 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #1795 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1795 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, Failure):  #1795 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_48  #1795 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_49  #1795 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1795 (line in Coconut source)
                        _coconut_match_check_5 = True  #1795 (line in Coconut source)
            if _coconut_match_check_5:  #1795 (line in Coconut source)
                result = _coconut_match_set_name_result  #1795 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1795 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #1795 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #1796 (line in Coconut source)

        if not _coconut_match_check_5:  #1798 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1798 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1798 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1798 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_50  #1798 (line in Coconut source)
                if not _coconut_match_kwargs:  #1798 (line in Coconut source)
                    _coconut_match_check_5 = True  #1798 (line in Coconut source)
            if _coconut_match_check_5:  #1798 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1798 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #1798 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1789 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args, _coconut_match_kwargs)  #1789 (line in Coconut source)




@_coconut_tco  #1801 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #1801 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #1804 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: [_builtins.print(line) for line in _labelled_examples(args, property(prop))]))  #1805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #1801 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #1808 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #1814 (line in Coconut source)
    _coconut_where_roses_2 = [prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1) for i in range(args.maxSuccess)]  #1815 (line in Coconut source)
    _coconut_where_examples_0 = {name: rose for rose in reversed(_coconut_where_roses_2) if rose.outcome.ok for name in rose.outcome.labels}  #1816 (line in Coconut source)


    return [  #1809 (line in Coconut source)
        f"*** Found example of {name}" + "".join(("\n" + line for line in _shown_args(smallest.outcome))) + "\n"  #1810 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #1811 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #1812 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #1808 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #1819 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #1820 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #1821 (line in Coconut source)
        return next(  #1822 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #1823 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #1822 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #1821 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #1819 (line in Coconut source)


@_coconut_tco  #1827 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #1827 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #1831 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #1832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #1827 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #1835 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #1840 (line in Coconut source)
    return [  #1841 (line in Coconut source)
        (name, property(x)) for name, x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #1842 (line in Coconut source)
        if name.startswith("prop_")]  #1843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #1835 (line in Coconut source)


@_coconut_tco  #1847 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1847 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #1852 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, prop) for name, prop in allProperties(module)]))  #1853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #1847 (line in Coconut source)


@_coconut_tco  #1856 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #1856 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #1857 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #1858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #1856 (line in Coconut source)


@_coconut_tco  #1861 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #1861 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #1864 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _builtins.all([_check_named(args, name, verbose(prop)) for name, prop in allProperties(module)]))  #1865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #1861 (line in Coconut source)


__all__ = [  #1868 (line in Coconut source)
    "Gen",  #1869 (line in Coconut source)
    "asGen",  #1870 (line in Coconut source)
    "choose",  #1871 (line in Coconut source)
    "elements",  #1872 (line in Coconut source)
    "oneof",  #1873 (line in Coconut source)
    "frequency",  #1874 (line in Coconut source)
    "sized",  #1875 (line in Coconut source)
    "getSize",  #1876 (line in Coconut source)
    "resize",  #1877 (line in Coconut source)
    "scale",  #1878 (line in Coconut source)
    "vectorOf",  #1879 (line in Coconut source)
    "listOf",  #1880 (line in Coconut source)
    "listOf1",  #1881 (line in Coconut source)
    "suchThat",  #1882 (line in Coconut source)
    "suchThatMaybe",  #1883 (line in Coconut source)
    "sublistOf",  #1884 (line in Coconut source)
    "shuffle",  #1885 (line in Coconut source)
    "generate",  #1886 (line in Coconut source)
    "sample_",  #1887 (line in Coconut source)
    "sample",  #1888 (line in Coconut source)
    "arbitrary",  #1889 (line in Coconut source)
    "vector",  #1890 (line in Coconut source)
    "shrinkIntegral",  #1891 (line in Coconut source)
    "shrinkList",  #1892 (line in Coconut source)
    "shrink",  #1893 (line in Coconut source)
    "Positive",  #1894 (line in Coconut source)
    "NonNegative",  #1895 (line in Coconut source)
    "NonZero",  #1896 (line in Coconut source)
    "NonEmptyList",  #1897 (line in Coconut source)
    "Property",  #1898 (line in Coconut source)
    "property",  #1899 (line in Coconut source)
    "forAllShrinkShow",  #1900 (line in Coconut source)
    "forAllShrink",  #1901 (line in Coconut source)
    "forAll",  #1902 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #1903 (line in Coconut source)
    "counterexample",  #1906 (line in Coconut source)
    "label",  #1907 (line in Coconut source)
    "collect",  #1908 (line in Coconut source)
    "classify",  #1909 (line in Coconut source)
    "noShrinking",  #1910 (line in Coconut source)
    "withMaxSuccess",  #1911 (line in Coconut source)
    "once",  #1912 (line in Coconut source)
    "conjoin",  #1913 (line in Coconut source)
    "disjoin",  #1914 (line in Coconut source)
    "Args",  #1915 (line in Coconut source)
    "stdArgs",  #1916 (line in Coconut source)
    "Result",  #1917 (line in Coconut source)
    "Success",  #1918 (line in Coconut source)
    "GaveUp",  #1919 (line in Coconut source)
    "Failure",  #1920 (line in Coconut source)
    "isSuccess",  #1921 (line in Coconut source)
    "quickCheckWithResult",  #1922 (line in Coconut source)
    "quickCheckResult",  #1923 (line in Coconut source)
    "quickCheckWith",  #1924 (line in Coconut source)
    "quickCheck",  #1925 (line in Coconut source)
    "assertProperty",  #1926 (line in Coconut source)
    "chooseInt",  #1927 (line in Coconut source)
    "chooseInteger",  #1928 (line in Coconut source)
    "chooseEnum",  #1929 (line in Coconut source)
    "chooseBoundedIntegral",  #1930 (line in Coconut source)
    "chooseAny",  #1931 (line in Coconut source)
    "growingElements",  #1932 (line in Coconut source)
    "suchThatMap",  #1933 (line in Coconut source)
    "applyArbitrary2",  #1934 (line in Coconut source)
    "applyArbitrary3",  #1935 (line in Coconut source)
    "applyArbitrary4",  #1936 (line in Coconut source)
    "infiniteListOf",  #1937 (line in Coconut source)
    "infiniteList",  #1938 (line in Coconut source)
    "orderedList",  #1939 (line in Coconut source)
    "arbitrarySizedIntegral",  #1940 (line in Coconut source)
    "arbitrarySizedNatural",  #1941 (line in Coconut source)
    "arbitrarySizedFractional",  #1942 (line in Coconut source)
    "arbitraryBoundedEnum",  #1943 (line in Coconut source)
    "arbitraryBoundedIntegral",  #1944 (line in Coconut source)
    "arbitraryUnicodeChar",  #1945 (line in Coconut source)
    "arbitraryASCIIChar",  #1946 (line in Coconut source)
    "arbitraryPrintableChar",  #1947 (line in Coconut source)
    "genericShrink",  #1948 (line in Coconut source)
    "shrinkNothing",  #1949 (line in Coconut source)
    "shrinkMap",  #1950 (line in Coconut source)
    "shrinkMapBy",  #1951 (line in Coconut source)
    "shrinkRealFrac",  #1952 (line in Coconut source)
    "shrinkBoundedEnum",  #1953 (line in Coconut source)
    "Fun",  #1954 (line in Coconut source)
    "applyFun",  #1955 (line in Coconut source)
    "applyFun2",  #1956 (line in Coconut source)
    "applyFun3",  #1957 (line in Coconut source)
    "Negative",  #1958 (line in Coconut source)
    "NonPositive",  #1959 (line in Coconut source)
    "Blind",  #1960 (line in Coconut source)
    "Fixed",  #1961 (line in Coconut source)
    "OrderedList",  #1962 (line in Coconut source)
    "SortedList",  #1963 (line in Coconut source)
    "Large",  #1964 (line in Coconut source)
    "Small",  #1965 (line in Coconut source)
    "Shrink2",  #1966 (line in Coconut source)
    "InfiniteList",  #1967 (line in Coconut source)
    "ASCIIString",  #1968 (line in Coconut source)
    "UnicodeString",  #1969 (line in Coconut source)
    "PrintableString",  #1970 (line in Coconut source)
    "Discard",  #1971 (line in Coconut source)
    "discard",  #1972 (line in Coconut source)
    "forAllShow",  #1973 (line in Coconut source)
    "forAllBlind",  #1974 (line in Coconut source)
    "forAllShrinkBlind",  #1975 (line in Coconut source)
    "shrinking",  #1976 (line in Coconut source)
    "total",  #1977 (line in Coconut source)
    "ioProperty",  #1978 (line in Coconut source)
    "idempotentIOProperty",  #1979 (line in Coconut source)
    "verbose",  #1980 (line in Coconut source)
    "withNumTests",  #1981 (line in Coconut source)
    "withDiscardRatio",  #1982 (line in Coconut source)
    "withMaxSize",  #1983 (line in Coconut source)
    "withMaxShrinks",  #1984 (line in Coconut source)
    "within",  #1985 (line in Coconut source)
    "discardAfter",  #1986 (line in Coconut source)
    "again",  #1987 (line in Coconut source)
    "mapSize",  #1988 (line in Coconut source)
    "whenFail",  #1989 (line in Coconut source)
    "expectFailure",  #1990 (line in Coconut source)
    "tabulate",  #1991 (line in Coconut source)
    "cover",  #1992 (line in Coconut source)
    "coverTable",  #1993 (line in Coconut source)
    "Confidence",  #1994 (line in Coconut source)
    "stdConfidence",  #1995 (line in Coconut source)
    "checkCoverage",  #1996 (line in Coconut source)
    "checkCoverageWith",  #1997 (line in Coconut source)
    "notEqual",  #1998 (line in Coconut source)
    "bothProperties",  #1999 (line in Coconut source)
    "eitherProperty",  #2000 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #2001 (line in Coconut source)
    "NoExpectedFailure",  #2006 (line in Coconut source)
    "recheck",  #2007 (line in Coconut source)
    "verboseCheck",  #2008 (line in Coconut source)
    "verboseCheckWith",  #2009 (line in Coconut source)
    "verboseCheckResult",  #2010 (line in Coconut source)
    "verboseCheckWithResult",  #2011 (line in Coconut source)
    "labelledExamples",  #2012 (line in Coconut source)
    "labelledExamplesWith",  #2013 (line in Coconut source)
    "quickCheckAll",  #2014 (line in Coconut source)
    "verboseCheckAll",  #2015 (line in Coconut source)
    "allProperties"]  #2016 (line in Coconut source)
