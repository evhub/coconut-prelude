#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81b422f5

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
    return Gen(  #103 (line in Coconut source)
        lambda n, r: asGen(  #104 (line in Coconut source)
            r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]  #105 (line in Coconut source)
        ).run(n, r))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #98 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #110 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #110 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #113 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #114 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #110 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #121 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #121 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #124 (line in Coconut source)
    return Gen(lambda _, r: g.run(n, r))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #121 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #128 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #128 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #131 (line in Coconut source)
    return Gen(lambda n, r: g.run(func(n), r))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #128 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #135 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #135 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #138 (line in Coconut source)
    return Gen(lambda n, r: [g.run(n, r) for _ in range(k)])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #135 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #142 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #142 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #146 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #142 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #150 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #150 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #154 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #150 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #158 (line in Coconut source)
    return (  #159 (line in Coconut source)
        (next)(  #163 (line in Coconut source)
        (filter)(pred,  #162 (line in Coconut source)
        (fmap)(lambda k: g.run(k, r),  #161 (line in Coconut source)
        iterate(lambda k: k + 1, n)))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #158 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #167 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #167 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #171 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #167 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #175 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #175 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #179 (line in Coconut source)
    return Gen(lambda n, r: find(pred, map(lambda k: g.run(k, r), range(n, 2 * n + 20))))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #175 (line in Coconut source)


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
    return _coconut_tail_call_of((fmap))(  #222 (line in Coconut source)
        lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]),  #223 (line in Coconut source)
        sample_(g))  #222 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #217 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #233 (line in Coconut source)
    if r.random() < 0.9:  #234 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #234 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #233 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _mentions(tp: T.Any, owner: T.Any) -> bool:  #237 (line in Coconut source)
    """Whether a field of type tp can hold an owner."""  #238 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #240 (line in Coconut source)


    if _coconut_where_origin_0 is owner:  #239 (line in Coconut source)
        return True  #239 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(((_mentions)(arg, owner) for arg in _coconut_where_args_0))  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #237 (line in Coconut source)


def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #243 (line in Coconut source)
    """A cls, which is owner or a variant of it, with smaller sizes for the fields that are (or contain) owners."""  #244 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #246 (line in Coconut source)
    _coconut_where_field_0 = lambda tp: _arbitrary_inside(  #247 (line in Coconut source)
        *type_parts(tp), tp  #248 (line in Coconut source)
        ) if (_mentions)(tp, owner) else arbitrary(tp)  #249 (line in Coconut source)


    return Gen(lambda n, r: cls(*(_coconut_where_field_0(tp).run(n, r) for tp in _coconut_where_types_0)))  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #243 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _arbitrary_inside(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #252 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #252 (line in Coconut source)

        _coconut_case_item_0 = origin  #258 (line in Coconut source)
        _coconut_case_item_1 = args  #258 (line in Coconut source)
        if _coconut.bool():  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #258 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #258 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            _coconut_case_elem_tp_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            return _sharing(_coconut_case_elem_tp_0, tuple)  #258 (line in Coconut source)
        _coconut_case_item_3 = args  #259 (line in Coconut source)
        if _coconut.bool():  #259 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #259 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #259 (line in Coconut source)
            _coconut_case_origin_0 = origin  #259 (line in Coconut source)
            _coconut_case_elem_tp_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #259 (line in Coconut source)
            if _coconut_case_origin_0 in (list, _abc.Sequence, _abc.Iterable):  #262 (line in Coconut source)
                return _sharing(_coconut_case_elem_tp_1, list)  #263 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_case_args_0 = _coconut_sentinel  # type: ignore  #264 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping) and _coconut_case_args_0:  # type: ignore  #264 (line in Coconut source)
            return _sharing(tuple[_coconut_case_args_0], dict)  # type: ignore  #264 (line in Coconut source)
        return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #265 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #256 (line in Coconut source)
    def _arbitrary_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #252 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_0:  #258 (line in Coconut source)
            if _coconut_match_args_len == 3:  #258 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #258 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #258 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] == Ellipsis):  #258 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_0[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_0 = True  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #258 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #258 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)

                return _coconut_tail_call_of(_sharing)(elem_tp, tuple)  #258 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #259 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #259 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #259 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_args[1])  #259 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) >= 1:  #259 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_1[0]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #259 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #259 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #262 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #259 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(elem_tp, list)  #263 (line in Coconut source)
                else:  #262 (line in Coconut source)
                    _coconut_match_check_0 = False  #259 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #264 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #264 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #264 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #264 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #264 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #264 (line in Coconut source)
                if origin in (dict, _abc.Mapping) and args:  # type: ignore  #264 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(tuple[args], dict)  # type: ignore  #264 (line in Coconut source)
                else:  # type: ignore  #264 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #264 (line in Coconut source)

        if not _coconut_match_check_0:  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #265 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_0 = True  #265 (line in Coconut source)
            if _coconut_match_check_0:  #265 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #265 (line in Coconut source)

                return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #265 (line in Coconut source)



        if _coconut_match_check_0 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_inside:', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




def _sharing(elem_tp: T.Any, build: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Gen:  #268 (line in Coconut source)
    return Gen(  #269 (line in Coconut source)
        lambda n, r:  #270 (line in Coconut source)
            (lambda k: build([arbitrary(elem_tp).run((n - 1) // k, r) for _ in range(k)])  #271 (line in Coconut source)
        )(r.randint(0, n)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sharing)  #268 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #276 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #277 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #279 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #280 (line in Coconut source)
    _coconut_where_simple_0 = [  #281 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #282 (line in Coconut source)
        if not _builtins.any(  #283 (line in Coconut source)
            ((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #284 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #276 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def arbitrary(tp: TypeForm[_coconut_typevar_A_17]=int) -> Gen[_coconut_typevar_A_17]:  #289 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #297 (line in Coconut source)
    _load_instances()  #299 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #300 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_1, _coconut_where_args_1, tp)  #298 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #289 (line in Coconut source)


@memoize()  #303 (line in Coconut source)
def _load_instances() -> None:  #304 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #305 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_instances)  #303 (line in Coconut source)


if TYPE_CHECKING:  #309 (line in Coconut source)
    @_coconut_tco  #309 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #309 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #309 (line in Coconut source)

        _coconut_case_origin_2 = origin  #312 (line in Coconut source)
        if (defines)(_coconut_case_origin_2, "__arbitrary__"):  #315 (line in Coconut source)
            return method(_coconut_case_origin_2, "__arbitrary__")(*args)  #316 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #317 (line in Coconut source)
        if _coconut_case_origin_3 is T.Any or _coconut_case_origin_3 is int:  #320 (line in Coconut source)
            return Gen(lambda n, r: r.randint(-n, n))  #321 (line in Coconut source)
        _coconut_case_item_4 = origin  #322 (line in Coconut source)
        if _coconut.bool():  #322 (line in Coconut source)
            return Gen(  #322 (line in Coconut source)
                lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #323 (line in Coconut source)
        _coconut_case_item_5 = origin  #325 (line in Coconut source)
        if _coconut.bool():  #325 (line in Coconut source)
            return Gen(lambda _, r: r.random() < 0.5)  #325 (line in Coconut source)
        _coconut_case_item_6 = origin  #326 (line in Coconut source)
        if _coconut.bool():  #326 (line in Coconut source)
            return Gen(  #326 (line in Coconut source)
                lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #327 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #329 (line in Coconut source)
        _coconut_case_tp_0 = tp  #329 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_0 is None:  #329 (line in Coconut source)
            return Gen.__pure__(None)  #329 (line in Coconut source)
        if _coconut.bool():  #330 (line in Coconut source)
            return oneof([arbitrary(a) for a in args])  #330 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_7 = origin  #332 (line in Coconut source)
        _coconut_case_item_8 = args  #332 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #332 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #332 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #332 (line in Coconut source)
            elem_tp = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #332 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #332 (line in Coconut source)
        _coconut_case_item_10 = origin  #333 (line in Coconut source)
        if _coconut.bool():  #333 (line in Coconut source)
            return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #333 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #334 (line in Coconut source)
        if _coconut_case_origin_5 in (list, _abc.Sequence, _abc.Iterable):  #334 (line in Coconut source)
            return listOf(  #334 (line in Coconut source)
                arbitrary(args[0] if args else int))  #335 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #337 (line in Coconut source)
        if _coconut_case_origin_6 in (frozenset, set, _abc.Set):  #337 (line in Coconut source)
            return (fmap)(_coconut_case_origin_6 if  #337 (line in Coconut source)
                _coconut_case_origin_6 in (frozenset, set) else frozenset,  #338 (line in Coconut source)
                listOf(arbitrary(args[0] if args else int)))  #337 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  # type: ignore  #340 (line in Coconut source)
        if _coconut_case_origin_7 in (dict, _abc.Mapping):  # type: ignore  #340 (line in Coconut source)
            return ((fmap)(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int]))))  # type: ignore  #340 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #343 (line in Coconut source)
        if _coconut_case_origin_8 is Maybe or _coconut_case_origin_8 is Just:  #343 (line in Coconut source)
            return frequency([  #343 (line in Coconut source)
                    (1, Gen.__pure__(nothing)),  #345 (line in Coconut source)
                    (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #346 (line in Coconut source)
        _coconut_case_item_11 = origin  #349 (line in Coconut source)
        if _coconut.bool():  #349 (line in Coconut source)
            return oneof([  #349 (line in Coconut source)
                    (fmap)(Left,  #351 (line in Coconut source)
                    arbitrary(args[  #352 (line in Coconut source)
                    0] if args else int)),  #351 (line in Coconut source)
                    (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #352 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            return Fun.__arbitrary__(*(args or (int, int)))  #355 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #356 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_9, "_fields"):  #359 (line in Coconut source)
            return _arbitrary_data(_coconut_case_origin_9, args, _coconut_case_origin_9)  #360 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #361 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_10, type) and _union_variants(_coconut_case_origin_10):  #364 (line in Coconut source)
            return _arbitrary_union(_coconut_case_origin_10, args)  #365 (line in Coconut source)
        raise TypeError("no Arbitrary instance for " + repr(tp))  #367 (line in Coconut source)


else:  #309 (line in Coconut source)
    @_coconut_tco  #309 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #310 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #309 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #309 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #309 (line in Coconut source)
        if not _coconut_match_check_1:  #312 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_1 = True  #312 (line in Coconut source)
            if _coconut_match_check_1:  #312 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #312 (line in Coconut source)
                args = _coconut_match_set_name_args  #312 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #315 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #316 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut_match_check_1 = False  #312 (line in Coconut source)

        if not _coconut_match_check_1:  #317 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_1 = True  #317 (line in Coconut source)
            if _coconut_match_check_1:  #317 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #317 (line in Coconut source)
                if origin is T.Any or origin is int:  #320 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #321 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    _coconut_match_check_1 = False  #317 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            if _coconut_match_args_len == 3:  #322 (line in Coconut source)
                if _coconut_match_args[0] == float:  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)

                return Gen(  #322 (line in Coconut source)
                    lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            if _coconut_match_args_len == 3:  #325 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #325 (line in Coconut source)

        if not _coconut_match_check_1:  #326 (line in Coconut source)
            if _coconut_match_args_len == 3:  #326 (line in Coconut source)
                if _coconut_match_args[0] == str:  #326 (line in Coconut source)
                    if not _coconut_match_kwargs:  #326 (line in Coconut source)
                        _coconut_match_check_1 = True  #326 (line in Coconut source)
            if _coconut_match_check_1:  #326 (line in Coconut source)

                return Gen(  #326 (line in Coconut source)
                    lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #327 (line in Coconut source)

        if not _coconut_match_check_1:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #329 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #329 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_1 = True  #329 (line in Coconut source)
            if _coconut_match_check_1:  #329 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #329 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #329 (line in Coconut source)
                if origin is type(None) or tp is None:  #329 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #329 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_1 = False  #329 (line in Coconut source)

        if not _coconut_match_check_1:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #330 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #330 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_1 = True  #330 (line in Coconut source)
            if _coconut_match_check_1:  #330 (line in Coconut source)
                args = _coconut_match_set_name_args  #330 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #330 (line in Coconut source)


        if not _coconut_match_check_1:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 3:  #332 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #332 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #332 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[1] == Ellipsis):  #332 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_4[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_1 = True  #332 (line in Coconut source)
            if _coconut_match_check_1:  #332 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #332 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #332 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #332 (line in Coconut source)

        if not _coconut_match_check_1:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #333 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_1 = True  #333 (line in Coconut source)
            if _coconut_match_check_1:  #333 (line in Coconut source)
                args = _coconut_match_set_name_args  #333 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #333 (line in Coconut source)

        if not _coconut_match_check_1:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #334 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_1 = True  #334 (line in Coconut source)
            if _coconut_match_check_1:  #334 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #334 (line in Coconut source)
                args = _coconut_match_set_name_args  #334 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #334 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #334 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #335 (line in Coconut source)
                else:  #334 (line in Coconut source)
                    _coconut_match_check_1 = False  #334 (line in Coconut source)

        if not _coconut_match_check_1:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #337 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_1 = True  #337 (line in Coconut source)
            if _coconut_match_check_1:  #337 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #337 (line in Coconut source)
                args = _coconut_match_set_name_args  #337 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #337 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #337 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #338 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut_match_check_1 = False  #337 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #340 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #340 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #340 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #340 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #340 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #340 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #340 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #340 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  # type: ignore  #340 (line in Coconut source)
                else:  # type: ignore  #340 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #340 (line in Coconut source)

        if not _coconut_match_check_1:  #343 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #343 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #343 (line in Coconut source)
                if not _coconut_match_kwargs:  #343 (line in Coconut source)
                    _coconut_match_check_1 = True  #343 (line in Coconut source)
            if _coconut_match_check_1:  #343 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #343 (line in Coconut source)
                args = _coconut_match_set_name_args  #343 (line in Coconut source)
                if origin is Maybe or origin is Just:  #343 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)([  #343 (line in Coconut source)
                            (1, Gen.__pure__(nothing)),  #345 (line in Coconut source)
                            (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #346 (line in Coconut source)
                else:  #343 (line in Coconut source)
                    _coconut_match_check_1 = False  #343 (line in Coconut source)

        if not _coconut_match_check_1:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #349 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #349 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_1 = True  #349 (line in Coconut source)
            if _coconut_match_check_1:  #349 (line in Coconut source)
                args = _coconut_match_set_name_args  #349 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #349 (line in Coconut source)
                        [(fmap)(Left,  #351 (line in Coconut source)
                        arbitrary(args[  #352 (line in Coconut source)
                        0] if args else int)),  #351 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #352 (line in Coconut source)

        if not _coconut_match_check_1:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #355 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #355 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_1 = True  #355 (line in Coconut source)
            if _coconut_match_check_1:  #355 (line in Coconut source)
                args = _coconut_match_set_name_args  #355 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #355 (line in Coconut source)

        if not _coconut_match_check_1:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #356 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #356 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_1 = True  #356 (line in Coconut source)
            if _coconut_match_check_1:  #356 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #356 (line in Coconut source)
                args = _coconut_match_set_name_args  #356 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #359 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #360 (line in Coconut source)
                else:  #359 (line in Coconut source)
                    _coconut_match_check_1 = False  #356 (line in Coconut source)

        if not _coconut_match_check_1:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #361 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #361 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #361 (line in Coconut source)
                if not _coconut_match_kwargs:  #361 (line in Coconut source)
                    _coconut_match_check_1 = True  #361 (line in Coconut source)
            if _coconut_match_check_1:  #361 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #361 (line in Coconut source)
                args = _coconut_match_set_name_args  #361 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #364 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #365 (line in Coconut source)
                else:  #364 (line in Coconut source)
                    _coconut_match_check_1 = False  #361 (line in Coconut source)

        if not _coconut_match_check_1:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #366 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_match_check_1:  #366 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #366 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #367 (line in Coconut source)



        if _coconut_match_check_1 is False:  #309 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)




_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def vector(tp: TypeForm[_coconut_typevar_A_18], k: int) -> Gen[T.List[_coconut_typevar_A_18]]:  #370 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #370 (line in Coconut source)


def _quot2(i: int) -> int:  #377 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #377 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #381 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #385 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #381 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #389 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #391 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #392 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #393 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #394 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #389 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #398 (line in Coconut source)
    if (isinstance)(xs, str):  #399 (line in Coconut source)
        return y  #399 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #398 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #402 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #407 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #409 (line in Coconut source)
    _coconut_where_removals_0 = (  #410 (line in Coconut source)
        xs[:i] + xs[i + k:]  #411 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #412 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #413 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #415 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #416 (line in Coconut source)
        for i, x in enumerate(xs)  #417 (line in Coconut source)
        for y in shrink_elem(x))  #418 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #402 (line in Coconut source)


def _shrink_tuple(  #422 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])],  #423 (line in Coconut source)
    xs: T.Tuple[T.Any, ...]  #424 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #425 (line in Coconut source)
    return (  #426 (line in Coconut source)
        xs[:i] + (y,) + xs[i + 1:]  #427 (line in Coconut source)
        for i, (x, shr) in enumerate(zip(xs, shrinkers))  #428 (line in Coconut source)
        for y in shr(x))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #422 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def shrink(tp: T.Any, x: _coconut_typevar_A_19) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #433 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #437 (line in Coconut source)
    _load_instances()  #439 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #440 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_2, _coconut_where_args_2, x)  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #433 (line in Coconut source)


if TYPE_CHECKING:  #443 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #443 (line in Coconut source)
        """shrink, given tp's origin and args."""  #443 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #468 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #474 (line in Coconut source)
        _coconut_case_x_0 = x  #446 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__shrink__"):  #446 (line in Coconut source)
            return method(_coconut_case_x_0, "__shrink__")(*args)  #446 (line in Coconut source)
        _coconut_case_item_12 = origin  #447 (line in Coconut source)
        if _coconut.bool():  #447 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #447 (line in Coconut source)
            return [False,] if _coconut_case_x_1 else []  #447 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #448 (line in Coconut source)
        _coconut_case_origin_11 = origin  #448 (line in Coconut source)
        if _coconut_case_origin_11 is int or _coconut_case_origin_11 is T.Any and (isinstance)(_coconut_case_x_2, int):  #448 (line in Coconut source)
            return ([] if (isinstance)(_coconut_case_x_2, bool) else shrinkIntegral(_coconut_case_x_2))  #449 (line in Coconut source)
        _coconut_case_item_13 = origin  #451 (line in Coconut source)
        if _coconut.bool():  #451 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #451 (line in Coconut source)
            return _shrink_float(_coconut_case_x_3)  #451 (line in Coconut source)
        _coconut_case_item_14 = origin  #452 (line in Coconut source)
        if _coconut.bool():  #452 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #452 (line in Coconut source)
            return shrinkList(lambda c: ["a",] if c != "a" else [], _coconut_case_x_4)  #452 (line in Coconut source)
        if _coconut.bool():  #453 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #453 (line in Coconut source)
            return next((shrink(a, _coconut_case_x_5) for a in args if _matches(a, _coconut_case_x_5)), [])  #453 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_15 = origin  #455 (line in Coconut source)
        _coconut_case_item_16 = args  #455 (line in Coconut source)
        if _coconut.bool():  #455 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #455 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #455 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #455 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #455 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #455 (line in Coconut source)
            return shrinkList(_coconut_partial(shrink, elem_tp), _coconut_case_x_6)  #455 (line in Coconut source)
        _coconut_case_item_18 = origin  #456 (line in Coconut source)
        if _coconut.bool():  #456 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #456 (line in Coconut source)
            return _shrink_tuple([_coconut_partial(shrink, a) for a in args], _coconut_case_x_7)  #456 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #457 (line in Coconut source)
        _coconut_case_origin_12 = origin  #457 (line in Coconut source)
        if _coconut_case_origin_12 in (list, _abc.Sequence, _abc.Iterable):  #457 (line in Coconut source)
            return shrinkList(  #457 (line in Coconut source)
                _coconut_partial(shrink, args[0] if args else int), _coconut_case_x_8)  #458 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #460 (line in Coconut source)
        _coconut_case_origin_13 = origin  #460 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #460 (line in Coconut source)
            return ((fmap)(type(_coconut_case_x_9),  #462 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(_coconut_case_x_9, key=repr))))  #461 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #464 (line in Coconut source)
        _coconut_case_origin_14 = origin  #464 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #464 (line in Coconut source)
            return ((fmap)(dict,  #466 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(_coconut_case_x_10.items()))))  #465 (line in Coconut source)
        _coconut_case_item_19 = x  #468 (line in Coconut source)
        if _coconut.bool():  #468 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Just)  #468 (line in Coconut source)
            _coconut_case_origin_15 = origin  #468 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(_coconut_case_item_19)[0]  #468 (line in Coconut source)
            if _coconut_case_origin_15 is Maybe or _coconut_case_origin_15 is Just:  #468 (line in Coconut source)
                return [nothing,] + [  #468 (line in Coconut source)
                    Just(z) for z in shrink(args[0] if args else int, _coconut_case_y_0)]  #469 (line in Coconut source)
        _coconut_case_item_20 = origin  #471 (line in Coconut source)
        _coconut_case_item_21 = x  #471 (line in Coconut source)
        if _coconut.bool():  #472 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, Left)  #472 (line in Coconut source)
            l = _coconut.fields_of(Left)(_coconut_case_item_21)[0]  #472 (line in Coconut source)
            return [Left(z) for z in shrink(args[0] if args else int, l)]  #472 (line in Coconut source)
        _coconut_case_item_22 = origin  #474 (line in Coconut source)
        _coconut_case_item_23 = x  #474 (line in Coconut source)
        if _coconut.bool():  #475 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Right)  #475 (line in Coconut source)
            r = _coconut.fields_of(Right)(_coconut_case_item_23)[0]  #475 (line in Coconut source)
            return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #475 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_x_11 = _coconut_sentinel  #477 (line in Coconut source)
        if (hasattr)(_coconut_case_x_11, "_fields") and (isinstance)(_coconut_case_x_11, _coconut_case_origin_16):  #477 (line in Coconut source)
            _coconut_where_fields_0 = tuple((getattr(_coconut_case_x_11, name) for name in _coconut_case_x_11._fields))  #481 (line in Coconut source)
            _coconut_where_types_1 = (tuple)(field_types(type(_coconut_case_x_11), args, _coconut_case_origin_16).values())  #482 (line in Coconut source)
            return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is _coconut_case_origin_16),  #478 (line in Coconut source)
                lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(_coconut_case_x_11))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #479 (line in Coconut source)

        return []  #483 (line in Coconut source)


else:  #443 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #444 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #443 (line in Coconut source)
        """shrink, given tp's origin and args."""  #443 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #443 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #443 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #443 (line in Coconut source)
        if not _coconut_match_check_2:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #446 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #446 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_6  #446 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_2 = True  #446 (line in Coconut source)
            if _coconut_match_check_2:  #446 (line in Coconut source)
                args = _coconut_match_set_name_args  #446 (line in Coconut source)
                x = _coconut_match_set_name_x  #446 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #446 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #446 (line in Coconut source)
                else:  #446 (line in Coconut source)
                    _coconut_match_check_2 = False  #446 (line in Coconut source)

        if not _coconut_match_check_2:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #447 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #447 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #447 (line in Coconut source)
                    if not _coconut_match_kwargs:  #447 (line in Coconut source)
                        _coconut_match_check_2 = True  #447 (line in Coconut source)
            if _coconut_match_check_2:  #447 (line in Coconut source)
                x = _coconut_match_set_name_x  #447 (line in Coconut source)

                return [False,] if x else []  #447 (line in Coconut source)

        if not _coconut_match_check_2:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #448 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #448 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #448 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #448 (line in Coconut source)
                if not _coconut_match_kwargs:  #448 (line in Coconut source)
                    _coconut_match_check_2 = True  #448 (line in Coconut source)
            if _coconut_match_check_2:  #448 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #448 (line in Coconut source)
                x = _coconut_match_set_name_x  #448 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #448 (line in Coconut source)

                    if (isinstance)(x, bool):  #449 (line in Coconut source)
                        return []  #449 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #449 (line in Coconut source)
                else:  #448 (line in Coconut source)
                    _coconut_match_check_2 = False  #448 (line in Coconut source)

        if not _coconut_match_check_2:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #451 (line in Coconut source)
                if _coconut_match_args[0] == float:  #451 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #451 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #451 (line in Coconut source)
                    if not _coconut_match_kwargs:  #451 (line in Coconut source)
                        _coconut_match_check_2 = True  #451 (line in Coconut source)
            if _coconut_match_check_2:  #451 (line in Coconut source)
                x = _coconut_match_set_name_x  #451 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #451 (line in Coconut source)

        if not _coconut_match_check_2:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                if _coconut_match_args[0] == str:  #452 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #452 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #452 (line in Coconut source)
                    if not _coconut_match_kwargs:  #452 (line in Coconut source)
                        _coconut_match_check_2 = True  #452 (line in Coconut source)
            if _coconut_match_check_2:  #452 (line in Coconut source)
                x = _coconut_match_set_name_x  #452 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #452 (line in Coconut source)

        if not _coconut_match_check_2:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #453 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #453 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #453 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #453 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_12  #453 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #453 (line in Coconut source)
                    if not _coconut_match_kwargs:  #453 (line in Coconut source)
                        _coconut_match_check_2 = True  #453 (line in Coconut source)
            if _coconut_match_check_2:  #453 (line in Coconut source)
                args = _coconut_match_set_name_args  #453 (line in Coconut source)
                x = _coconut_match_set_name_x  #453 (line in Coconut source)

                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #453 (line in Coconut source)


        if not _coconut_match_check_2:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #455 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #455 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #455 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2) and (_coconut_match_temp_14[1] == Ellipsis):  #455 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_14[0]  #455 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_2 = True  #455 (line in Coconut source)
            if _coconut_match_check_2:  #455 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #455 (line in Coconut source)
                x = _coconut_match_set_name_x  #455 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #455 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #455 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #455 (line in Coconut source)

        if not _coconut_match_check_2:  #456 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #456 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #456 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #456 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #456 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_16  #456 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #456 (line in Coconut source)
                    if not _coconut_match_kwargs:  #456 (line in Coconut source)
                        _coconut_match_check_2 = True  #456 (line in Coconut source)
            if _coconut_match_check_2:  #456 (line in Coconut source)
                args = _coconut_match_set_name_args  #456 (line in Coconut source)
                x = _coconut_match_set_name_x  #456 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #456 (line in Coconut source)

        if not _coconut_match_check_2:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #457 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #457 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #457 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #457 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #457 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #457 (line in Coconut source)
                if not _coconut_match_kwargs:  #457 (line in Coconut source)
                    _coconut_match_check_2 = True  #457 (line in Coconut source)
            if _coconut_match_check_2:  #457 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #457 (line in Coconut source)
                args = _coconut_match_set_name_args  #457 (line in Coconut source)
                x = _coconut_match_set_name_x  #457 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #457 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #457 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #458 (line in Coconut source)
                else:  #457 (line in Coconut source)
                    _coconut_match_check_2 = False  #457 (line in Coconut source)

        if not _coconut_match_check_2:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #460 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #460 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #460 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #460 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_21  #460 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_22  #460 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_2 = True  #460 (line in Coconut source)
            if _coconut_match_check_2:  #460 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #460 (line in Coconut source)
                args = _coconut_match_set_name_args  #460 (line in Coconut source)
                x = _coconut_match_set_name_x  #460 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #460 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x),  #462 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #461 (line in Coconut source)
                else:  #460 (line in Coconut source)
                    _coconut_match_check_2 = False  #460 (line in Coconut source)

        if not _coconut_match_check_2:  #464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #464 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #464 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #464 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #464 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #464 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_24  #464 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_25  #464 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #464 (line in Coconut source)
                if not _coconut_match_kwargs:  #464 (line in Coconut source)
                    _coconut_match_check_2 = True  #464 (line in Coconut source)
            if _coconut_match_check_2:  #464 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #464 (line in Coconut source)
                args = _coconut_match_set_name_args  #464 (line in Coconut source)
                x = _coconut_match_set_name_x  #464 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #464 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict,  #466 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #465 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    _coconut_match_check_2 = False  #464 (line in Coconut source)

        if not _coconut_match_check_2:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #468 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #468 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #468 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #468 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #468 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just):  #468 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #468 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #468 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28[0]  #468 (line in Coconut source)
                        if not _coconut_match_kwargs:  #468 (line in Coconut source)
                            _coconut_match_check_2 = True  #468 (line in Coconut source)
            if _coconut_match_check_2:  #468 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #468 (line in Coconut source)
                args = _coconut_match_set_name_args  #468 (line in Coconut source)
                y = _coconut_match_set_name_y  #468 (line in Coconut source)
                if origin is Maybe or origin is Just:  #468 (line in Coconut source)

                    return [nothing,] + [  #468 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #469 (line in Coconut source)
                else:  #468 (line in Coconut source)
                    _coconut_match_check_2 = False  #468 (line in Coconut source)

        if not _coconut_match_check_2:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #471 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #471 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #471 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #471 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2]  #471 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Left):  #471 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Left, 'Left', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #471 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_30[0]  #471 (line in Coconut source)
                            if not _coconut_match_kwargs:  #471 (line in Coconut source)
                                _coconut_match_check_2 = True  #471 (line in Coconut source)
            if _coconut_match_check_2:  #471 (line in Coconut source)
                args = _coconut_match_set_name_args  #471 (line in Coconut source)
                l = _coconut_match_set_name_l  #471 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #472 (line in Coconut source)

        if not _coconut_match_check_2:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #474 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #474 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #474 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #474 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2]  #474 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Right):  #474 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #474 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #474 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_32[0]  #474 (line in Coconut source)
                            if not _coconut_match_kwargs:  #474 (line in Coconut source)
                                _coconut_match_check_2 = True  #474 (line in Coconut source)
            if _coconut_match_check_2:  #474 (line in Coconut source)
                args = _coconut_match_set_name_args  #474 (line in Coconut source)
                r = _coconut_match_set_name_r  #474 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #475 (line in Coconut source)

        if not _coconut_match_check_2:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #477 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #477 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #477 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_33  #477 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_34  #477 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_2 = True  #477 (line in Coconut source)
            if _coconut_match_check_2:  #477 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #477 (line in Coconut source)
                args = _coconut_match_set_name_args  #477 (line in Coconut source)
                x = _coconut_match_set_name_x  #477 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #477 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #481 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #482 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #478 (line in Coconut source)
                        lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #479 (line in Coconut source)

                else:  #477 (line in Coconut source)
                    _coconut_match_check_2 = False  #477 (line in Coconut source)

        if not _coconut_match_check_2:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 3:  #483 (line in Coconut source)
                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                    _coconut_match_check_2 = True  #483 (line in Coconut source)
            if _coconut_match_check_2:  #483 (line in Coconut source)

                return []  #483 (line in Coconut source)



        if _coconut_match_check_2 is False:  #443 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args, _coconut_match_kwargs)  #443 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #486 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #487 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #486 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #493 (line in Coconut source)
if TYPE_CHECKING:  #493 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_20'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #493 (line in Coconut source)
        __match_args__ = ('getPositive',)  #493 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_20'):  #493 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #493 (line in Coconut source)
        @_coconut.property  #493 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_20':  #493 (line in Coconut source)
            raise _coconut.NotImplementedError()  #493 (line in Coconut source)
else:  #493 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_20')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #493 (line in Coconut source)
        __slots__ = ()  #493 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #493 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #497 (line in Coconut source)

    __slots__ = ()  #493 (line in Coconut source)
    _coconut_is_data = True  #493 (line in Coconut source)
    __match_args__ = ('getPositive',)  #493 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #493 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #493 (line in Coconut source)
    def __eq__(self, other):  #493 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #493 (line in Coconut source)
    def __hash__(self):  #493 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #493 (line in Coconut source)
    if not TYPE_CHECKING:  #493 (line in Coconut source)
        getPositive: _coconut_typevar_A_20  #493 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #493 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #493 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #493 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #493 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #493 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #493 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #493 (line in Coconut source)

    @classmethod  #499 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #500 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #501 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #503 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, T.cast(T.Any, self.getPositive)) if y > 0)  #504 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #504 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #507 (line in Coconut source)
if TYPE_CHECKING:  #507 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_21'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #507 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #507 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_21'):  #507 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #507 (line in Coconut source)
        @_coconut.property  #507 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_21':  #507 (line in Coconut source)
            raise _coconut.NotImplementedError()  #507 (line in Coconut source)
else:  #507 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_21')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #507 (line in Coconut source)
        __slots__ = ()  #507 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_21], _coconut.typing.Generic[_coconut_typevar_A_21]):  #507 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #510 (line in Coconut source)

    __slots__ = ()  #507 (line in Coconut source)
    _coconut_is_data = True  #507 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #507 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #507 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #507 (line in Coconut source)
    def __eq__(self, other):  #507 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #507 (line in Coconut source)
    def __hash__(self):  #507 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #507 (line in Coconut source)
    if not TYPE_CHECKING:  #507 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_21  #507 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #507 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #507 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #507 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #507 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #507 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #507 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #507 (line in Coconut source)

    @classmethod  #512 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #513 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #514 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #516 (line in Coconut source)
        return (NonNegative(y)  #518 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonNegative))  #519 (line in Coconut source)
            if y >= 0)  #520 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #517 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #524 (line in Coconut source)
if TYPE_CHECKING:  #524 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_22'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #524 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #524 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_22'):  #524 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #524 (line in Coconut source)
        @_coconut.property  #524 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_22':  #524 (line in Coconut source)
            raise _coconut.NotImplementedError()  #524 (line in Coconut source)
else:  #524 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_22')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #524 (line in Coconut source)
        __slots__ = ()  #524 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_22], _coconut.typing.Generic[_coconut_typevar_A_22]):  #524 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #527 (line in Coconut source)

    __slots__ = ()  #524 (line in Coconut source)
    _coconut_is_data = True  #524 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #524 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #524 (line in Coconut source)
    def __eq__(self, other):  #524 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #524 (line in Coconut source)
    def __hash__(self):  #524 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #524 (line in Coconut source)
    if not TYPE_CHECKING:  #524 (line in Coconut source)
        getNonZero: _coconut_typevar_A_22  #524 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #524 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #524 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #524 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #524 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #524 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #524 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #524 (line in Coconut source)

    @classmethod  #529 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #530 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #531 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #533 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #534 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #534 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #537 (line in Coconut source)
if TYPE_CHECKING:  #537 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #537 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #537 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_23]'):  #537 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #537 (line in Coconut source)
        @_coconut.property  #537 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_23]':  #537 (line in Coconut source)
            raise _coconut.NotImplementedError()  #537 (line in Coconut source)
else:  #537 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #537 (line in Coconut source)
        __slots__ = ()  #537 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #537 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #541 (line in Coconut source)

    __slots__ = ()  #537 (line in Coconut source)
    _coconut_is_data = True  #537 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #537 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #537 (line in Coconut source)
    def __eq__(self, other):  #537 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #537 (line in Coconut source)
    def __hash__(self):  #537 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #537 (line in Coconut source)
    if not TYPE_CHECKING:  #537 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_23]  #537 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #537 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #537 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #537 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #537 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #537 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #537 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #537 (line in Coconut source)

    @classmethod  #543 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #544 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #545 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #547 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #548 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #548 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #554 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #568 (line in Coconut source)


    __slots__ = ()  #554 (line in Coconut source)
    _coconut_is_data = True  #554 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #554 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #554 (line in Coconut source)
    def __eq__(self, other):  #554 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #554 (line in Coconut source)
    def __hash__(self):  #554 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #554 (line in Coconut source)
    if not TYPE_CHECKING:  #554 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #554 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]  #554 (line in Coconut source)
        labels: T.Tuple[str, ...]  #554 (line in Coconut source)
        messages: T.Tuple[str, ...]  #554 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #554 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #554 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #554 (line in Coconut source)
        options: T.Dict[str, T.Any]  #554 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #554 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #554 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #554 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #554 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #554 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #554 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #554 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #554 (line in Coconut source)
    def __new__(cls,  #554 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #555 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]=(),  #556 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #557 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #558 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #559 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #560 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #561 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #562 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #563 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #554 (line in Coconut source)
    if not TYPE_CHECKING:  #554 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #554 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #554 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #554 (line in Coconut source)

class Discard(Exception):  #571 (line in Coconut source)
    """What discard raises."""  #572 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #575 (line in Coconut source)
    __slots__ = ()  #575 (line in Coconut source)
    _coconut_is_data = True  #575 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #575 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #575 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #575 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #575 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #575 (line in Coconut source)
    def __eq__(self, other):  #575 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #575 (line in Coconut source)
    def __hash__(self):  #575 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #575 (line in Coconut source)
    if not TYPE_CHECKING:  #575 (line in Coconut source)
        outcome: _Outcome  #575 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #575 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #575 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #575 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #575 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #575 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #575 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #575 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #575 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #575 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #575 (line in Coconut source)
    if not TYPE_CHECKING:  #575 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #575 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #575 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #575 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #578 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #582 (line in Coconut source)
    __slots__ = ()  #578 (line in Coconut source)
    _coconut_is_data = True  #578 (line in Coconut source)
    __match_args__ = ('rose',)  #578 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #578 (line in Coconut source)
    def __eq__(self, other):  #578 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #578 (line in Coconut source)
    def __hash__(self):  #578 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #578 (line in Coconut source)
    if not TYPE_CHECKING:  #578 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #578 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #578 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #578 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #578 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #578 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #578 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #578 (line in Coconut source)

    def __repr__(self) -> str:  #583 (line in Coconut source)
        return "<Property>"  #583 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #583 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #586 (line in Coconut source)
    return _Rose(_Outcome(ok))  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #586 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #590 (line in Coconut source)
    try:  #591 (line in Coconut source)
        result = func()  #592 (line in Coconut source)
    except Discard:  #593 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #594 (line in Coconut source)
    except Exception as err:  #595 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #596 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #590 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #600 (line in Coconut source)
    import inspect  #601 (line in Coconut source)
    hints = T.get_type_hints(func)  #602 (line in Coconut source)
    return [  #603 (line in Coconut source)
        hints.get(p.name, T.Any)  #604 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #605 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (  #606 (line in Coconut source)
            p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #600 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _function_property(  #612 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #613 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #614 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=()  #615 (line in Coconut source)
    ) -> Property:  #616 (line in Coconut source)
    if not types:  #617 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #617 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #617 (line in Coconut source)
        arbitrary(types[0]),  #618 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #619 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #612 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def property(prop: T.Any) -> Property:  #624 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #631 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #632 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #633 (line in Coconut source)
    if TYPE_CHECKING:  #633 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #633 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #633 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #633 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #633 (line in Coconut source)
            _coconut_case_match_check_0 = True  #633 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #633 (line in Coconut source)
        if TYPE_CHECKING:  #633 (line in Coconut source)
            try: assert _coconut.isinstance(prop, Property)  #633 (line in Coconut source)
            finally: pass  #633 (line in Coconut source)
        return prop  #634 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #635 (line in Coconut source)
        if TYPE_CHECKING:  #635 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #635 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, Property)  #635 (line in Coconut source)
            finally: pass  #635 (line in Coconut source)
        _coconut_case_match_check_0 = True  #635 (line in Coconut source)
        if _coconut_case_match_check_0:  #635 (line in Coconut source)
            _coconut_case_match_check_0 = False  #635 (line in Coconut source)
            if not _coconut_case_match_check_0:  #635 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #635 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #635 (line in Coconut source)

            if not _coconut_case_match_check_0:  #635 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #635 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #635 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #635 (line in Coconut source)
            if TYPE_CHECKING:  #635 (line in Coconut source)
                try: assert _coconut.isinstance(prop, bool) or prop is None  #635 (line in Coconut source)
                finally: pass  #635 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #636 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #637 (line in Coconut source)
        if TYPE_CHECKING:  #637 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #637 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, bool) and prop is not None  #637 (line in Coconut source)
            finally: pass  #637 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #637 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut_matched_fields  #637 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #637 (line in Coconut source)
                _coconut_case_match_check_0 = True  #637 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #637 (line in Coconut source)
            if TYPE_CHECKING:  #637 (line in Coconut source)
                try: assert _coconut.isinstance(prop, IO)  #637 (line in Coconut source)
                finally: pass  #637 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #638 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #639 (line in Coconut source)
        if TYPE_CHECKING:  #639 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #639 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #639 (line in Coconut source)
            finally: pass  #639 (line in Coconut source)
        _coconut_case_match_check_0 = True  #639 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #639 (line in Coconut source)
            _coconut_case_match_check_0 = False  #639 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #639 (line in Coconut source)
            if TYPE_CHECKING:  #639 (line in Coconut source)
                assert type(prop) is tuple and not prop  #639 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #640 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #641 (line in Coconut source)
        if TYPE_CHECKING:  #641 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #641 (line in Coconut source)
        _coconut_case_match_check_0 = True  #641 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #641 (line in Coconut source)
            _coconut_case_match_check_0 = False  #641 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                assert callable(prop)  #641 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #642 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #632 (line in Coconut source)
        if TYPE_CHECKING:  #632 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #632 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #632 (line in Coconut source)
                _coconut.match_already_handled()  #632 (line in Coconut source)
            else:  #632 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #632 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #632 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #624 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _with_arg(show_arg: _coconut.typing.Callable[[], str], rose: _Rose) -> _Rose:  #646 (line in Coconut source)
    """An argument for a test, which is only shown now if the test failed (most of them don't)."""  #647 (line in Coconut source)
    _coconut_where_arg_0 = show_arg() if rose.outcome.ok is False else show_arg  #649 (line in Coconut source)


    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(_coconut_where_arg_0,) + rose.outcome.args))  #648 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #646 (line in Coconut source)


def _shown_args(outcome: _Outcome) -> T.List[str]:  #652 (line in Coconut source)
    return [arg if (isinstance)(arg, str) else arg() for arg in outcome.args]  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_args)  #652 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def _rose_for(  #656 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #657 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #658 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #659 (line in Coconut source)
    n: int,  #660 (line in Coconut source)
    seed: int,  #661 (line in Coconut source)
    x: T.Any  #662 (line in Coconut source)
    ) -> _Rose:  #663 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #664 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #666 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(_coconut_partial(show_arg, x), rose), _coconut_where_rose_0)  #668 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #665 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #656 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def _for_all_rose(  #671 (line in Coconut source)
    gen: Gen,  #672 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #673 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #674 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #675 (line in Coconut source)
    n: int,  #676 (line in Coconut source)
    r: _random.Random  #677 (line in Coconut source)
    ) -> _Rose:  #678 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #680 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #679 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #671 (line in Coconut source)


def forAllShrinkShow(  #683 (line in Coconut source)
    gen: Gen,  #684 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #685 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #686 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #687 (line in Coconut source)
    ) -> Property:  #688 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #691 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #683 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def forAllShrink(  #695 (line in Coconut source)
    gen: Gen,  #696 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #697 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #698 (line in Coconut source)
    ) -> Property:  #699 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #695 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #706 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #706 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #714 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #714 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #718 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #718 (line in Coconut source)


@_coconut_tco  #722 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #722 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #722 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #726 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #726 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #730 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #734 (line in Coconut source)
    if cond:  #735 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #735 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #735 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #730 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #741 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #746 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #741 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #752 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #756 (line in Coconut source)
    if x == y:  #757 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #757 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " /= " + show(y), False)  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #752 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #760 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #760 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #768 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #768 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #776 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #776 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #783 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #786 (line in Coconut source)
    if cond:  #787 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #787 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #783 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #790 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #793 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #790 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #797 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #797 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def once(prop: T.Any) -> Property:  #804 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #804 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #811 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #818 (line in Coconut source)


    return (_Rose(_Outcome(  #812 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #813 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #814 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #815 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #816 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #812 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #811 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #821 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #825 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #821 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #829 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #831 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #830 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #829 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #834 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #838 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #839 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #834 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #845 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #858 (line in Coconut source)


    __slots__ = ()  #845 (line in Coconut source)
    _coconut_is_data = True  #845 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #845 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #845 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #845 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #845 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #845 (line in Coconut source)
    def __eq__(self, other):  #845 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #845 (line in Coconut source)
    def __hash__(self):  #845 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #845 (line in Coconut source)
    if not TYPE_CHECKING:  #845 (line in Coconut source)
        maxSuccess: int  #845 (line in Coconut source)
        maxDiscardRatio: int  #845 (line in Coconut source)
        maxSize: int  #845 (line in Coconut source)
        maxShrinks: int  #845 (line in Coconut source)
        chatty: bool  #845 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #845 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #845 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #845 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #845 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #845 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #845 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #845 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #845 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #845 (line in Coconut source)
    def __new__(cls,  #845 (line in Coconut source)
        maxSuccess: int=100,  #846 (line in Coconut source)
        maxDiscardRatio: int=10,  #847 (line in Coconut source)
        maxSize: int=100,  #848 (line in Coconut source)
        maxShrinks: int=1000,  #849 (line in Coconut source)
        chatty: bool=True,  #850 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #851 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #852 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #845 (line in Coconut source)
    if not TYPE_CHECKING:  #845 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #845 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #845 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #845 (line in Coconut source)

stdArgs = Args()  #861 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #864 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #867 (line in Coconut source)
    __slots__ = ()  #864 (line in Coconut source)
    if TYPE_CHECKING:  #864 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #864 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #864 (line in Coconut source)
    else:  #864 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #864 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #864 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #868 (line in Coconut source)
    __slots__ = ()  #868 (line in Coconut source)
    _coconut_is_data = True  #868 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #868 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #868 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #868 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #868 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #868 (line in Coconut source)
    def __eq__(self, other):  #868 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #868 (line in Coconut source)
    def __hash__(self):  #868 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #868 (line in Coconut source)
    if not TYPE_CHECKING:  #868 (line in Coconut source)
        numTests: int  #868 (line in Coconut source)
        labels: T.Dict[str, int]  #868 (line in Coconut source)
        output: str  #868 (line in Coconut source)
        numDiscarded: int  #868 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #868 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #868 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #868 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #868 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #868 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #868 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #868 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #868 (line in Coconut source)
    def __new__(cls,  #868 (line in Coconut source)
        numTests: int,  #869 (line in Coconut source)
        labels: T.Dict[str, int],  #870 (line in Coconut source)
        output: str,  #871 (line in Coconut source)
        numDiscarded: int=0,  #872 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #873 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #868 (line in Coconut source)
    if not TYPE_CHECKING:  #868 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #868 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #868 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #868 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #875 (line in Coconut source)
    __slots__ = ()  #875 (line in Coconut source)
    _coconut_is_data = True  #875 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #875 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #875 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #875 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #875 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #875 (line in Coconut source)
    def __eq__(self, other):  #875 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #875 (line in Coconut source)
    def __hash__(self):  #875 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #875 (line in Coconut source)
    if not TYPE_CHECKING:  #875 (line in Coconut source)
        numTests: int  #875 (line in Coconut source)
        numDiscarded: int  #875 (line in Coconut source)
        output: str  #875 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #875 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #875 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #875 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #875 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #875 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #875 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #875 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #875 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #876 (line in Coconut source)
    __slots__ = ()  #876 (line in Coconut source)
    _coconut_is_data = True  #876 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #876 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #876 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #876 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #876 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #876 (line in Coconut source)
    def __eq__(self, other):  #876 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #876 (line in Coconut source)
    def __hash__(self):  #876 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #876 (line in Coconut source)
    if not TYPE_CHECKING:  #876 (line in Coconut source)
        numTests: int  #876 (line in Coconut source)
        numShrinks: int  #876 (line in Coconut source)
        failingTestCase: T.List[str]  #876 (line in Coconut source)
        reason: str  #876 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #876 (line in Coconut source)
        output: str  #876 (line in Coconut source)
        usedSeed: int  #876 (line in Coconut source)
        usedSize: int  #876 (line in Coconut source)
        numDiscarded: int  #876 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #876 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #876 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #876 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #876 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #876 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #876 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #876 (line in Coconut source)
    def __new__(cls,  #876 (line in Coconut source)
        numTests: int,  #877 (line in Coconut source)
        numShrinks: int,  #878 (line in Coconut source)
        failingTestCase: T.List[str],  #879 (line in Coconut source)
        reason: str,  #880 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #881 (line in Coconut source)
        output: str,  #882 (line in Coconut source)
        usedSeed: int=0,  #883 (line in Coconut source)
        usedSize: int=0,  #884 (line in Coconut source)
        numDiscarded: int=0):  #885 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #876 (line in Coconut source)
    if not TYPE_CHECKING:  #876 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #876 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #876 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #876 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #887 (line in Coconut source)
    __slots__ = ()  #887 (line in Coconut source)
    _coconut_is_data = True  #887 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #887 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #887 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #887 (line in Coconut source)
    def __eq__(self, other):  #887 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #887 (line in Coconut source)
    def __hash__(self):  #887 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #887 (line in Coconut source)
    if not TYPE_CHECKING:  #887 (line in Coconut source)
        numTests: int  #887 (line in Coconut source)
        output: str  #887 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #887 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #887 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #887 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #887 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #887 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #887 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #887 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #887 (line in Coconut source)


if TYPE_CHECKING:  #864 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #864 (line in Coconut source)
else:  #864 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #864 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #864 (line in Coconut source)
    Result = _coconut_union_Result  #864 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #890 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #893 (line in Coconut source)
    return (isinstance)(result, Success)  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #890 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #897 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #897 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #901 (line in Coconut source)
    _coconut_where_steps_0 = (  #903 (line in Coconut source)
        (list)(  #907 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None,  #904 (line in Coconut source)
            max_shrinks + 1))))  #905 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #902 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #901 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #911 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #911 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #915 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #915 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #918 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #918 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #922 (line in Coconut source)
    return "".join(  #923 (line in Coconut source)
        ("\n" + str(round(100 * k / passed)) + "% " + name  #924 (line in Coconut source)
        for name, k in _by_frequency(labels)))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #922 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #929 (line in Coconut source)
    return "".join(  #930 (line in Coconut source)
        (f"\n\n{name} ({total} in total):" + "".join(  #931 (line in Coconut source)
            (f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)))  #932 (line in Coconut source)
        for name, counts in tables.items()  #934 (line in Coconut source)
        for total in [sum(counts.values()),]))  #935 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #929 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #939 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #947 (line in Coconut source)

    __slots__ = ()  #939 (line in Coconut source)
    _coconut_is_data = True  #939 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #939 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #939 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #939 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #939 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #939 (line in Coconut source)
    def __eq__(self, other):  #939 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #939 (line in Coconut source)
    def __hash__(self):  #939 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #939 (line in Coconut source)
    if not TYPE_CHECKING:  #939 (line in Coconut source)
        passed: int  #939 (line in Coconut source)
        discarded: int  #939 (line in Coconut source)
        labels: T.Dict[str, int]  #939 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #939 (line in Coconut source)
        options: T.Dict[str, T.Any]  #939 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #939 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #939 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #939 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #939 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #939 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #939 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #939 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #939 (line in Coconut source)
    def __new__(cls,  #939 (line in Coconut source)
        passed: int=0,  #940 (line in Coconut source)
        discarded: int=0,  #941 (line in Coconut source)
        labels: T.Dict[str, int]={},  #942 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #943 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #944 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #945 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #939 (line in Coconut source)
    if not TYPE_CHECKING:  #939 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #939 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #939 (line in Coconut source)

    @_coconut_tco  #949 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #949 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #949 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #949 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #952 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #952 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #956 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #960 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #961 (line in Coconut source)
    _coconut_where_failed_0 = ident(  #962 (line in Coconut source)
        _coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #963 (line in Coconut source)
    _coconut_where_shown_0 = _shown_args(_coconut_where_failed_0)  #965 (line in Coconut source)
    _coconut_where_reason_0 = ((  #966 (line in Coconut source)
        "Falsified"  #967 (line in Coconut source)
        if _coconut_where_failed_0.error is None  #968 (line in Coconut source)
        else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if  #969 (line in Coconut source)
        (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #966 (line in Coconut source)
    _coconut_where_output_0 = (  #971 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #972 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #973 (line in Coconut source)
        + "".join(("\n" + line for line in _coconut_where_shown_0 + list(_coconut_where_failed_0.messages))))  #974 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #957 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, _coconut_where_shown_0, _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #958 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #956 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #981 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #986 (line in Coconut source)


    __slots__ = ()  #981 (line in Coconut source)
    _coconut_is_data = True  #981 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #981 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #981 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #981 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #981 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #981 (line in Coconut source)
    def __eq__(self, other):  #981 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #981 (line in Coconut source)
    def __hash__(self):  #981 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #981 (line in Coconut source)
    if not TYPE_CHECKING:  #981 (line in Coconut source)
        certainty: int  #981 (line in Coconut source)
        tolerance: float  #981 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #981 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #981 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #981 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #981 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #981 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #981 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #981 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #981 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #989 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #992 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #993 (line in Coconut source)

    __slots__ = ()  #992 (line in Coconut source)
    _coconut_is_data = True  #992 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #992 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #992 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #992 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #992 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #992 (line in Coconut source)
    def __eq__(self, other):  #992 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #992 (line in Coconut source)
    def __hash__(self):  #992 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #992 (line in Coconut source)
    if not TYPE_CHECKING:  #992 (line in Coconut source)
        what: str  #992 (line in Coconut source)
        count: int  #992 (line in Coconut source)
        total: int  #992 (line in Coconut source)
        wanted: float  #992 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #992 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #992 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #992 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #992 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #992 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #992 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #992 (line in Coconut source)

    def bound(self, p: float) -> float:  #995 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #996 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #998 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #999 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #1000 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #997 (line in Coconut source)


    def warning(  #1002 (line in Coconut source)
        self  #1003 (line in Coconut source)
        ) -> str:  #1004 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #1004 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #1002 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #1007 (line in Coconut source)
    return [  #1008 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #1009 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #1010 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #1011 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #1012 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #1007 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #1016 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #1017 (line in Coconut source)
    return "".join(  #1018 (line in Coconut source)
        ("\n" + c.warning()  #1019 (line in Coconut source)
        for c in _coverage(run)  #1020 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #1016 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #1025 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #1028 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #1025 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #1026 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #1025 (line in Coconut source)


def _passed(run: _Run) -> Result:  #1031 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #1032 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(  #1042 (line in Coconut source)
        ("\n" + c.warning()  #1043 (line in Coconut source)
        for c in _coverage(run)  #1044 (line in Coconut source)
        if c.count < c.total * c.wanted / 100))  #1045 (line in Coconut source)


    return Success(  #1033 (line in Coconut source)
        run.passed,  #1034 (line in Coconut source)
        dict(run.labels),  #1035 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #1036 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #1037 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #1038 (line in Coconut source)
        run.discarded,  #1039 (line in Coconut source)
        run.tables)  #1040 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #1031 (line in Coconut source)


if TYPE_CHECKING:  #1049 (line in Coconut source)
    @_coconut_tco  #1049 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #1049 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1049 (line in Coconut source)

        if not run.options.get("expect", True):  #1052 (line in Coconut source)
            return run.finish(  #1052 (line in Coconut source)
                NoExpectedFailure(  #1053 (line in Coconut source)
                    run.passed,  #1054 (line in Coconut source)
                    f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1055 (line in Coconut source)
        if "checkCoverage" not in run.options:  #1058 (line in Coconut source)
            return run.finish(_passed(run))  #1058 (line in Coconut source)
        if _not_covered(run):  #1059 (line in Coconut source)
            return run.finish(  #1059 (line in Coconut source)
                Failure(  #1060 (line in Coconut source)
                    run.passed,  #1061 (line in Coconut source)
                    0, [],  #1062 (line in Coconut source)
                    "Insufficient coverage",  #1064 (line in Coconut source)
                    None,  #1065 (line in Coconut source)
                    f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1066 (line in Coconut source)
                        run)))  #1067 (line in Coconut source)
        _coconut_case_run_0 = _coconut_sentinel  #1071 (line in Coconut source)
        if _surely_covered(_coconut_case_run_0):  #1071 (line in Coconut source)
            return _coconut_case_run_0.finish(_passed(_coconut_case_run_0))  #1071 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
        _coconut_case_run_1 = _coconut_sentinel  #1073 (line in Coconut source)
        return _coconut_case_run_1._replace(options=_coconut_case_run_1.options | {"maxSuccess": 2 * _coconut_case_run_1.passed})  #1073 (line in Coconut source)


else:  #1049 (line in Coconut source)
    @_coconut_tco  #1049 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #1050 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1049 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1049 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1049 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1049 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1049 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1049 (line in Coconut source)
        if not _coconut_match_check_3:  #1052 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1052 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1052 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1052 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_38  #1052 (line in Coconut source)
                if not _coconut_match_kwargs:  #1052 (line in Coconut source)
                    _coconut_match_check_3 = True  #1052 (line in Coconut source)
            if _coconut_match_check_3:  #1052 (line in Coconut source)
                run = _coconut_match_set_name_run  #1052 (line in Coconut source)
                if not run.options.get("expect", True):  #1052 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1052 (line in Coconut source)
                        NoExpectedFailure(  #1053 (line in Coconut source)
                            run.passed,  #1054 (line in Coconut source)
                            f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1055 (line in Coconut source)
                else:  #1052 (line in Coconut source)
                    _coconut_match_check_3 = False  #1052 (line in Coconut source)

        if not _coconut_match_check_3:  #1058 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1058 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1058 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1058 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_39  #1058 (line in Coconut source)
                if not _coconut_match_kwargs:  #1058 (line in Coconut source)
                    _coconut_match_check_3 = True  #1058 (line in Coconut source)
            if _coconut_match_check_3:  #1058 (line in Coconut source)
                run = _coconut_match_set_name_run  #1058 (line in Coconut source)
                if "checkCoverage" not in run.options:  #1058 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1058 (line in Coconut source)
                else:  #1058 (line in Coconut source)
                    _coconut_match_check_3 = False  #1058 (line in Coconut source)

        if not _coconut_match_check_3:  #1059 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1059 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1059 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1059 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_40  #1059 (line in Coconut source)
                if not _coconut_match_kwargs:  #1059 (line in Coconut source)
                    _coconut_match_check_3 = True  #1059 (line in Coconut source)
            if _coconut_match_check_3:  #1059 (line in Coconut source)
                run = _coconut_match_set_name_run  #1059 (line in Coconut source)
                if _not_covered(run):  #1059 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1059 (line in Coconut source)
                        Failure(  #1060 (line in Coconut source)
                            run.passed,  #1061 (line in Coconut source)
                            0, [],  #1062 (line in Coconut source)
                            "Insufficient coverage",  #1064 (line in Coconut source)
                            None,  #1065 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1066 (line in Coconut source)
                                run)))  #1067 (line in Coconut source)
                else:  #1059 (line in Coconut source)
                    _coconut_match_check_3 = False  #1059 (line in Coconut source)

        if not _coconut_match_check_3:  #1071 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1071 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1071 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1071 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_41  #1071 (line in Coconut source)
                if not _coconut_match_kwargs:  #1071 (line in Coconut source)
                    _coconut_match_check_3 = True  #1071 (line in Coconut source)
            if _coconut_match_check_3:  #1071 (line in Coconut source)
                run = _coconut_match_set_name_run  #1071 (line in Coconut source)
                if _surely_covered(run):  #1071 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1071 (line in Coconut source)

                else:  #1071 (line in Coconut source)
                    _coconut_match_check_3 = False  #1071 (line in Coconut source)

        if not _coconut_match_check_3:  #1073 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1073 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1073 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1073 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_42  #1073 (line in Coconut source)
                if not _coconut_match_kwargs:  #1073 (line in Coconut source)
                    _coconut_match_check_3 = True  #1073 (line in Coconut source)
            if _coconut_match_check_3:  #1073 (line in Coconut source)
                run = _coconut_match_set_name_run  #1073 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #1073 (line in Coconut source)



        if _coconut_match_check_3 is False:  #1049 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args, _coconut_match_kwargs)  #1049 (line in Coconut source)




if TYPE_CHECKING:  #1076 (line in Coconut source)
    @_coconut_tco  #1076 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #1076 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1076 (line in Coconut source)

        if run.passed >= run.options["maxSuccess"]:  #1079 (line in Coconut source)
            return _enough_passed(run)  #1079 (line in Coconut source)
        if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1080 (line in Coconut source)
            return run.finish(  #1080 (line in Coconut source)
                GaveUp(  #1081 (line in Coconut source)
                    run.passed,  #1082 (line in Coconut source)
                    run.discarded,  #1083 (line in Coconut source)
                    "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1084 (line in Coconut source)
                        run.discarded  #1085 (line in Coconut source)
                    ) + " discarded tests."))  #1086 (line in Coconut source)
        max_size = run.options["maxSize"]  #1090 (line in Coconut source)
        size = min(  #1091 (line in Coconut source)
            max_size,  #1092 (line in Coconut source)
            (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1093 (line in Coconut source)
        first = run.passed == run.discarded == 0  #1095 (line in Coconut source)
        used_seed, used_size = (  #1096 (line in Coconut source)
            run.options["replay"]  #1097 (line in Coconut source)
            if first and run.options["replay"]  #1098 (line in Coconut source)
            else (rng.getrandbits(64), size))  #1099 (line in Coconut source)
        rose = p.rose(used_size, _random.Random(used_seed))  #1101 (line in Coconut source)
        return _after_test(  #1102 (line in Coconut source)
            rose,  #1103 (line in Coconut source)
            used_seed,  #1104 (line in Coconut source)
            used_size,  #1105 (line in Coconut source)
            run._replace(options=run.options | rose.outcome.options))  #1106 (line in Coconut source)


else:  #1076 (line in Coconut source)
    @_coconut_tco  #1076 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #1077 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1076 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1076 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1076 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1076 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1076 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1076 (line in Coconut source)
        if not _coconut_match_check_4:  #1079 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1079 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1079 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1079 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_43  #1079 (line in Coconut source)
                if not _coconut_match_kwargs:  #1079 (line in Coconut source)
                    _coconut_match_check_4 = True  #1079 (line in Coconut source)
            if _coconut_match_check_4:  #1079 (line in Coconut source)
                run = _coconut_match_set_name_run  #1079 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #1079 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #1079 (line in Coconut source)
                else:  #1079 (line in Coconut source)
                    _coconut_match_check_4 = False  #1079 (line in Coconut source)

        if not _coconut_match_check_4:  #1080 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1080 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1080 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1080 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #1080 (line in Coconut source)
                if not _coconut_match_kwargs:  #1080 (line in Coconut source)
                    _coconut_match_check_4 = True  #1080 (line in Coconut source)
            if _coconut_match_check_4:  #1080 (line in Coconut source)
                run = _coconut_match_set_name_run  #1080 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1080 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1080 (line in Coconut source)
                        GaveUp(  #1081 (line in Coconut source)
                            run.passed,  #1082 (line in Coconut source)
                            run.discarded,  #1083 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1084 (line in Coconut source)
                                run.discarded  #1085 (line in Coconut source)
                            ) + " discarded tests."))  #1086 (line in Coconut source)
                else:  #1080 (line in Coconut source)
                    _coconut_match_check_4 = False  #1080 (line in Coconut source)

        if not _coconut_match_check_4:  #1089 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1089 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1089 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #1089 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1089 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1089 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_45  #1089 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_46  #1089 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_47  #1089 (line in Coconut source)
                if not _coconut_match_kwargs:  #1089 (line in Coconut source)
                    _coconut_match_check_4 = True  #1089 (line in Coconut source)
            if _coconut_match_check_4:  #1089 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #1089 (line in Coconut source)
                p = _coconut_match_set_name_p  #1089 (line in Coconut source)
                run = _coconut_match_set_name_run  #1089 (line in Coconut source)

                max_size = run.options["maxSize"]  #1090 (line in Coconut source)
                size = min(  #1091 (line in Coconut source)
                    max_size,  #1092 (line in Coconut source)
                    (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1093 (line in Coconut source)
                first = run.passed == run.discarded == 0  #1095 (line in Coconut source)
                used_seed, used_size = (  #1096 (line in Coconut source)
                    run.options["replay"]  #1097 (line in Coconut source)
                    if first and run.options["replay"]  #1098 (line in Coconut source)
                    else (rng.getrandbits(64), size))  #1099 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #1101 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(  #1102 (line in Coconut source)
                    rose,  #1103 (line in Coconut source)
                    used_seed,  #1104 (line in Coconut source)
                    used_size,  #1105 (line in Coconut source)
                    run._replace(options=run.options | rose.outcome.options))  #1106 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1076 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args, _coconut_match_kwargs)  #1076 (line in Coconut source)




@_coconut_tco  #1110 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #1110 (line in Coconut source)
    outcome = rose.outcome  #1111 (line in Coconut source)
    if run.options.get("verbose"):  #1112 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[  #1113 (line in Coconut source)
            outcome.ok]  #1114 (line in Coconut source)
        _builtins.print(  #1116 (line in Coconut source)
            shown + ":" + "".join(("\n" + line for line in _shown_args(outcome))) + "\n")  #1117 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #1119 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1120 (line in Coconut source)
    if TYPE_CHECKING:  #1120 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1120 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #1120 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1120 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1120 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #1120 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1121 (line in Coconut source)
        if TYPE_CHECKING:  #1121 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1121 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #1121 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1121 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1121 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #1121 (line in Coconut source)
                passed=run.passed + 1,  #1122 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #1123 (line in Coconut source)
                tables=reduce(  #1124 (line in Coconut source)
                    lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])},  #1125 (line in Coconut source)
                    outcome.tables,  #1126 (line in Coconut source)
                    run.tables))  #1127 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1130 (line in Coconut source)
        if TYPE_CHECKING:  #1130 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1130 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1130 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1130 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1130 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1130 (line in Coconut source)
            if TYPE_CHECKING:  #1130 (line in Coconut source)
                assert not run.options.get("expect", True)  #1130 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1130 (line in Coconut source)
                Success(run.passed + 1, {}, f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).", run.discarded))  #1131 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #1110 (line in Coconut source)


@_coconut_tco  #1136 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #1136 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result,  #1137 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1142 (line in Coconut source)
        iterate(  #1138 (line in Coconut source)
            _coconut_partial(_test_once, _random.Random(args.seed), property(prop)),  #1139 (line in Coconut source)
            _Run(options=args._asdict())))), (0)))  #1140 (line in Coconut source)
        .result)  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1136 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1149 (line in Coconut source)
    return ident(  #1150 (line in Coconut source)
        result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1149 (line in Coconut source)


@_coconut_tco  #1155 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1155 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1158 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1155 (line in Coconut source)


@_coconut_tco  #1162 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1162 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1165 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1162 (line in Coconut source)


@_coconut_tco  #1169 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1169 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1172 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1169 (line in Coconut source)


@_coconut_tco  #1176 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1176 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1181 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1176 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1185 (line in Coconut source)
    result = _check(args, prop)  #1186 (line in Coconut source)
    if not isSuccess(result):  #1187 (line in Coconut source)
        raise AssertionError(result.output)  #1188 (line in Coconut source)
    return ()  #1189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1185 (line in Coconut source)


@_coconut_tco  #1192 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1192 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1197 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1198 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1192 (line in Coconut source)


chooseInt = choose  #1205 (line in Coconut source)
chooseInteger = choose  #1206 (line in Coconut source)
chooseBoundedIntegral = choose  #1207 (line in Coconut source)


@_coconut_tco  #1210 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1210 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1213 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1214 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1210 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1218 (line in Coconut source)

def chooseAny(tp: TypeForm[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #1218 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1222 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1223 (line in Coconut source)
    from prelude.System.Random import random  #1223 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1218 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1227 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_A_25]:  #1227 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1232 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1227 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1236 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1236 (line in Coconut source)

@_coconut_tco  #1236 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_26], func: _coconut.typing.Callable[[_coconut_typevar_A_26], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1236 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1240 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1241 (line in Coconut source)
        return bool(m)  #1241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1241 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(  #1241 (line in Coconut source)
        lambda m: T.cast(T.Any, m).x,  #1242 (line in Coconut source)
        suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1236 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1246 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1246 (line in Coconut source)


@_coconut_tco  #1250 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1250 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1254 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1250 (line in Coconut source)


@_coconut_tco  #1258 (line in Coconut source)
def applyArbitrary3(  #1258 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1259 (line in Coconut source)
    a: T.Any,  #1260 (line in Coconut source)
    b: T.Any,  #1261 (line in Coconut source)
    c: T.Any  #1262 (line in Coconut source)
    ) -> Gen[T.Any]:  #1263 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1266 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1258 (line in Coconut source)


@_coconut_tco  #1270 (line in Coconut source)
def applyArbitrary4(  #1270 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #1271 (line in Coconut source)
    a: T.Any,  #1272 (line in Coconut source)
    b: T.Any,  #1273 (line in Coconut source)
    c: T.Any,  #1274 (line in Coconut source)
    d: T.Any  #1275 (line in Coconut source)
    ) -> Gen[T.Any]:  #1276 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1279 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1270 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1283 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_27]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_27]]:  #1283 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1287 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1283 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1291 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_28], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #1291 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1293 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1291 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1296 (line in Coconut source)

@_coconut_tco  #1296 (line in Coconut source)
def infiniteList(tp: TypeForm[_coconut_typevar_A_29]=int) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_29]]:  #1296 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1299 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1296 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1303 (line in Coconut source)

@_coconut_tco  #1303 (line in Coconut source)
def orderedList(tp: TypeForm[_coconut_typevar_A_30]=int) -> Gen[T.List[_coconut_typevar_A_30]]:  #1303 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1306 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1307 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1303 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1311 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1314 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1317 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1320 (line in Coconut source)

@_coconut_tco  #1320 (line in Coconut source)
def arbitraryBoundedEnum(tp: TypeForm[_coconut_typevar_A_31]) -> Gen[_coconut_typevar_A_31]:  #1320 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1323 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1320 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", bound='int', infer_variance=True)  #1327 (line in Coconut source)

@_coconut_tco  #1327 (line in Coconut source)
def arbitraryBoundedIntegral(tp: type[_coconut_typevar_A_32]) -> Gen[_coconut_typevar_A_32]:  #1327 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1331 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1327 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1335 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1335 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1335 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat(  #1339 (line in Coconut source)
    (fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1339 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1344 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1347 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1347 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1353 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1356 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1359 (line in Coconut source)
    return []  #1360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1356 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1363 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1363 (line in Coconut source)

@_coconut_tco  #1363 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_33], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut.typing.Iterable[_coconut_typevar_A_33]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1363 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1367 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1363 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1371 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1371 (line in Coconut source)

@_coconut_tco  #1371 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[_coconut_typevar_A_34], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_34], tp: TypeForm[_coconut_typevar_A_34], x: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #1371 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1375 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1371 (line in Coconut source)


@_coconut_tco  #1379 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1379 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1382 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1379 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1386 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1390 (line in Coconut source)
    return (  #1391 (line in Coconut source)
        (list)(  #1394 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1393 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1392 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1386 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1401 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1401 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_35, _coconut_typevar_B_4]):  #1401 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1408 (line in Coconut source)

    def __init__(  #1410 (line in Coconut source)
        self,  #1411 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1412 (line in Coconut source)
        default: T.Any,  #1413 (line in Coconut source)
        result_type: T.Any,  #1414 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None  #1415 (line in Coconut source)
        ) -> None:  #1416 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1417 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1418 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1419 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1420 (line in Coconut source)


    @classmethod  #1422 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1423 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1425 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1424 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1427 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1428 (line in Coconut source)
        if key not in self._known:  #1429 (line in Coconut source)
            if self._choose is None:  #1430 (line in Coconut source)
                return self._default  #1431 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1432 (line in Coconut source)
        return self._known[key][1]  #1433 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]]:  #1435 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1436 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #1437 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1438 (line in Coconut source)
            lambda: (  #1439 (line in Coconut source)
                self._with(dict(entries), self._default)  #1440 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1441 (line in Coconut source)
            lambda: (  #1443 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1444 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1445 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1446 (line in Coconut source)
            lambda: (  #1448 (line in Coconut source)
                self._with(self._known, z)  #1449 (line in Coconut source)
                for z in shrink(self._result_type, self._default))))))  #1450 (line in Coconut source)


    def _with(  #1454 (line in Coconut source)
        self,  #1455 (line in Coconut source)
        known: T.Mapping[str, T.Any],  #1456 (line in Coconut source)
        default: T.Any) -> Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]:  #1457 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1458 (line in Coconut source)


    def __show__(self) -> str:  #1460 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(  #1461 (line in Coconut source)
            self._default  #1462 (line in Coconut source)
            ) + "}"  #1463 (line in Coconut source)


    @_coconut_tco  #1465 (line in Coconut source)
    def __repr__(self) -> str:  #1465 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1465 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1465 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1468 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1468 (line in Coconut source)


@_coconut_tco  #1472 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1472 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1476 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1472 (line in Coconut source)


@_coconut_tco  #1480 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1480 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1483 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1480 (line in Coconut source)


@_coconut_tco  #1487 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1487 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1490 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1491 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1487 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1497 (line in Coconut source)
if TYPE_CHECKING:  #1497 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_36'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #1497 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1497 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_36'):  #1497 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1497 (line in Coconut source)
        @_coconut.property  #1497 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_36':  #1497 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1497 (line in Coconut source)
else:  #1497 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_36')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #1497 (line in Coconut source)
        __slots__ = ()  #1497 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #1497 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1500 (line in Coconut source)

    __slots__ = ()  #1497 (line in Coconut source)
    _coconut_is_data = True  #1497 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1497 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1497 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1497 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1497 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1497 (line in Coconut source)
    def __eq__(self, other):  #1497 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1497 (line in Coconut source)
    def __hash__(self):  #1497 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1497 (line in Coconut source)
    if not TYPE_CHECKING:  #1497 (line in Coconut source)
        getNegative: _coconut_typevar_A_36  #1497 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1497 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1497 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1497 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1497 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1497 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1497 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1497 (line in Coconut source)

    @classmethod  #1502 (line in Coconut source)
    @_coconut_tco  #1503 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1503 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1504 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1506 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, T.cast(T.Any, self.getNegative)) if y < 0)  #1507 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1507 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #1510 (line in Coconut source)
if TYPE_CHECKING:  #1510 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_37'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_37]):  #1510 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1510 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_37'):  #1510 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1510 (line in Coconut source)
        @_coconut.property  #1510 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_37':  #1510 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1510 (line in Coconut source)
else:  #1510 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_37')]), _coconut.typing.Generic[_coconut_typevar_A_37]):  #1510 (line in Coconut source)
        __slots__ = ()  #1510 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_37], _coconut.typing.Generic[_coconut_typevar_A_37]):  #1510 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1513 (line in Coconut source)

    __slots__ = ()  #1510 (line in Coconut source)
    _coconut_is_data = True  #1510 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1510 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1510 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1510 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1510 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1510 (line in Coconut source)
    def __eq__(self, other):  #1510 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1510 (line in Coconut source)
    def __hash__(self):  #1510 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1510 (line in Coconut source)
    if not TYPE_CHECKING:  #1510 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_37  #1510 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1510 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1510 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1510 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1510 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1510 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1510 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1510 (line in Coconut source)

    @classmethod  #1515 (line in Coconut source)
    @_coconut_tco  #1516 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1516 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1517 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1519 (line in Coconut source)
        return (NonPositive(y)  #1521 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonPositive))  #1522 (line in Coconut source)
            if y <= 0)  #1523 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1520 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #1527 (line in Coconut source)
if TYPE_CHECKING:  #1527 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_38'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_38]):  #1527 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1527 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_38'):  #1527 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1527 (line in Coconut source)
        @_coconut.property  #1527 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_38':  #1527 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1527 (line in Coconut source)
else:  #1527 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_38')]), _coconut.typing.Generic[_coconut_typevar_A_38]):  #1527 (line in Coconut source)
        __slots__ = ()  #1527 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_38], _coconut.typing.Generic[_coconut_typevar_A_38]):  #1527 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1531 (line in Coconut source)

    __slots__ = ()  #1527 (line in Coconut source)
    _coconut_is_data = True  #1527 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1527 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1527 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1527 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1527 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1527 (line in Coconut source)
    def __eq__(self, other):  #1527 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1527 (line in Coconut source)
    def __hash__(self):  #1527 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1527 (line in Coconut source)
    if not TYPE_CHECKING:  #1527 (line in Coconut source)
        getBlind: _coconut_typevar_A_38  #1527 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1527 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1527 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1527 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1527 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1527 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1527 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1527 (line in Coconut source)

    @classmethod  #1533 (line in Coconut source)
    @_coconut_tco  #1534 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1534 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1534 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1536 (line in Coconut source)
        return []  #1536 (line in Coconut source)


    def __show__(self) -> str:  #1538 (line in Coconut source)
        return "(*)"  #1538 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1538 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #1541 (line in Coconut source)
if TYPE_CHECKING:  #1541 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_39'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_39]):  #1541 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1541 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_39'):  #1541 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1541 (line in Coconut source)
        @_coconut.property  #1541 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_39':  #1541 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1541 (line in Coconut source)
else:  #1541 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_39')]), _coconut.typing.Generic[_coconut_typevar_A_39]):  #1541 (line in Coconut source)
        __slots__ = ()  #1541 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_39], _coconut.typing.Generic[_coconut_typevar_A_39]):  #1541 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1545 (line in Coconut source)

    __slots__ = ()  #1541 (line in Coconut source)
    _coconut_is_data = True  #1541 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1541 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1541 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1541 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1541 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1541 (line in Coconut source)
    def __eq__(self, other):  #1541 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1541 (line in Coconut source)
    def __hash__(self):  #1541 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1541 (line in Coconut source)
    if not TYPE_CHECKING:  #1541 (line in Coconut source)
        getFixed: _coconut_typevar_A_39  #1541 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1541 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1541 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1541 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1541 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1541 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1541 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1541 (line in Coconut source)

    @classmethod  #1547 (line in Coconut source)
    @_coconut_tco  #1548 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1548 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1548 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1550 (line in Coconut source)
        return []  #1550 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1550 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #1553 (line in Coconut source)
if TYPE_CHECKING:  #1553 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_40]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_40]):  #1553 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1553 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_40]'):  #1553 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1553 (line in Coconut source)
        @_coconut.property  #1553 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_40]':  #1553 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1553 (line in Coconut source)
else:  #1553 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_40]')]), _coconut.typing.Generic[_coconut_typevar_A_40]):  #1553 (line in Coconut source)
        __slots__ = ()  #1553 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_40], _coconut.typing.Generic[_coconut_typevar_A_40]):  #1553 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1556 (line in Coconut source)

    __slots__ = ()  #1553 (line in Coconut source)
    _coconut_is_data = True  #1553 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1553 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1553 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1553 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1553 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1553 (line in Coconut source)
    def __eq__(self, other):  #1553 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1553 (line in Coconut source)
    def __hash__(self):  #1553 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1553 (line in Coconut source)
    if not TYPE_CHECKING:  #1553 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_40]  #1553 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1553 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1553 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1553 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1553 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1553 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1553 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1553 (line in Coconut source)

    @classmethod  #1558 (line in Coconut source)
    @_coconut_tco  #1559 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1559 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1559 (line in Coconut source)
            OrderedList,  #1560 (line in Coconut source)
            orderedList(tp))  #1559 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1563 (line in Coconut source)
        return (OrderedList(ys)  #1565 (line in Coconut source)
            for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered)  #1566 (line in Coconut source)
            if ys == sorted(ys))  #1567 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1564 (line in Coconut source)

SortedList = OrderedList  #1571 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #1574 (line in Coconut source)
if TYPE_CHECKING:  #1574 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_41'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_41]):  #1574 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1574 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_41'):  #1574 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1574 (line in Coconut source)
        @_coconut.property  #1574 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_41':  #1574 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1574 (line in Coconut source)
else:  #1574 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_41')]), _coconut.typing.Generic[_coconut_typevar_A_41]):  #1574 (line in Coconut source)
        __slots__ = ()  #1574 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_41], _coconut.typing.Generic[_coconut_typevar_A_41]):  #1574 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1578 (line in Coconut source)

    __slots__ = ()  #1574 (line in Coconut source)
    _coconut_is_data = True  #1574 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1574 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1574 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1574 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1574 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1574 (line in Coconut source)
    def __eq__(self, other):  #1574 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1574 (line in Coconut source)
    def __hash__(self):  #1574 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1574 (line in Coconut source)
    if not TYPE_CHECKING:  #1574 (line in Coconut source)
        getLarge: _coconut_typevar_A_41  #1574 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1574 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1574 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1574 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1574 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1574 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1574 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1574 (line in Coconut source)

    @classmethod  #1580 (line in Coconut source)
    @_coconut_tco  #1581 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1581 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1581 (line in Coconut source)
            Large,  #1582 (line in Coconut source)
            choose((-(2**63), 2**63 - 1)))  #1581 (line in Coconut source)


    @_coconut_tco  #1585 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1585 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1586 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1585 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #1590 (line in Coconut source)
if TYPE_CHECKING:  #1590 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_42'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_42]):  #1590 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1590 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_42'):  #1590 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1590 (line in Coconut source)
        @_coconut.property  #1590 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_42':  #1590 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1590 (line in Coconut source)
else:  #1590 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_42')]), _coconut.typing.Generic[_coconut_typevar_A_42]):  #1590 (line in Coconut source)
        __slots__ = ()  #1590 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_42], _coconut.typing.Generic[_coconut_typevar_A_42]):  #1590 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1594 (line in Coconut source)

    __slots__ = ()  #1590 (line in Coconut source)
    _coconut_is_data = True  #1590 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1590 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1590 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1590 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1590 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1590 (line in Coconut source)
    def __eq__(self, other):  #1590 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1590 (line in Coconut source)
    def __hash__(self):  #1590 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1590 (line in Coconut source)
    if not TYPE_CHECKING:  #1590 (line in Coconut source)
        getSmall: _coconut_typevar_A_42  #1590 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1590 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1590 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1590 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1590 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1590 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1590 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1590 (line in Coconut source)

    @classmethod  #1596 (line in Coconut source)
    @_coconut_tco  #1597 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1597 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1597 (line in Coconut source)


    @_coconut_tco  #1599 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1599 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1600 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1599 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #1604 (line in Coconut source)
if TYPE_CHECKING:  #1604 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_43'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_43]):  #1604 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1604 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_43'):  #1604 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1604 (line in Coconut source)
        @_coconut.property  #1604 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_43':  #1604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1604 (line in Coconut source)
else:  #1604 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_43')]), _coconut.typing.Generic[_coconut_typevar_A_43]):  #1604 (line in Coconut source)
        __slots__ = ()  #1604 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_43], _coconut.typing.Generic[_coconut_typevar_A_43]):  #1604 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1608 (line in Coconut source)

    __slots__ = ()  #1604 (line in Coconut source)
    _coconut_is_data = True  #1604 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1604 (line in Coconut source)
    def __eq__(self, other):  #1604 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1604 (line in Coconut source)
    def __hash__(self):  #1604 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1604 (line in Coconut source)
    if not TYPE_CHECKING:  #1604 (line in Coconut source)
        getShrink2: _coconut_typevar_A_43  #1604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1604 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1604 (line in Coconut source)

    @classmethod  #1610 (line in Coconut source)
    @_coconut_tco  #1611 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1611 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1611 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1613 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1614 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1614 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #1617 (line in Coconut source)
if TYPE_CHECKING:  #1617 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_44]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #1617 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1617 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_44]', shown: 'int'):  #1617 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1617 (line in Coconut source)
        @_coconut.property  #1617 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_44]':  #1617 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1617 (line in Coconut source)
        @_coconut.property  #1617 (line in Coconut source)
        def shown(self) -> 'int':  #1617 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1617 (line in Coconut source)
else:  #1617 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_44]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #1617 (line in Coconut source)
        __slots__ = ()  #1617 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #1617 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1621 (line in Coconut source)

    __slots__ = ()  #1617 (line in Coconut source)
    _coconut_is_data = True  #1617 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1617 (line in Coconut source)
    def __eq__(self, other):  #1617 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1617 (line in Coconut source)
    def __hash__(self):  #1617 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1617 (line in Coconut source)
    if not TYPE_CHECKING:  #1617 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44]  #1617 (line in Coconut source)
        shown: int  #1617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1617 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1617 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1617 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44], shown: int=10):  #1617 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1617 (line in Coconut source)
    if not TYPE_CHECKING:  #1617 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1617 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1617 (line in Coconut source)

    @classmethod  #1623 (line in Coconut source)
    @_coconut_tco  #1624 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1624 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1624 (line in Coconut source)
            InfiniteList,  #1625 (line in Coconut source)
            infiniteList(tp))  #1624 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1628 (line in Coconut source)
        return []  #1628 (line in Coconut source)


    def __show__(self) -> str:  #1630 (line in Coconut source)
        return (show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ...")  #1631 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1630 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1635 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1638 (line in Coconut source)

    __slots__ = ()  #1635 (line in Coconut source)
    _coconut_is_data = True  #1635 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1635 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1635 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1635 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1635 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1635 (line in Coconut source)
    def __eq__(self, other):  #1635 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1635 (line in Coconut source)
    def __hash__(self):  #1635 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1635 (line in Coconut source)
    if not TYPE_CHECKING:  #1635 (line in Coconut source)
        getASCIIString: str  #1635 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1635 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1635 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1635 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1635 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1635 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1635 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1635 (line in Coconut source)

    @classmethod  #1640 (line in Coconut source)
    @_coconut_tco  #1641 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1641 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1641 (line in Coconut source)
            _coconut_base_compose("".join, (ASCIIString, 0, False)),  #1642 (line in Coconut source)
            listOf(arbitraryASCIIChar))  #1641 (line in Coconut source)


    @_coconut_tco  #1645 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1645 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1646 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1645 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1650 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1653 (line in Coconut source)

    __slots__ = ()  #1650 (line in Coconut source)
    _coconut_is_data = True  #1650 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1650 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1650 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1650 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1650 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1650 (line in Coconut source)
    def __eq__(self, other):  #1650 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1650 (line in Coconut source)
    def __hash__(self):  #1650 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1650 (line in Coconut source)
    if not TYPE_CHECKING:  #1650 (line in Coconut source)
        getUnicodeString: str  #1650 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1650 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1650 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1650 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1650 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1650 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1650 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1650 (line in Coconut source)

    @classmethod  #1655 (line in Coconut source)
    @_coconut_tco  #1656 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1656 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1656 (line in Coconut source)
            _coconut_base_compose("".join, (UnicodeString, 0, False)),  #1657 (line in Coconut source)
            listOf(arbitraryUnicodeChar))  #1656 (line in Coconut source)


    @_coconut_tco  #1660 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1660 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1661 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1660 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1665 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1668 (line in Coconut source)

    __slots__ = ()  #1665 (line in Coconut source)
    _coconut_is_data = True  #1665 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1665 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1665 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1665 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1665 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1665 (line in Coconut source)
    def __eq__(self, other):  #1665 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1665 (line in Coconut source)
    def __hash__(self):  #1665 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1665 (line in Coconut source)
    if not TYPE_CHECKING:  #1665 (line in Coconut source)
        getPrintableString: str  #1665 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1665 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1665 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1665 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1665 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1665 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1665 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1665 (line in Coconut source)

    @classmethod  #1670 (line in Coconut source)
    @_coconut_tco  #1671 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1671 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1671 (line in Coconut source)
            _coconut_base_compose("".join, (PrintableString, 0, False)),  #1672 (line in Coconut source)
            listOf(arbitraryPrintableChar))  #1671 (line in Coconut source)


    @_coconut_tco  #1675 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1675 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1675 (line in Coconut source)
            PrintableString,  #1676 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1675 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1675 (line in Coconut source)

def discard() -> T.NoReturn:  #1683 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1687 (line in Coconut source)
    raise Discard()  #1688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1683 (line in Coconut source)


@_coconut_tco  #1691 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1691 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1694 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1691 (line in Coconut source)


@_coconut_tco  #1698 (line in Coconut source)
def forAllShrinkBlind(  #1698 (line in Coconut source)
    gen: Gen,  #1699 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #1700 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #1701 (line in Coconut source)
    ) -> Property:  #1702 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1706 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1707 (line in Coconut source)
        lambda o: o._replace(args=o.args[1:]),  #1708 (line in Coconut source)
        forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1698 (line in Coconut source)


@_coconut_tco  #1713 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1713 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1716 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1713 (line in Coconut source)


@_coconut_tco  #1720 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1720 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1724 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1720 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1728 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1733 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1734 (line in Coconut source)
    return Property(  #1735 (line in Coconut source)
        lambda n, r: _call_rose(  #1736 (line in Coconut source)
            lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1728 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1742 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1746 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1742 (line in Coconut source)


idempotentIOProperty = ioProperty  #1750 (line in Coconut source)


@_coconut_tco  #1753 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1753 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1757 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1753 (line in Coconut source)


withNumTests = withMaxSuccess  #1761 (line in Coconut source)


@_coconut_tco  #1764 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1764 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1767 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1764 (line in Coconut source)


@_coconut_tco  #1771 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1771 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1774 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1771 (line in Coconut source)


@_coconut_tco  #1778 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1778 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1781 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1778 (line in Coconut source)


@_coconut_tco  #1785 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1785 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1789 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1785 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1793 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1796 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1793 (line in Coconut source)


@_coconut_tco  #1800 (line in Coconut source)
def _within(  #1800 (line in Coconut source)
    microseconds: int,  #1801 (line in Coconut source)
    prop: T.Any,  #1802 (line in Coconut source)
    late: _Rose,  #1803 (line in Coconut source)
    n: int,  #1804 (line in Coconut source)
    r: _random.Random  #1805 (line in Coconut source)
    ) -> _Rose:  #1806 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(  #1807 (line in Coconut source)
        late, ident,  #1808 (line in Coconut source)
        unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1800 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1812 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1817 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1818 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1812 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1823 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1827 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1823 (line in Coconut source)


@_coconut_tco  #1831 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1831 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1835 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1831 (line in Coconut source)


@_coconut_tco  #1839 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1839 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1843 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1839 (line in Coconut source)


@_coconut_tco  #1847 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1847 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1851 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1847 (line in Coconut source)


@_coconut_tco  #1855 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1855 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1856 (line in Coconut source)
        lambda o: o._replace(  #1857 (line in Coconut source)
            options=o.options | {"cover": o.options.get("cover", {}) | wanted}),  #1858 (line in Coconut source)
        prop)  #1860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1855 (line in Coconut source)


@_coconut_tco  #1864 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1864 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1869 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1864 (line in Coconut source)


@_coconut_tco  #1873 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1873 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1877 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1873 (line in Coconut source)


@_coconut_tco  #1881 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1881 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1884 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1881 (line in Coconut source)


@_coconut_tco  #1888 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1888 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1893 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1888 (line in Coconut source)


@_coconut_tco  #1897 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1897 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1901 (line in Coconut source)
    if x != y:  #1902 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #1902 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " == " + show(y), False)  #1902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1897 (line in Coconut source)


@_coconut_tco  #1905 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1905 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1908 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1905 (line in Coconut source)


@_coconut_tco  #1912 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1912 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1915 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1912 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1919 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1923 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1919 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1931 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1932 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1933 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1934 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1940 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1940 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1943 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1940 (line in Coconut source)


@_coconut_tco  #1947 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1947 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1950 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1947 (line in Coconut source)


@_coconut_tco  #1954 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1954 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1957 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1954 (line in Coconut source)


@_coconut_tco  #1961 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1961 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1965 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1961 (line in Coconut source)


if TYPE_CHECKING:  #1969 (line in Coconut source)
    @_coconut_tco  #1969 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1969 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1969 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #1975 (line in Coconut source)
            _coconut_case_result_0 = result  #1975 (line in Coconut source)
            return quickCheckWith(  #1975 (line in Coconut source)
                stdArgs._replace(replay=(_coconut_case_result_0.usedSeed, _coconut_case_result_0.usedSize)), once(prop))  #1976 (line in Coconut source)
        return quickCheck(prop)  #1978 (line in Coconut source)


else:  #1969 (line in Coconut source)
    @_coconut_tco  #1969 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #1973 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1969 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1969 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1969 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1969 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1969 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1969 (line in Coconut source)
        if not _coconut_match_check_5:  #1975 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1975 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1975 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #1975 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1975 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, Failure):  #1975 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_48  #1975 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_49  #1975 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1975 (line in Coconut source)
                        _coconut_match_check_5 = True  #1975 (line in Coconut source)
            if _coconut_match_check_5:  #1975 (line in Coconut source)
                result = _coconut_match_set_name_result  #1975 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1975 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #1975 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #1976 (line in Coconut source)

        if not _coconut_match_check_5:  #1978 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1978 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #1978 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #1978 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_50  #1978 (line in Coconut source)
                if not _coconut_match_kwargs:  #1978 (line in Coconut source)
                    _coconut_match_check_5 = True  #1978 (line in Coconut source)
            if _coconut_match_check_5:  #1978 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #1978 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #1978 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1969 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args, _coconut_match_kwargs)  #1969 (line in Coconut source)




@_coconut_tco  #1981 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #1981 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #1984 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #1985 (line in Coconut source)
        lambda: ident((),  #1986 (line in Coconut source)
            side_effect=lambda _: [  #1988 (line in Coconut source)
                _builtins.print(line)  #1989 (line in Coconut source)
                for line in _labelled_examples(args, property(prop))]))  #1990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #1981 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #1996 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #2002 (line in Coconut source)
    _coconut_where_roses_2 = [  #2003 (line in Coconut source)
        prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1)  #2004 (line in Coconut source)
        for i in range(args.maxSuccess)]  #2005 (line in Coconut source)
    _coconut_where_examples_0 = {  #2007 (line in Coconut source)
        name: rose  #2008 (line in Coconut source)
        for rose in reversed(_coconut_where_roses_2)  #2009 (line in Coconut source)
        if rose.outcome.ok  #2010 (line in Coconut source)
        for name in rose.outcome.labels}  #2011 (line in Coconut source)


    return [  #1997 (line in Coconut source)
        f"*** Found example of {name}" + "".join(("\n" + line for line in _shown_args(smallest.outcome))) + "\n"  #1998 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #1999 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #2000 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #1996 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #2015 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #2016 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #2017 (line in Coconut source)
        return next(  #2018 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #2019 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #2018 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #2017 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #2015 (line in Coconut source)


@_coconut_tco  #2023 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #2023 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #2027 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #2028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #2023 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #2031 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #2036 (line in Coconut source)
    return [  #2037 (line in Coconut source)
        (name, property(x)) for name,  #2038 (line in Coconut source)
        x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #2039 (line in Coconut source)
        if name.startswith("prop_")]  #2040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #2031 (line in Coconut source)


@_coconut_tco  #2044 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2044 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #2049 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2050 (line in Coconut source)
        lambda: _builtins.all(  #2051 (line in Coconut source)
            [_check_named(args, name, prop) for name, prop in allProperties(module)]))  #2052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #2044 (line in Coconut source)


@_coconut_tco  #2057 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #2057 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #2058 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #2059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #2057 (line in Coconut source)


@_coconut_tco  #2062 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2062 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #2065 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2066 (line in Coconut source)
        lambda: _builtins.all([  #2067 (line in Coconut source)
                _check_named(args, name, verbose(prop))  #2069 (line in Coconut source)
                for name, prop in allProperties(module)]))  #2070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #2062 (line in Coconut source)


__all__ = [  #2076 (line in Coconut source)
    "Gen",  #2077 (line in Coconut source)
    "asGen",  #2078 (line in Coconut source)
    "choose",  #2079 (line in Coconut source)
    "elements",  #2080 (line in Coconut source)
    "oneof",  #2081 (line in Coconut source)
    "frequency",  #2082 (line in Coconut source)
    "sized",  #2083 (line in Coconut source)
    "getSize",  #2084 (line in Coconut source)
    "resize",  #2085 (line in Coconut source)
    "scale",  #2086 (line in Coconut source)
    "vectorOf",  #2087 (line in Coconut source)
    "listOf",  #2088 (line in Coconut source)
    "listOf1",  #2089 (line in Coconut source)
    "suchThat",  #2090 (line in Coconut source)
    "suchThatMaybe",  #2091 (line in Coconut source)
    "sublistOf",  #2092 (line in Coconut source)
    "shuffle",  #2093 (line in Coconut source)
    "generate",  #2094 (line in Coconut source)
    "sample_",  #2095 (line in Coconut source)
    "sample",  #2096 (line in Coconut source)
    "arbitrary",  #2097 (line in Coconut source)
    "vector",  #2098 (line in Coconut source)
    "shrinkIntegral",  #2099 (line in Coconut source)
    "shrinkList",  #2100 (line in Coconut source)
    "shrink",  #2101 (line in Coconut source)
    "Positive",  #2102 (line in Coconut source)
    "NonNegative",  #2103 (line in Coconut source)
    "NonZero",  #2104 (line in Coconut source)
    "NonEmptyList",  #2105 (line in Coconut source)
    "Property",  #2106 (line in Coconut source)
    "property",  #2107 (line in Coconut source)
    "forAllShrinkShow",  #2108 (line in Coconut source)
    "forAllShrink",  #2109 (line in Coconut source)
    "forAll",  #2110 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #2111 (line in Coconut source)
    "counterexample",  #2114 (line in Coconut source)
    "label",  #2115 (line in Coconut source)
    "collect",  #2116 (line in Coconut source)
    "classify",  #2117 (line in Coconut source)
    "noShrinking",  #2118 (line in Coconut source)
    "withMaxSuccess",  #2119 (line in Coconut source)
    "once",  #2120 (line in Coconut source)
    "conjoin",  #2121 (line in Coconut source)
    "disjoin",  #2122 (line in Coconut source)
    "Args",  #2123 (line in Coconut source)
    "stdArgs",  #2124 (line in Coconut source)
    "Result",  #2125 (line in Coconut source)
    "Success",  #2126 (line in Coconut source)
    "GaveUp",  #2127 (line in Coconut source)
    "Failure",  #2128 (line in Coconut source)
    "isSuccess",  #2129 (line in Coconut source)
    "quickCheckWithResult",  #2130 (line in Coconut source)
    "quickCheckResult",  #2131 (line in Coconut source)
    "quickCheckWith",  #2132 (line in Coconut source)
    "quickCheck",  #2133 (line in Coconut source)
    "assertProperty",  #2134 (line in Coconut source)
    "chooseInt",  #2135 (line in Coconut source)
    "chooseInteger",  #2136 (line in Coconut source)
    "chooseEnum",  #2137 (line in Coconut source)
    "chooseBoundedIntegral",  #2138 (line in Coconut source)
    "chooseAny",  #2139 (line in Coconut source)
    "growingElements",  #2140 (line in Coconut source)
    "suchThatMap",  #2141 (line in Coconut source)
    "applyArbitrary2",  #2142 (line in Coconut source)
    "applyArbitrary3",  #2143 (line in Coconut source)
    "applyArbitrary4",  #2144 (line in Coconut source)
    "infiniteListOf",  #2145 (line in Coconut source)
    "infiniteList",  #2146 (line in Coconut source)
    "orderedList",  #2147 (line in Coconut source)
    "arbitrarySizedIntegral",  #2148 (line in Coconut source)
    "arbitrarySizedNatural",  #2149 (line in Coconut source)
    "arbitrarySizedFractional",  #2150 (line in Coconut source)
    "arbitraryBoundedEnum",  #2151 (line in Coconut source)
    "arbitraryBoundedIntegral",  #2152 (line in Coconut source)
    "arbitraryUnicodeChar",  #2153 (line in Coconut source)
    "arbitraryASCIIChar",  #2154 (line in Coconut source)
    "arbitraryPrintableChar",  #2155 (line in Coconut source)
    "genericShrink",  #2156 (line in Coconut source)
    "shrinkNothing",  #2157 (line in Coconut source)
    "shrinkMap",  #2158 (line in Coconut source)
    "shrinkMapBy",  #2159 (line in Coconut source)
    "shrinkRealFrac",  #2160 (line in Coconut source)
    "shrinkBoundedEnum",  #2161 (line in Coconut source)
    "Fun",  #2162 (line in Coconut source)
    "applyFun",  #2163 (line in Coconut source)
    "applyFun2",  #2164 (line in Coconut source)
    "applyFun3",  #2165 (line in Coconut source)
    "Negative",  #2166 (line in Coconut source)
    "NonPositive",  #2167 (line in Coconut source)
    "Blind",  #2168 (line in Coconut source)
    "Fixed",  #2169 (line in Coconut source)
    "OrderedList",  #2170 (line in Coconut source)
    "SortedList",  #2171 (line in Coconut source)
    "Large",  #2172 (line in Coconut source)
    "Small",  #2173 (line in Coconut source)
    "Shrink2",  #2174 (line in Coconut source)
    "InfiniteList",  #2175 (line in Coconut source)
    "ASCIIString",  #2176 (line in Coconut source)
    "UnicodeString",  #2177 (line in Coconut source)
    "PrintableString",  #2178 (line in Coconut source)
    "Discard",  #2179 (line in Coconut source)
    "discard",  #2180 (line in Coconut source)
    "forAllShow",  #2181 (line in Coconut source)
    "forAllBlind",  #2182 (line in Coconut source)
    "forAllShrinkBlind",  #2183 (line in Coconut source)
    "shrinking",  #2184 (line in Coconut source)
    "total",  #2185 (line in Coconut source)
    "ioProperty",  #2186 (line in Coconut source)
    "idempotentIOProperty",  #2187 (line in Coconut source)
    "verbose",  #2188 (line in Coconut source)
    "withNumTests",  #2189 (line in Coconut source)
    "withDiscardRatio",  #2190 (line in Coconut source)
    "withMaxSize",  #2191 (line in Coconut source)
    "withMaxShrinks",  #2192 (line in Coconut source)
    "within",  #2193 (line in Coconut source)
    "discardAfter",  #2194 (line in Coconut source)
    "again",  #2195 (line in Coconut source)
    "mapSize",  #2196 (line in Coconut source)
    "whenFail",  #2197 (line in Coconut source)
    "expectFailure",  #2198 (line in Coconut source)
    "tabulate",  #2199 (line in Coconut source)
    "cover",  #2200 (line in Coconut source)
    "coverTable",  #2201 (line in Coconut source)
    "Confidence",  #2202 (line in Coconut source)
    "stdConfidence",  #2203 (line in Coconut source)
    "checkCoverage",  #2204 (line in Coconut source)
    "checkCoverageWith",  #2205 (line in Coconut source)
    "notEqual",  #2206 (line in Coconut source)
    "bothProperties",  #2207 (line in Coconut source)
    "eitherProperty",  #2208 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #2209 (line in Coconut source)
    "NoExpectedFailure",  #2214 (line in Coconut source)
    "recheck",  #2215 (line in Coconut source)
    "verboseCheck",  #2216 (line in Coconut source)
    "verboseCheckWith",  #2217 (line in Coconut source)
    "verboseCheckResult",  #2218 (line in Coconut source)
    "verboseCheckWithResult",  #2219 (line in Coconut source)
    "labelledExamples",  #2220 (line in Coconut source)
    "labelledExamplesWith",  #2221 (line in Coconut source)
    "quickCheckAll",  #2222 (line in Coconut source)
    "verboseCheckAll",  #2223 (line in Coconut source)
    "allProperties"]  #2224 (line in Coconut source)
