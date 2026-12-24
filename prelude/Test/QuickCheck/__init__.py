#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x968961c4

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
    return Gen(lambda _, r: asGen(g).run(n, r))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #121 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #128 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #128 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #131 (line in Coconut source)
    return Gen(lambda n, r: asGen(g).run(func(n), r))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #128 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #135 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #135 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #138 (line in Coconut source)
    return Gen(lambda n, r: [asGen(g).run(n, r) for _ in range(k)])  #139 (line in Coconut source)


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
        (fmap)(lambda k: asGen(g).run(k, r),  #161 (line in Coconut source)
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
    return Gen(lambda n, r: find(pred, map(lambda k: asGen(g).run(k, r), range(n, 2 * n + 20))))  #180 (line in Coconut source)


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


def _mentions(tp: T.Any, owner: T.Any) -> bool:  #237 (line in Coconut source)
    """Whether a field of type tp can hold an owner, however far inside."""  #238 (line in Coconut source)
    return owner in _types_inside(tp)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #237 (line in Coconut source)


@memoize(1024)  #242 (line in Coconut source)
@_coconut_tco  #243 (line in Coconut source)
def _types_inside(tp: T.Any) -> frozenset[T.Any]:  #243 (line in Coconut source)
    return _coconut_tail_call_of(_types_within)([tp,], frozenset())  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_inside)  #242 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def _types_within(tps: _coconut.typing.Sequence[T.Any], known: frozenset[T.Any]) -> frozenset[T.Any]:  #246 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #246 (line in Coconut source)

        if _coconut.isinstance(tps, _coconut.abc.Sequence) and not _coconut.isinstance(tps, (_coconut.str, _coconut.bytes)) and _coconut.len(tps) == 0:  #249 (line in Coconut source)
            return known  #249 (line in Coconut source)
        parts = [type_parts(tp) for tp in tps if not (isinstance)(tp, list)]  #251 (line in Coconut source)
        new = frozenset((origin for origin, _ in parts)) - known  #252 (line in Coconut source)
        return _types_within([  #253 (line in Coconut source)
                *(arg for _, args in parts for arg in args), *(  #255 (line in Coconut source)
                    field  #257 (line in Coconut source)
                    for origin, args in dict(parts).items()  #258 (line in Coconut source)
                    if origin in new and (isinstance)(origin, type) and not (defines)(origin, "__arbitrary__")  #260 (line in Coconut source)
                    for con in (  #261 (line in Coconut source)
                        (origin,)  #262 (line in Coconut source)
                        if (hasattr)(origin, "_fields")  #263 (line in Coconut source)
                        else _union_variants(origin))  #264 (line in Coconut source)
                    for field in field_types(con, args, origin).values())],  #266 (line in Coconut source)
            known | new)  #269 (line in Coconut source)


else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('0 tps, known', {"tps": '_coconut.typing.Sequence[T.Any]', "known": 'frozenset[T.Any]', "return": 'frozenset[T.Any]'})  #247 (line in Coconut source)
    def _types_within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #246 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
        if not _coconut_match_check_0:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #249 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #249 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_1  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)
                known = _coconut_match_set_name_known  #249 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #249 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _types_within:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)

                return known  #249 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tps")  #250 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #250 (line in Coconut source)
                _coconut_match_set_name_tps = _coconut_match_temp_2  #250 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_3  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #250 (line in Coconut source)
                known = _coconut_match_set_name_known  #250 (line in Coconut source)

                parts = [type_parts(tp) for tp in tps if not (isinstance)(tp, list)]  #251 (line in Coconut source)
                new = frozenset((origin for origin, _ in parts)) - known  #252 (line in Coconut source)
                return _coconut_tail_call_of(_types_within)([  #253 (line in Coconut source)
                        *(arg for _, args in parts for arg in args), *(  #255 (line in Coconut source)
                            field  #257 (line in Coconut source)
                            for origin, args in dict(parts).items()  #258 (line in Coconut source)
                            if origin in new and (isinstance)(origin, type) and not (defines)(origin, "__arbitrary__")  #260 (line in Coconut source)
                            for con in (  #261 (line in Coconut source)
                                (origin,)  #262 (line in Coconut source)
                                if (hasattr)(origin, "_fields")  #263 (line in Coconut source)
                                else _union_variants(origin))  #264 (line in Coconut source)
                            for field in field_types(con, args, origin).values())],  #266 (line in Coconut source)
                    known | new)  #269 (line in Coconut source)



        if _coconut_match_check_0 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _types_within:', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #273 (line in Coconut source)
    """A cls, which is owner or a variant of it, with smaller sizes for the fields that are (or contain) owners."""  #274 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #276 (line in Coconut source)
    _coconut_where_field_0 = lambda tp: _arbitrary_inside(  #277 (line in Coconut source)
        *type_parts(tp), tp  #278 (line in Coconut source)
        ) if (_mentions)(tp, owner) else arbitrary(tp)  #279 (line in Coconut source)


    return Gen(lambda n, r: cls(*(_coconut_where_field_0(tp).run(n, r) for tp in _coconut_where_types_0)))  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #273 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _arbitrary_inside(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #282 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #282 (line in Coconut source)

        _coconut_case_item_0 = origin  #288 (line in Coconut source)
        _coconut_case_item_1 = args  #288 (line in Coconut source)
        if _coconut.bool():  #288 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #288 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #288 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
            _coconut_case_elem_tp_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
            return _sharing(_coconut_case_elem_tp_0, tuple)  #288 (line in Coconut source)
        _coconut_case_item_3 = args  #289 (line in Coconut source)
        if _coconut.bool():  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #289 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #289 (line in Coconut source)
            _coconut_case_origin_0 = origin  #289 (line in Coconut source)
            _coconut_case_elem_tp_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #289 (line in Coconut source)
            if _coconut_case_origin_0 in (list, _abc.Sequence, _abc.Iterable):  #292 (line in Coconut source)
                return _sharing(_coconut_case_elem_tp_1, list)  #293 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_case_args_0 = _coconut_sentinel  # type: ignore  #294 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping) and _coconut_case_args_0:  # type: ignore  #294 (line in Coconut source)
            return _sharing(tuple[_coconut_case_args_0], dict)  # type: ignore  #294 (line in Coconut source)
        return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #295 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #286 (line in Coconut source)
    def _arbitrary_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #282 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_1:  #288 (line in Coconut source)
            if _coconut_match_args_len == 3:  #288 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #288 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #288 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[1] == Ellipsis):  #288 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_4[0]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #288 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #288 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)

                return _coconut_tail_call_of(_sharing)(elem_tp, tuple)  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #289 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #289 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #289 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.list(_coconut_match_args[1])  #289 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_5) >= 1:  #289 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_5[0]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #289 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #289 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #292 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #289 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(elem_tp, list)  #293 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    _coconut_match_check_1 = False  #289 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #294 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #294 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #294 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #294 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #294 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #294 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #294 (line in Coconut source)
                if origin in (dict, _abc.Mapping) and args:  # type: ignore  #294 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(tuple[args], dict)  # type: ignore  #294 (line in Coconut source)
                else:  # type: ignore  #294 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #295 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #295 (line in Coconut source)

                return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #295 (line in Coconut source)



        if _coconut_match_check_1 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_inside:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




def _sharing(elem_tp: T.Any, build: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Gen:  #298 (line in Coconut source)
    return Gen(  #299 (line in Coconut source)
        lambda n, r:  #300 (line in Coconut source)
            (lambda k: build([arbitrary(elem_tp).run((n - 1) // k, r) for _ in range(k)])  #301 (line in Coconut source)
        )(r.randint(0, n)))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sharing)  #298 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #306 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #307 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #309 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #310 (line in Coconut source)
    _coconut_where_simple_0 = [  #311 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #312 (line in Coconut source)
        if not _builtins.any(  #313 (line in Coconut source)
            ((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #314 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #306 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def arbitrary(tp: TypeForm[_coconut_typevar_A_17]=int) -> Gen[_coconut_typevar_A_17]:  #319 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #327 (line in Coconut source)
    _load_instances()  #329 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #330 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #319 (line in Coconut source)


@memoize()  #333 (line in Coconut source)
def _load_instances() -> None:  #334 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #335 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_instances)  #333 (line in Coconut source)


if TYPE_CHECKING:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #339 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #339 (line in Coconut source)

        _coconut_case_origin_2 = origin  #342 (line in Coconut source)
        if (defines)(_coconut_case_origin_2, "__arbitrary__"):  #345 (line in Coconut source)
            return method(_coconut_case_origin_2, "__arbitrary__")(*args)  #346 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #347 (line in Coconut source)
        if _coconut_case_origin_3 is T.Any or _coconut_case_origin_3 is int:  #350 (line in Coconut source)
            return Gen(lambda n, r: r.randint(-n, n))  #351 (line in Coconut source)
        _coconut_case_item_4 = origin  #352 (line in Coconut source)
        if _coconut.bool():  #352 (line in Coconut source)
            return Gen(  #352 (line in Coconut source)
                lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #353 (line in Coconut source)
        _coconut_case_item_5 = origin  #355 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            return Gen(lambda _, r: r.random() < 0.5)  #355 (line in Coconut source)
        _coconut_case_item_6 = origin  #356 (line in Coconut source)
        if _coconut.bool():  #356 (line in Coconut source)
            return Gen(  #356 (line in Coconut source)
                lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #357 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #359 (line in Coconut source)
        _coconut_case_tp_0 = tp  #359 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_0 is None:  #359 (line in Coconut source)
            return Gen.__pure__(None)  #359 (line in Coconut source)
        if _coconut.bool():  #360 (line in Coconut source)
            return oneof([arbitrary(a) for a in args])  #360 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_7 = origin  #362 (line in Coconut source)
        _coconut_case_item_8 = args  #362 (line in Coconut source)
        if _coconut.bool():  #362 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #362 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #362 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            elem_tp = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #362 (line in Coconut source)
        _coconut_case_item_10 = origin  #363 (line in Coconut source)
        if _coconut.bool():  #363 (line in Coconut source)
            return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #363 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #364 (line in Coconut source)
        if _coconut_case_origin_5 in (list, _abc.Sequence, _abc.Iterable):  #364 (line in Coconut source)
            return listOf(  #364 (line in Coconut source)
                arbitrary(args[0] if args else int))  #365 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #367 (line in Coconut source)
        if _coconut_case_origin_6 in (frozenset, set, _abc.Set):  #367 (line in Coconut source)
            return (fmap)(_coconut_case_origin_6 if  #367 (line in Coconut source)
                _coconut_case_origin_6 in (frozenset, set) else frozenset,  #368 (line in Coconut source)
                listOf(arbitrary(args[0] if args else int)))  #367 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  # type: ignore  #370 (line in Coconut source)
        if _coconut_case_origin_7 in (dict, _abc.Mapping):  # type: ignore  #370 (line in Coconut source)
            return ((fmap)(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int]))))  # type: ignore  #370 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #373 (line in Coconut source)
        if _coconut_case_origin_8 is Maybe or _coconut_case_origin_8 is Just:  #373 (line in Coconut source)
            return frequency([  #373 (line in Coconut source)
                    (1, Gen.__pure__(nothing)),  #375 (line in Coconut source)
                    (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #376 (line in Coconut source)
        _coconut_case_item_11 = origin  #379 (line in Coconut source)
        if _coconut.bool():  #379 (line in Coconut source)
            return oneof([  #379 (line in Coconut source)
                    (fmap)(Left,  #381 (line in Coconut source)
                    arbitrary(args[  #382 (line in Coconut source)
                    0] if args else int)),  #381 (line in Coconut source)
                    (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #382 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            return Fun.__arbitrary__(*(args or (int, int)))  #385 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #386 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_9, "_fields"):  #389 (line in Coconut source)
            return _arbitrary_data(_coconut_case_origin_9, args, _coconut_case_origin_9)  #390 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #391 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_10, type) and _union_variants(_coconut_case_origin_10):  #394 (line in Coconut source)
            return _arbitrary_union(_coconut_case_origin_10, args)  #395 (line in Coconut source)
        raise TypeError("no Arbitrary instance for " + repr(tp))  #397 (line in Coconut source)


else:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #340 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #339 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #339 (line in Coconut source)
        if not _coconut_match_check_2:  #342 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #342 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_2 = True  #342 (line in Coconut source)
            if _coconut_match_check_2:  #342 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #342 (line in Coconut source)
                args = _coconut_match_set_name_args  #342 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #345 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #346 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut_match_check_2 = False  #342 (line in Coconut source)

        if not _coconut_match_check_2:  #347 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #347 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_2 = True  #347 (line in Coconut source)
            if _coconut_match_check_2:  #347 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #347 (line in Coconut source)
                if origin is T.Any or origin is int:  #350 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #351 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut_match_check_2 = False  #347 (line in Coconut source)

        if not _coconut_match_check_2:  #352 (line in Coconut source)
            if _coconut_match_args_len == 3:  #352 (line in Coconut source)
                if _coconut_match_args[0] == float:  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_2 = True  #352 (line in Coconut source)
            if _coconut_match_check_2:  #352 (line in Coconut source)

                return Gen(  #352 (line in Coconut source)
                    lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #353 (line in Coconut source)

        if not _coconut_match_check_2:  #355 (line in Coconut source)
            if _coconut_match_args_len == 3:  #355 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_2 = True  #355 (line in Coconut source)
            if _coconut_match_check_2:  #355 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #355 (line in Coconut source)

        if not _coconut_match_check_2:  #356 (line in Coconut source)
            if _coconut_match_args_len == 3:  #356 (line in Coconut source)
                if _coconut_match_args[0] == str:  #356 (line in Coconut source)
                    if not _coconut_match_kwargs:  #356 (line in Coconut source)
                        _coconut_match_check_2 = True  #356 (line in Coconut source)
            if _coconut_match_check_2:  #356 (line in Coconut source)

                return Gen(  #356 (line in Coconut source)
                    lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #357 (line in Coconut source)

        if not _coconut_match_check_2:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #359 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #359 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #359 (line in Coconut source)
                if not _coconut_match_kwargs:  #359 (line in Coconut source)
                    _coconut_match_check_2 = True  #359 (line in Coconut source)
            if _coconut_match_check_2:  #359 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #359 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #359 (line in Coconut source)
                if origin is type(None) or tp is None:  #359 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #359 (line in Coconut source)
                else:  #359 (line in Coconut source)
                    _coconut_match_check_2 = False  #359 (line in Coconut source)

        if not _coconut_match_check_2:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #360 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #360 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #360 (line in Coconut source)
                    if not _coconut_match_kwargs:  #360 (line in Coconut source)
                        _coconut_match_check_2 = True  #360 (line in Coconut source)
            if _coconut_match_check_2:  #360 (line in Coconut source)
                args = _coconut_match_set_name_args  #360 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #360 (line in Coconut source)


        if not _coconut_match_check_2:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 3:  #362 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #362 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #362 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2) and (_coconut_match_temp_8[1] == Ellipsis):  #362 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_8[0]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_2 = True  #362 (line in Coconut source)
            if _coconut_match_check_2:  #362 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #362 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #362 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #362 (line in Coconut source)

        if not _coconut_match_check_2:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #363 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_2 = True  #363 (line in Coconut source)
            if _coconut_match_check_2:  #363 (line in Coconut source)
                args = _coconut_match_set_name_args  #363 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #363 (line in Coconut source)

        if not _coconut_match_check_2:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #364 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #364 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #364 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_2 = True  #364 (line in Coconut source)
            if _coconut_match_check_2:  #364 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #364 (line in Coconut source)
                args = _coconut_match_set_name_args  #364 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #364 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #364 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #365 (line in Coconut source)
                else:  #364 (line in Coconut source)
                    _coconut_match_check_2 = False  #364 (line in Coconut source)

        if not _coconut_match_check_2:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #367 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #367 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #367 (line in Coconut source)
                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                    _coconut_match_check_2 = True  #367 (line in Coconut source)
            if _coconut_match_check_2:  #367 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #367 (line in Coconut source)
                args = _coconut_match_set_name_args  #367 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #367 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #367 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #368 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #367 (line in Coconut source)
                else:  #367 (line in Coconut source)
                    _coconut_match_check_2 = False  #367 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #370 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #370 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #370 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #370 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #370 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #370 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #370 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #370 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #370 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #370 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  # type: ignore  #370 (line in Coconut source)
                else:  # type: ignore  #370 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #370 (line in Coconut source)

        if not _coconut_match_check_2:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #373 (line in Coconut source)
                args = _coconut_match_set_name_args  #373 (line in Coconut source)
                if origin is Maybe or origin is Just:  #373 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)([  #373 (line in Coconut source)
                            (1, Gen.__pure__(nothing)),  #375 (line in Coconut source)
                            (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #376 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_2 = False  #373 (line in Coconut source)

        if not _coconut_match_check_2:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #379 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #379 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                        _coconut_match_check_2 = True  #379 (line in Coconut source)
            if _coconut_match_check_2:  #379 (line in Coconut source)
                args = _coconut_match_set_name_args  #379 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #379 (line in Coconut source)
                        [(fmap)(Left,  #381 (line in Coconut source)
                        arbitrary(args[  #382 (line in Coconut source)
                        0] if args else int)),  #381 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #382 (line in Coconut source)

        if not _coconut_match_check_2:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #385 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #385 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_2 = True  #385 (line in Coconut source)
            if _coconut_match_check_2:  #385 (line in Coconut source)
                args = _coconut_match_set_name_args  #385 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #385 (line in Coconut source)

        if not _coconut_match_check_2:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #386 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_2 = True  #386 (line in Coconut source)
            if _coconut_match_check_2:  #386 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #386 (line in Coconut source)
                args = _coconut_match_set_name_args  #386 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #389 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #390 (line in Coconut source)
                else:  #389 (line in Coconut source)
                    _coconut_match_check_2 = False  #386 (line in Coconut source)

        if not _coconut_match_check_2:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #391 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #391 (line in Coconut source)
                if not _coconut_match_kwargs:  #391 (line in Coconut source)
                    _coconut_match_check_2 = True  #391 (line in Coconut source)
            if _coconut_match_check_2:  #391 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #391 (line in Coconut source)
                args = _coconut_match_set_name_args  #391 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #394 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #395 (line in Coconut source)
                else:  #394 (line in Coconut source)
                    _coconut_match_check_2 = False  #391 (line in Coconut source)

        if not _coconut_match_check_2:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #396 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_2 = True  #396 (line in Coconut source)
            if _coconut_match_check_2:  #396 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #396 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #397 (line in Coconut source)



        if _coconut_match_check_2 is False:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)




_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def vector(tp: TypeForm[_coconut_typevar_A_18], k: int) -> Gen[T.List[_coconut_typevar_A_18]]:  #400 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #400 (line in Coconut source)


def _quot2(i: int) -> int:  #407 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #407 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #411 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #415 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #411 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #419 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #421 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #422 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #423 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #424 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #419 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #428 (line in Coconut source)
    if (isinstance)(xs, str):  #429 (line in Coconut source)
        return y  #429 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #428 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #432 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #437 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #439 (line in Coconut source)
    _coconut_where_removals_0 = (  #440 (line in Coconut source)
        xs[:i] + xs[i + k:]  #441 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #442 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #443 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #445 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #446 (line in Coconut source)
        for i, x in enumerate(xs)  #447 (line in Coconut source)
        for y in shrink_elem(x))  #448 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #432 (line in Coconut source)


def _shrink_tuple(  #452 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])],  #453 (line in Coconut source)
    xs: T.Tuple[T.Any, ...]  #454 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #455 (line in Coconut source)
    return (  #456 (line in Coconut source)
        xs[:i] + (y,) + xs[i + 1:]  #457 (line in Coconut source)
        for i, (x, shr) in enumerate(zip(xs, shrinkers))  #458 (line in Coconut source)
        for y in shr(x))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #452 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def shrink(tp: T.Any, x: _coconut_typevar_A_19) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #463 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #467 (line in Coconut source)
    _load_instances()  #469 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #470 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_1, _coconut_where_args_1, x)  #468 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #463 (line in Coconut source)


if TYPE_CHECKING:  #473 (line in Coconut source)
    @_coconut_tco  #473 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #473 (line in Coconut source)
        """shrink, given tp's origin and args."""  #473 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #504 (line in Coconut source)
        _coconut_case_x_0 = x  #476 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__shrink__"):  #476 (line in Coconut source)
            return method(_coconut_case_x_0, "__shrink__")(*args)  #476 (line in Coconut source)
        _coconut_case_item_12 = origin  #477 (line in Coconut source)
        if _coconut.bool():  #477 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #477 (line in Coconut source)
            return [False,] if _coconut_case_x_1 else []  #477 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #478 (line in Coconut source)
        _coconut_case_origin_11 = origin  #478 (line in Coconut source)
        if _coconut_case_origin_11 is int or _coconut_case_origin_11 is T.Any and (isinstance)(_coconut_case_x_2, int):  #478 (line in Coconut source)
            return ([] if (isinstance)(_coconut_case_x_2, bool) else shrinkIntegral(_coconut_case_x_2))  #479 (line in Coconut source)
        _coconut_case_item_13 = origin  #481 (line in Coconut source)
        if _coconut.bool():  #481 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #481 (line in Coconut source)
            return _shrink_float(_coconut_case_x_3)  #481 (line in Coconut source)
        _coconut_case_item_14 = origin  #482 (line in Coconut source)
        if _coconut.bool():  #482 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #482 (line in Coconut source)
            return shrinkList(lambda c: ["a",] if c != "a" else [], _coconut_case_x_4)  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #483 (line in Coconut source)
            return next((shrink(a, _coconut_case_x_5) for a in args if _matches(a, _coconut_case_x_5)), [])  #483 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_15 = origin  #485 (line in Coconut source)
        _coconut_case_item_16 = args  #485 (line in Coconut source)
        if _coconut.bool():  #485 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #485 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #485 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #485 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            return shrinkList(_coconut_partial(shrink, elem_tp), _coconut_case_x_6)  #485 (line in Coconut source)
        _coconut_case_item_18 = origin  #486 (line in Coconut source)
        if _coconut.bool():  #486 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #486 (line in Coconut source)
            return _shrink_tuple([_coconut_partial(shrink, a) for a in args], _coconut_case_x_7)  #486 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #487 (line in Coconut source)
        _coconut_case_origin_12 = origin  #487 (line in Coconut source)
        if _coconut_case_origin_12 in (list, _abc.Sequence, _abc.Iterable):  #487 (line in Coconut source)
            return shrinkList(  #487 (line in Coconut source)
                _coconut_partial(shrink, args[0] if args else int), _coconut_case_x_8)  #488 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #490 (line in Coconut source)
        _coconut_case_origin_13 = origin  #490 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #490 (line in Coconut source)
            return ((fmap)(type(_coconut_case_x_9),  #492 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(_coconut_case_x_9, key=repr))))  #491 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #494 (line in Coconut source)
        _coconut_case_origin_14 = origin  #494 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #494 (line in Coconut source)
            return ((fmap)(dict,  #496 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(_coconut_case_x_10.items()))))  #495 (line in Coconut source)
        _coconut_case_item_19 = x  #498 (line in Coconut source)
        if _coconut.bool():  #498 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Just)  #498 (line in Coconut source)
            _coconut_case_origin_15 = origin  #498 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(_coconut_case_item_19)[0]  #498 (line in Coconut source)
            if _coconut_case_origin_15 is Maybe or _coconut_case_origin_15 is Just:  #498 (line in Coconut source)
                return [nothing,] + [  #498 (line in Coconut source)
                    Just(z) for z in shrink(args[0] if args else int, _coconut_case_y_0)]  #499 (line in Coconut source)
        _coconut_case_item_20 = origin  #501 (line in Coconut source)
        _coconut_case_item_21 = x  #501 (line in Coconut source)
        if _coconut.bool():  #502 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, Left)  #502 (line in Coconut source)
            l = _coconut.fields_of(Left)(_coconut_case_item_21)[0]  #502 (line in Coconut source)
            return [Left(z) for z in shrink(args[0] if args else int, l)]  #502 (line in Coconut source)
        _coconut_case_item_22 = origin  #504 (line in Coconut source)
        _coconut_case_item_23 = x  #504 (line in Coconut source)
        if _coconut.bool():  #505 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Right)  #505 (line in Coconut source)
            r = _coconut.fields_of(Right)(_coconut_case_item_23)[0]  #505 (line in Coconut source)
            return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #505 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_x_11 = _coconut_sentinel  #507 (line in Coconut source)
        if (hasattr)(_coconut_case_x_11, "_fields") and (isinstance)(_coconut_case_x_11, _coconut_case_origin_16):  #507 (line in Coconut source)
            _coconut_where_fields_0 = tuple((getattr(_coconut_case_x_11, name) for name in _coconut_case_x_11._fields))  #511 (line in Coconut source)
            _coconut_where_types_1 = (tuple)(field_types(type(_coconut_case_x_11), args, _coconut_case_origin_16).values())  #512 (line in Coconut source)
            return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is _coconut_case_origin_16),  #508 (line in Coconut source)
                lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(_coconut_case_x_11))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #509 (line in Coconut source)

        return []  #513 (line in Coconut source)


else:  #473 (line in Coconut source)
    @_coconut_tco  #473 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #474 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #473 (line in Coconut source)
        """shrink, given tp's origin and args."""  #473 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #473 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #473 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #473 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #473 (line in Coconut source)
        if not _coconut_match_check_3:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #476 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #476 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #476 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #476 (line in Coconut source)
                if not _coconut_match_kwargs:  #476 (line in Coconut source)
                    _coconut_match_check_3 = True  #476 (line in Coconut source)
            if _coconut_match_check_3:  #476 (line in Coconut source)
                args = _coconut_match_set_name_args  #476 (line in Coconut source)
                x = _coconut_match_set_name_x  #476 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #476 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #476 (line in Coconut source)
                else:  #476 (line in Coconut source)
                    _coconut_match_check_3 = False  #476 (line in Coconut source)

        if not _coconut_match_check_3:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #477 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #477 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #477 (line in Coconut source)
                    if not _coconut_match_kwargs:  #477 (line in Coconut source)
                        _coconut_match_check_3 = True  #477 (line in Coconut source)
            if _coconut_match_check_3:  #477 (line in Coconut source)
                x = _coconut_match_set_name_x  #477 (line in Coconut source)

                return [False,] if x else []  #477 (line in Coconut source)

        if not _coconut_match_check_3:  #478 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #478 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #478 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #478 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #478 (line in Coconut source)
                if not _coconut_match_kwargs:  #478 (line in Coconut source)
                    _coconut_match_check_3 = True  #478 (line in Coconut source)
            if _coconut_match_check_3:  #478 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #478 (line in Coconut source)
                x = _coconut_match_set_name_x  #478 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #478 (line in Coconut source)

                    if (isinstance)(x, bool):  #479 (line in Coconut source)
                        return []  #479 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #479 (line in Coconut source)
                else:  #478 (line in Coconut source)
                    _coconut_match_check_3 = False  #478 (line in Coconut source)

        if not _coconut_match_check_3:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                if _coconut_match_args[0] == float:  #481 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #481 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_3 = True  #481 (line in Coconut source)
            if _coconut_match_check_3:  #481 (line in Coconut source)
                x = _coconut_match_set_name_x  #481 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #481 (line in Coconut source)

        if not _coconut_match_check_3:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                if _coconut_match_args[0] == str:  #482 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #482 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_3 = True  #482 (line in Coconut source)
            if _coconut_match_check_3:  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #482 (line in Coconut source)

        if not _coconut_match_check_3:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #483 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #483 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #483 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_16  #483 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #483 (line in Coconut source)
                    if not _coconut_match_kwargs:  #483 (line in Coconut source)
                        _coconut_match_check_3 = True  #483 (line in Coconut source)
            if _coconut_match_check_3:  #483 (line in Coconut source)
                args = _coconut_match_set_name_args  #483 (line in Coconut source)
                x = _coconut_match_set_name_x  #483 (line in Coconut source)

                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #483 (line in Coconut source)


        if not _coconut_match_check_3:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #485 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #485 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #485 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut_match_temp_18[1] == Ellipsis):  #485 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_18[0]  #485 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #485 (line in Coconut source)
                        if not _coconut_match_kwargs:  #485 (line in Coconut source)
                            _coconut_match_check_3 = True  #485 (line in Coconut source)
            if _coconut_match_check_3:  #485 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #485 (line in Coconut source)
                x = _coconut_match_set_name_x  #485 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #485 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #485 (line in Coconut source)

        if not _coconut_match_check_3:  #486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #486 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #486 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #486 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #486 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_20  #486 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #486 (line in Coconut source)
                    if not _coconut_match_kwargs:  #486 (line in Coconut source)
                        _coconut_match_check_3 = True  #486 (line in Coconut source)
            if _coconut_match_check_3:  #486 (line in Coconut source)
                args = _coconut_match_set_name_args  #486 (line in Coconut source)
                x = _coconut_match_set_name_x  #486 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #486 (line in Coconut source)

        if not _coconut_match_check_3:  #487 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #487 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #487 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #487 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #487 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #487 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #487 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #487 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #487 (line in Coconut source)
                if not _coconut_match_kwargs:  #487 (line in Coconut source)
                    _coconut_match_check_3 = True  #487 (line in Coconut source)
            if _coconut_match_check_3:  #487 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #487 (line in Coconut source)
                args = _coconut_match_set_name_args  #487 (line in Coconut source)
                x = _coconut_match_set_name_x  #487 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #487 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #487 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #488 (line in Coconut source)
                else:  #487 (line in Coconut source)
                    _coconut_match_check_3 = False  #487 (line in Coconut source)

        if not _coconut_match_check_3:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #490 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #490 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #490 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #490 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #490 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #490 (line in Coconut source)
                if not _coconut_match_kwargs:  #490 (line in Coconut source)
                    _coconut_match_check_3 = True  #490 (line in Coconut source)
            if _coconut_match_check_3:  #490 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #490 (line in Coconut source)
                args = _coconut_match_set_name_args  #490 (line in Coconut source)
                x = _coconut_match_set_name_x  #490 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #490 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x),  #492 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #491 (line in Coconut source)
                else:  #490 (line in Coconut source)
                    _coconut_match_check_3 = False  #490 (line in Coconut source)

        if not _coconut_match_check_3:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #494 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #494 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #494 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #494 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_28  #494 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_29  #494 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #494 (line in Coconut source)
                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                    _coconut_match_check_3 = True  #494 (line in Coconut source)
            if _coconut_match_check_3:  #494 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #494 (line in Coconut source)
                args = _coconut_match_set_name_args  #494 (line in Coconut source)
                x = _coconut_match_set_name_x  #494 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #494 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict,  #496 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #495 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut_match_check_3 = False  #494 (line in Coconut source)

        if not _coconut_match_check_3:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #498 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #498 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just):  #498 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #498 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[0]  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_3 = True  #498 (line in Coconut source)
            if _coconut_match_check_3:  #498 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #498 (line in Coconut source)
                args = _coconut_match_set_name_args  #498 (line in Coconut source)
                y = _coconut_match_set_name_y  #498 (line in Coconut source)
                if origin is Maybe or origin is Just:  #498 (line in Coconut source)

                    return [nothing,] + [  #498 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #499 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_3 = False  #498 (line in Coconut source)

        if not _coconut_match_check_3:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #501 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #501 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #501 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2]  #501 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Left):  #501 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #501 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_34[0]  #501 (line in Coconut source)
                            if not _coconut_match_kwargs:  #501 (line in Coconut source)
                                _coconut_match_check_3 = True  #501 (line in Coconut source)
            if _coconut_match_check_3:  #501 (line in Coconut source)
                args = _coconut_match_set_name_args  #501 (line in Coconut source)
                l = _coconut_match_set_name_l  #501 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #502 (line in Coconut source)

        if not _coconut_match_check_3:  #504 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #504 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #504 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #504 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #504 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2]  #504 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Right):  #504 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Right, 'Right', 1)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #504 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_36[0]  #504 (line in Coconut source)
                            if not _coconut_match_kwargs:  #504 (line in Coconut source)
                                _coconut_match_check_3 = True  #504 (line in Coconut source)
            if _coconut_match_check_3:  #504 (line in Coconut source)
                args = _coconut_match_set_name_args  #504 (line in Coconut source)
                r = _coconut_match_set_name_r  #504 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #505 (line in Coconut source)

        if not _coconut_match_check_3:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #507 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #507 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #507 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #507 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #507 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #507 (line in Coconut source)
                if not _coconut_match_kwargs:  #507 (line in Coconut source)
                    _coconut_match_check_3 = True  #507 (line in Coconut source)
            if _coconut_match_check_3:  #507 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #507 (line in Coconut source)
                args = _coconut_match_set_name_args  #507 (line in Coconut source)
                x = _coconut_match_set_name_x  #507 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #507 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #511 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #512 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #508 (line in Coconut source)
                        lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys), _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #509 (line in Coconut source)

                else:  #507 (line in Coconut source)
                    _coconut_match_check_3 = False  #507 (line in Coconut source)

        if not _coconut_match_check_3:  #513 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #513 (line in Coconut source)
            if _coconut_match_args_len == 3:  #513 (line in Coconut source)
                if not _coconut_match_kwargs:  #513 (line in Coconut source)
                    _coconut_match_check_3 = True  #513 (line in Coconut source)
            if _coconut_match_check_3:  #513 (line in Coconut source)

                return []  #513 (line in Coconut source)



        if _coconut_match_check_3 is False:  #473 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args, _coconut_match_kwargs)  #473 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #516 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #517 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #516 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #523 (line in Coconut source)
if TYPE_CHECKING:  #523 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_20'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #523 (line in Coconut source)
        __match_args__ = ('getPositive',)  #523 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_20'):  #523 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #523 (line in Coconut source)
        @_coconut.property  #523 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_20':  #523 (line in Coconut source)
            raise _coconut.NotImplementedError()  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_20')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #523 (line in Coconut source)
        __slots__ = ()  #523 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #523 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #527 (line in Coconut source)

    __slots__ = ()  #523 (line in Coconut source)
    _coconut_is_data = True  #523 (line in Coconut source)
    __match_args__ = ('getPositive',)  #523 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #523 (line in Coconut source)
    def __eq__(self, other):  #523 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #523 (line in Coconut source)
    def __hash__(self):  #523 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #523 (line in Coconut source)
    if not TYPE_CHECKING:  #523 (line in Coconut source)
        getPositive: _coconut_typevar_A_20  #523 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #523 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #523 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #523 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #523 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #523 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #523 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #523 (line in Coconut source)

    @classmethod  #529 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #530 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #531 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #533 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, T.cast(T.Any, self.getPositive)) if y > 0)  #534 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #534 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #537 (line in Coconut source)
if TYPE_CHECKING:  #537 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_21'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #537 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #537 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_21'):  #537 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #537 (line in Coconut source)
        @_coconut.property  #537 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_21':  #537 (line in Coconut source)
            raise _coconut.NotImplementedError()  #537 (line in Coconut source)
else:  #537 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_21')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #537 (line in Coconut source)
        __slots__ = ()  #537 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_21], _coconut.typing.Generic[_coconut_typevar_A_21]):  #537 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #540 (line in Coconut source)

    __slots__ = ()  #537 (line in Coconut source)
    _coconut_is_data = True  #537 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #537 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #537 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #537 (line in Coconut source)
    def __eq__(self, other):  #537 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #537 (line in Coconut source)
    def __hash__(self):  #537 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #537 (line in Coconut source)
    if not TYPE_CHECKING:  #537 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_21  #537 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #537 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #537 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #537 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #537 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #537 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #537 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #537 (line in Coconut source)

    @classmethod  #542 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #543 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #544 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #546 (line in Coconut source)
        return (NonNegative(y)  #548 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonNegative))  #549 (line in Coconut source)
            if y >= 0)  #550 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #547 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #554 (line in Coconut source)
if TYPE_CHECKING:  #554 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_22'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #554 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #554 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_22'):  #554 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #554 (line in Coconut source)
        @_coconut.property  #554 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_22':  #554 (line in Coconut source)
            raise _coconut.NotImplementedError()  #554 (line in Coconut source)
else:  #554 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_22')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #554 (line in Coconut source)
        __slots__ = ()  #554 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_22], _coconut.typing.Generic[_coconut_typevar_A_22]):  #554 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #557 (line in Coconut source)

    __slots__ = ()  #554 (line in Coconut source)
    _coconut_is_data = True  #554 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #554 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #554 (line in Coconut source)
    def __eq__(self, other):  #554 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #554 (line in Coconut source)
    def __hash__(self):  #554 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #554 (line in Coconut source)
    if not TYPE_CHECKING:  #554 (line in Coconut source)
        getNonZero: _coconut_typevar_A_22  #554 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #554 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #554 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #554 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #554 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #554 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #554 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #554 (line in Coconut source)

    @classmethod  #559 (line in Coconut source)
    @_coconut_tco  #560 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #560 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #561 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #563 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #564 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #564 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #567 (line in Coconut source)
if TYPE_CHECKING:  #567 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #567 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #567 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_23]'):  #567 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #567 (line in Coconut source)
        @_coconut.property  #567 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_23]':  #567 (line in Coconut source)
            raise _coconut.NotImplementedError()  #567 (line in Coconut source)
else:  #567 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #567 (line in Coconut source)
        __slots__ = ()  #567 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #567 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #571 (line in Coconut source)

    __slots__ = ()  #567 (line in Coconut source)
    _coconut_is_data = True  #567 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #567 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #567 (line in Coconut source)
    def __eq__(self, other):  #567 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #567 (line in Coconut source)
    def __hash__(self):  #567 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #567 (line in Coconut source)
    if not TYPE_CHECKING:  #567 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_23]  #567 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #567 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #567 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #567 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #567 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #567 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #567 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #567 (line in Coconut source)

    @classmethod  #573 (line in Coconut source)
    @_coconut_tco  #574 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #574 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #575 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #577 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #578 (line in Coconut source)


# Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #578 (line in Coconut source)

class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #584 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #598 (line in Coconut source)


    __slots__ = ()  #584 (line in Coconut source)
    _coconut_is_data = True  #584 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #584 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #584 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #584 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #584 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #584 (line in Coconut source)
    def __eq__(self, other):  #584 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #584 (line in Coconut source)
    def __hash__(self):  #584 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #584 (line in Coconut source)
    if not TYPE_CHECKING:  #584 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #584 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]  #584 (line in Coconut source)
        labels: T.Tuple[str, ...]  #584 (line in Coconut source)
        messages: T.Tuple[str, ...]  #584 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #584 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #584 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #584 (line in Coconut source)
        options: T.Dict[str, T.Any]  #584 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #584 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #584 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #584 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #584 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #584 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #584 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #584 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #584 (line in Coconut source)
    def __new__(cls,  #584 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #585 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]=(),  #586 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #587 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #588 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #589 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #590 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #591 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #592 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #593 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #584 (line in Coconut source)
    if not TYPE_CHECKING:  #584 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #584 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #584 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #584 (line in Coconut source)

class Discard(Exception):  #601 (line in Coconut source)
    """What discard raises."""  #602 (line in Coconut source)


class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #605 (line in Coconut source)
    __slots__ = ()  #605 (line in Coconut source)
    _coconut_is_data = True  #605 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #605 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #605 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #605 (line in Coconut source)
    def __eq__(self, other):  #605 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #605 (line in Coconut source)
    def __hash__(self):  #605 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #605 (line in Coconut source)
    if not TYPE_CHECKING:  #605 (line in Coconut source)
        outcome: _Outcome  #605 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #605 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #605 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #605 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #605 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #605 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #605 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #605 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #605 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #605 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #605 (line in Coconut source)
    if not TYPE_CHECKING:  #605 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #605 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #605 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #605 (line in Coconut source)


class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #608 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #612 (line in Coconut source)
    __slots__ = ()  #608 (line in Coconut source)
    _coconut_is_data = True  #608 (line in Coconut source)
    __match_args__ = ('rose',)  #608 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #608 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #608 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #608 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #608 (line in Coconut source)
    def __eq__(self, other):  #608 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #608 (line in Coconut source)
    def __hash__(self):  #608 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #608 (line in Coconut source)
    if not TYPE_CHECKING:  #608 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #608 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #608 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #608 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #608 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #608 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #608 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #608 (line in Coconut source)

    def __repr__(self) -> str:  #613 (line in Coconut source)
        return "<Property>"  #613 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #613 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #616 (line in Coconut source)
    return _Rose(_Outcome(ok))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #616 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #620 (line in Coconut source)
    try:  #621 (line in Coconut source)
        result = func()  #622 (line in Coconut source)
    except Discard:  #623 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #624 (line in Coconut source)
    except Exception as err:  #625 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #626 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #620 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #630 (line in Coconut source)
    import inspect  #631 (line in Coconut source)
    hints = T.get_type_hints(func)  #632 (line in Coconut source)
    return [  #633 (line in Coconut source)
        hints.get(p.name, T.Any)  #634 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #635 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (  #636 (line in Coconut source)
            p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #630 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def _function_property(  #642 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #643 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #644 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=()  #645 (line in Coconut source)
    ) -> Property:  #646 (line in Coconut source)
    if not types:  #647 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #647 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #647 (line in Coconut source)
        arbitrary(types[0]),  #648 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #649 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #642 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def property(prop: T.Any) -> Property:  #654 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #661 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #662 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #663 (line in Coconut source)
    if TYPE_CHECKING:  #663 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #663 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #663 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #663 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #663 (line in Coconut source)
            _coconut_case_match_check_0 = True  #663 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #663 (line in Coconut source)
        if TYPE_CHECKING:  #663 (line in Coconut source)
            try: assert _coconut.isinstance(prop, Property)  #663 (line in Coconut source)
            finally: pass  #663 (line in Coconut source)
        return prop  #664 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #665 (line in Coconut source)
        if TYPE_CHECKING:  #665 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #665 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, Property)  #665 (line in Coconut source)
            finally: pass  #665 (line in Coconut source)
        _coconut_case_match_check_0 = True  #665 (line in Coconut source)
        if _coconut_case_match_check_0:  #665 (line in Coconut source)
            _coconut_case_match_check_0 = False  #665 (line in Coconut source)
            if not _coconut_case_match_check_0:  #665 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #665 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #665 (line in Coconut source)

            if not _coconut_case_match_check_0:  #665 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #665 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #665 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #665 (line in Coconut source)
            if TYPE_CHECKING:  #665 (line in Coconut source)
                try: assert _coconut.isinstance(prop, bool) or prop is None  #665 (line in Coconut source)
                finally: pass  #665 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #666 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #667 (line in Coconut source)
        if TYPE_CHECKING:  #667 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #667 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, bool) and prop is not None  #667 (line in Coconut source)
            finally: pass  #667 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #667 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut_matched_fields  #667 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #667 (line in Coconut source)
                _coconut_case_match_check_0 = True  #667 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #667 (line in Coconut source)
            if TYPE_CHECKING:  #667 (line in Coconut source)
                try: assert _coconut.isinstance(prop, IO)  #667 (line in Coconut source)
                finally: pass  #667 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #668 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #669 (line in Coconut source)
        if TYPE_CHECKING:  #669 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #669 (line in Coconut source)
            try: assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #669 (line in Coconut source)
            finally: pass  #669 (line in Coconut source)
        _coconut_case_match_check_0 = True  #669 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #669 (line in Coconut source)
            _coconut_case_match_check_0 = False  #669 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #669 (line in Coconut source)
            if TYPE_CHECKING:  #669 (line in Coconut source)
                assert type(prop) is tuple and not prop  #669 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #670 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #671 (line in Coconut source)
        if TYPE_CHECKING:  #671 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #671 (line in Coconut source)
        _coconut_case_match_check_0 = True  #671 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #671 (line in Coconut source)
            _coconut_case_match_check_0 = False  #671 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #671 (line in Coconut source)
            if TYPE_CHECKING:  #671 (line in Coconut source)
                assert callable(prop)  #671 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #672 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #662 (line in Coconut source)
        if TYPE_CHECKING:  #662 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #662 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #662 (line in Coconut source)
                _coconut.match_already_handled()  #662 (line in Coconut source)
            else:  #662 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #662 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #662 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #654 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def _with_arg(show_arg: _coconut.typing.Callable[[], str], rose: _Rose) -> _Rose:  #676 (line in Coconut source)
    """An argument for a test, which is only shown now if the test failed (most of them don't)."""  #677 (line in Coconut source)
    _coconut_where_arg_0 = show_arg() if rose.outcome.ok is False else show_arg  #679 (line in Coconut source)


    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(_coconut_where_arg_0,) + rose.outcome.args))  #678 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #676 (line in Coconut source)


def _shown_args(outcome: _Outcome) -> T.List[str]:  #682 (line in Coconut source)
    return [arg if (isinstance)(arg, str) else arg() for arg in outcome.args]  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_args)  #682 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _rose_for(  #686 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #687 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #688 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #689 (line in Coconut source)
    n: int,  #690 (line in Coconut source)
    seed: int,  #691 (line in Coconut source)
    x: T.Any  #692 (line in Coconut source)
    ) -> _Rose:  #693 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #694 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #696 (line in Coconut source)
# (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(_coconut_partial(show_arg, x), rose), _coconut_where_rose_0)  #698 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #695 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #686 (line in Coconut source)


@_coconut_tco  #701 (line in Coconut source)
def _for_all_rose(  #701 (line in Coconut source)
    gen: Gen,  #702 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #703 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #704 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #705 (line in Coconut source)
    n: int,  #706 (line in Coconut source)
    r: _random.Random  #707 (line in Coconut source)
    ) -> _Rose:  #708 (line in Coconut source)
    _coconut_where_x_0 = asGen(gen).run(n, r)  #710 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #709 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #701 (line in Coconut source)


def forAllShrinkShow(  #713 (line in Coconut source)
    gen: Gen,  #714 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #715 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #716 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #717 (line in Coconut source)
    ) -> Property:  #718 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #721 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #713 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def forAllShrink(  #725 (line in Coconut source)
    gen: Gen,  #726 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #727 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #728 (line in Coconut source)
    ) -> Property:  #729 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #732 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #725 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #736 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #736 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #744 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #744 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #748 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #748 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #752 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #752 (line in Coconut source)


@_coconut_tco  #756 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #756 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #756 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #760 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #764 (line in Coconut source)
    if cond:  #765 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #765 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #765 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #760 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #771 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #775 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #776 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #771 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #782 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #786 (line in Coconut source)
    if x == y:  #787 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #787 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " /= " + show(y), False)  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #782 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #790 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #794 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #790 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #798 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #802 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #798 (line in Coconut source)


@_coconut_tco  #806 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #806 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #809 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #806 (line in Coconut source)


@_coconut_tco  #813 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #813 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #816 (line in Coconut source)
    if cond:  #817 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #817 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #813 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #820 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #820 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #827 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #830 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #827 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def once(prop: T.Any) -> Property:  #834 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #837 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #834 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #841 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #848 (line in Coconut source)


    return (_Rose(_Outcome(  #842 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #843 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #844 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #845 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #846 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #842 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #841 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #851 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #855 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #851 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #859 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #861 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #860 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #859 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #864 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #868 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #869 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #864 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #875 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #888 (line in Coconut source)


    __slots__ = ()  #875 (line in Coconut source)
    _coconut_is_data = True  #875 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #875 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #875 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #875 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #875 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #875 (line in Coconut source)
    def __eq__(self, other):  #875 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #875 (line in Coconut source)
    def __hash__(self):  #875 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #875 (line in Coconut source)
    if not TYPE_CHECKING:  #875 (line in Coconut source)
        maxSuccess: int  #875 (line in Coconut source)
        maxDiscardRatio: int  #875 (line in Coconut source)
        maxSize: int  #875 (line in Coconut source)
        maxShrinks: int  #875 (line in Coconut source)
        chatty: bool  #875 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #875 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #875 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #875 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #875 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #875 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #875 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #875 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #875 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #875 (line in Coconut source)
    def __new__(cls,  #875 (line in Coconut source)
        maxSuccess: int=100,  #876 (line in Coconut source)
        maxDiscardRatio: int=10,  #877 (line in Coconut source)
        maxSize: int=100,  #878 (line in Coconut source)
        maxShrinks: int=1000,  #879 (line in Coconut source)
        chatty: bool=True,  #880 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #881 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #882 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #875 (line in Coconut source)
    if not TYPE_CHECKING:  #875 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #875 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #875 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #875 (line in Coconut source)

stdArgs = Args()  #891 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #894 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #897 (line in Coconut source)
    __slots__ = ()  #894 (line in Coconut source)
    if TYPE_CHECKING:  #894 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #894 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #894 (line in Coconut source)
    else:  #894 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #894 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #894 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #898 (line in Coconut source)
    __slots__ = ()  #898 (line in Coconut source)
    _coconut_is_data = True  #898 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #898 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #898 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #898 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #898 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #898 (line in Coconut source)
    def __eq__(self, other):  #898 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #898 (line in Coconut source)
    def __hash__(self):  #898 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #898 (line in Coconut source)
    if not TYPE_CHECKING:  #898 (line in Coconut source)
        numTests: int  #898 (line in Coconut source)
        labels: T.Dict[str, int]  #898 (line in Coconut source)
        output: str  #898 (line in Coconut source)
        numDiscarded: int  #898 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #898 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #898 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #898 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #898 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #898 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #898 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #898 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #898 (line in Coconut source)
    def __new__(cls,  #898 (line in Coconut source)
        numTests: int,  #899 (line in Coconut source)
        labels: T.Dict[str, int],  #900 (line in Coconut source)
        output: str,  #901 (line in Coconut source)
        numDiscarded: int=0,  #902 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #903 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #898 (line in Coconut source)
    if not TYPE_CHECKING:  #898 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #898 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #898 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #898 (line in Coconut source)
class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #905 (line in Coconut source)
    __slots__ = ()  #905 (line in Coconut source)
    _coconut_is_data = True  #905 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #905 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #905 (line in Coconut source)
    def __eq__(self, other):  #905 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #905 (line in Coconut source)
    def __hash__(self):  #905 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #905 (line in Coconut source)
    if not TYPE_CHECKING:  #905 (line in Coconut source)
        numTests: int  #905 (line in Coconut source)
        numDiscarded: int  #905 (line in Coconut source)
        output: str  #905 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #905 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #905 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #905 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #905 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #905 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #905 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #905 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #905 (line in Coconut source)
class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #906 (line in Coconut source)
    __slots__ = ()  #906 (line in Coconut source)
    _coconut_is_data = True  #906 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #906 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #906 (line in Coconut source)
    def __eq__(self, other):  #906 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #906 (line in Coconut source)
    def __hash__(self):  #906 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #906 (line in Coconut source)
    if not TYPE_CHECKING:  #906 (line in Coconut source)
        numTests: int  #906 (line in Coconut source)
        numShrinks: int  #906 (line in Coconut source)
        failingTestCase: T.List[str]  #906 (line in Coconut source)
        reason: str  #906 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #906 (line in Coconut source)
        output: str  #906 (line in Coconut source)
        usedSeed: int  #906 (line in Coconut source)
        usedSize: int  #906 (line in Coconut source)
        numDiscarded: int  #906 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #906 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #906 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #906 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #906 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #906 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #906 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #906 (line in Coconut source)
    def __new__(cls,  #906 (line in Coconut source)
        numTests: int,  #907 (line in Coconut source)
        numShrinks: int,  #908 (line in Coconut source)
        failingTestCase: T.List[str],  #909 (line in Coconut source)
        reason: str,  #910 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #911 (line in Coconut source)
        output: str,  #912 (line in Coconut source)
        usedSeed: int=0,  #913 (line in Coconut source)
        usedSize: int=0,  #914 (line in Coconut source)
        numDiscarded: int=0):  #915 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #906 (line in Coconut source)
    if not TYPE_CHECKING:  #906 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #906 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #906 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #906 (line in Coconut source)
class NoExpectedFailure(_coconut_union_Result, _coconut.typing.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #917 (line in Coconut source)
    __slots__ = ()  #917 (line in Coconut source)
    _coconut_is_data = True  #917 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #917 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #917 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #917 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #917 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #917 (line in Coconut source)
    def __eq__(self, other):  #917 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #917 (line in Coconut source)
    def __hash__(self):  #917 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #917 (line in Coconut source)
    if not TYPE_CHECKING:  #917 (line in Coconut source)
        numTests: int  #917 (line in Coconut source)
        output: str  #917 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #917 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #917 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #917 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #917 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #917 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #917 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #917 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #917 (line in Coconut source)


if TYPE_CHECKING:  #894 (line in Coconut source)
    Result = Success | GaveUp | Failure | NoExpectedFailure  #894 (line in Coconut source)
else:  #894 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #894 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #894 (line in Coconut source)
    Result = _coconut_union_Result  #894 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #920 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #923 (line in Coconut source)
    return (isinstance)(result, Success)  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #920 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #927 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #927 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #931 (line in Coconut source)
    _coconut_where_steps_0 = (  #933 (line in Coconut source)
        (list)(  #937 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None,  #934 (line in Coconut source)
            max_shrinks + 1))))  #935 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #932 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #931 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #941 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #941 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #945 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #945 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #948 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #948 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #952 (line in Coconut source)
    return "".join(  #953 (line in Coconut source)
        ("\n" + str(round(100 * k / passed)) + "% " + name  #954 (line in Coconut source)
        for name, k in _by_frequency(labels)))  #955 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #952 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #959 (line in Coconut source)
    return "".join(  #960 (line in Coconut source)
        (f"\n\n{name} ({total} in total):" + "".join(  #961 (line in Coconut source)
            (f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)))  #962 (line in Coconut source)
        for name, counts in tables.items()  #964 (line in Coconut source)
        for total in [sum(counts.values()),]))  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #959 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #969 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #977 (line in Coconut source)

    __slots__ = ()  #969 (line in Coconut source)
    _coconut_is_data = True  #969 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #969 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #969 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #969 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #969 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #969 (line in Coconut source)
    def __eq__(self, other):  #969 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #969 (line in Coconut source)
    def __hash__(self):  #969 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #969 (line in Coconut source)
    if not TYPE_CHECKING:  #969 (line in Coconut source)
        passed: int  #969 (line in Coconut source)
        discarded: int  #969 (line in Coconut source)
        labels: T.Dict[str, int]  #969 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #969 (line in Coconut source)
        options: T.Dict[str, T.Any]  #969 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #969 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #969 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #969 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #969 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #969 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #969 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #969 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #969 (line in Coconut source)
    def __new__(cls,  #969 (line in Coconut source)
        passed: int=0,  #970 (line in Coconut source)
        discarded: int=0,  #971 (line in Coconut source)
        labels: T.Dict[str, int]={},  #972 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #973 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #974 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #975 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #969 (line in Coconut source)
    if not TYPE_CHECKING:  #969 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #969 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #969 (line in Coconut source)

    @_coconut_tco  #979 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #979 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #979 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #979 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #982 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #982 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #986 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #990 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #991 (line in Coconut source)
    _coconut_where_failed_0 = ident(  #992 (line in Coconut source)
        _coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #993 (line in Coconut source)
    _coconut_where_shown_0 = _shown_args(_coconut_where_failed_0)  #995 (line in Coconut source)
    _coconut_where_reason_0 = ((  #996 (line in Coconut source)
        "Falsified"  #997 (line in Coconut source)
        if _coconut_where_failed_0.error is None  #998 (line in Coconut source)
        else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if  #999 (line in Coconut source)
        (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #996 (line in Coconut source)
    _coconut_where_output_0 = (  #1001 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #1002 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #1003 (line in Coconut source)
        + "".join(("\n" + line for line in _coconut_where_shown_0 + list(_coconut_where_failed_0.messages))))  #1004 (line in Coconut source)


# Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #987 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, _coconut_where_shown_0, _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #988 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #986 (line in Coconut source)


class Confidence(_coconut.typing.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #1011 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #1016 (line in Coconut source)


    __slots__ = ()  #1011 (line in Coconut source)
    _coconut_is_data = True  #1011 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #1011 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1011 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1011 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1011 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1011 (line in Coconut source)
    def __eq__(self, other):  #1011 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1011 (line in Coconut source)
    def __hash__(self):  #1011 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1011 (line in Coconut source)
    if not TYPE_CHECKING:  #1011 (line in Coconut source)
        certainty: int  #1011 (line in Coconut source)
        tolerance: float  #1011 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1011 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1011 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1011 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1011 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1011 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #1011 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1011 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #1011 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #1019 (line in Coconut source)


class _Coverage(_coconut.typing.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #1022 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #1023 (line in Coconut source)

    __slots__ = ()  #1022 (line in Coconut source)
    _coconut_is_data = True  #1022 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #1022 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1022 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1022 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1022 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1022 (line in Coconut source)
    def __eq__(self, other):  #1022 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1022 (line in Coconut source)
    def __hash__(self):  #1022 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1022 (line in Coconut source)
    if not TYPE_CHECKING:  #1022 (line in Coconut source)
        what: str  #1022 (line in Coconut source)
        count: int  #1022 (line in Coconut source)
        total: int  #1022 (line in Coconut source)
        wanted: float  #1022 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1022 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1022 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1022 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1022 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1022 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #1022 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1022 (line in Coconut source)

    def bound(self, p: float) -> float:  #1025 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #1026 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #1028 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #1029 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #1030 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #1027 (line in Coconut source)


    def warning(  #1032 (line in Coconut source)
        self  #1033 (line in Coconut source)
        ) -> str:  #1034 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #1034 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #1032 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #1037 (line in Coconut source)
    return [  #1038 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #1039 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #1040 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #1041 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #1037 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #1046 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #1047 (line in Coconut source)
    return "".join(  #1048 (line in Coconut source)
        ("\n" + c.warning()  #1049 (line in Coconut source)
        for c in _coverage(run)  #1050 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #1051 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #1046 (line in Coconut source)


@_coconut_tco  #1055 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #1055 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #1058 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #1055 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100 for c in _coverage(run)))  #1056 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #1055 (line in Coconut source)


def _passed(run: _Run) -> Result:  #1061 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #1062 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(  #1072 (line in Coconut source)
        ("\n" + c.warning()  #1073 (line in Coconut source)
        for c in _coverage(run)  #1074 (line in Coconut source)
        if c.count < c.total * c.wanted / 100))  #1075 (line in Coconut source)


    return Success(  #1063 (line in Coconut source)
        run.passed,  #1064 (line in Coconut source)
        dict(run.labels),  #1065 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #1066 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #1067 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #1068 (line in Coconut source)
        run.discarded,  #1069 (line in Coconut source)
        run.tables)  #1070 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #1061 (line in Coconut source)


if TYPE_CHECKING:  #1079 (line in Coconut source)
    @_coconut_tco  #1079 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #1079 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1079 (line in Coconut source)

        if not run.options.get("expect", True):  #1082 (line in Coconut source)
            return run.finish(  #1082 (line in Coconut source)
                NoExpectedFailure(  #1083 (line in Coconut source)
                    run.passed,  #1084 (line in Coconut source)
                    f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1085 (line in Coconut source)
        if "checkCoverage" not in run.options:  #1088 (line in Coconut source)
            return run.finish(_passed(run))  #1088 (line in Coconut source)
        if _not_covered(run):  #1089 (line in Coconut source)
            return run.finish(  #1089 (line in Coconut source)
                Failure(  #1090 (line in Coconut source)
                    run.passed,  #1091 (line in Coconut source)
                    0, [],  #1092 (line in Coconut source)
                    "Insufficient coverage",  #1094 (line in Coconut source)
                    None,  #1095 (line in Coconut source)
                    f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1096 (line in Coconut source)
                        run)))  #1097 (line in Coconut source)
        _coconut_case_run_0 = _coconut_sentinel  #1101 (line in Coconut source)
        if _surely_covered(_coconut_case_run_0):  #1101 (line in Coconut source)
            return _coconut_case_run_0.finish(_passed(_coconut_case_run_0))  #1101 (line in Coconut source)
# until it's sure either way, keep doubling the number of tests
        _coconut_case_run_1 = _coconut_sentinel  #1103 (line in Coconut source)
        return _coconut_case_run_1._replace(options=_coconut_case_run_1.options | {"maxSuccess": 2 * _coconut_case_run_1.passed})  #1103 (line in Coconut source)


else:  #1079 (line in Coconut source)
    @_coconut_tco  #1079 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #1080 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1079 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1079 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1079 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1079 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1079 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1079 (line in Coconut source)
        if not _coconut_match_check_4:  #1082 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1082 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1082 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1082 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_42  #1082 (line in Coconut source)
                if not _coconut_match_kwargs:  #1082 (line in Coconut source)
                    _coconut_match_check_4 = True  #1082 (line in Coconut source)
            if _coconut_match_check_4:  #1082 (line in Coconut source)
                run = _coconut_match_set_name_run  #1082 (line in Coconut source)
                if not run.options.get("expect", True):  #1082 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1082 (line in Coconut source)
                        NoExpectedFailure(  #1083 (line in Coconut source)
                            run.passed,  #1084 (line in Coconut source)
                            f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1085 (line in Coconut source)
                else:  #1082 (line in Coconut source)
                    _coconut_match_check_4 = False  #1082 (line in Coconut source)

        if not _coconut_match_check_4:  #1088 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1088 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1088 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1088 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_43  #1088 (line in Coconut source)
                if not _coconut_match_kwargs:  #1088 (line in Coconut source)
                    _coconut_match_check_4 = True  #1088 (line in Coconut source)
            if _coconut_match_check_4:  #1088 (line in Coconut source)
                run = _coconut_match_set_name_run  #1088 (line in Coconut source)
                if "checkCoverage" not in run.options:  #1088 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1088 (line in Coconut source)
                else:  #1088 (line in Coconut source)
                    _coconut_match_check_4 = False  #1088 (line in Coconut source)

        if not _coconut_match_check_4:  #1089 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1089 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1089 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1089 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #1089 (line in Coconut source)
                if not _coconut_match_kwargs:  #1089 (line in Coconut source)
                    _coconut_match_check_4 = True  #1089 (line in Coconut source)
            if _coconut_match_check_4:  #1089 (line in Coconut source)
                run = _coconut_match_set_name_run  #1089 (line in Coconut source)
                if _not_covered(run):  #1089 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1089 (line in Coconut source)
                        Failure(  #1090 (line in Coconut source)
                            run.passed,  #1091 (line in Coconut source)
                            0, [],  #1092 (line in Coconut source)
                            "Insufficient coverage",  #1094 (line in Coconut source)
                            None,  #1095 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1096 (line in Coconut source)
                                run)))  #1097 (line in Coconut source)
                else:  #1089 (line in Coconut source)
                    _coconut_match_check_4 = False  #1089 (line in Coconut source)

        if not _coconut_match_check_4:  #1101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1101 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1101 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_45  #1101 (line in Coconut source)
                if not _coconut_match_kwargs:  #1101 (line in Coconut source)
                    _coconut_match_check_4 = True  #1101 (line in Coconut source)
            if _coconut_match_check_4:  #1101 (line in Coconut source)
                run = _coconut_match_set_name_run  #1101 (line in Coconut source)
                if _surely_covered(run):  #1101 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1101 (line in Coconut source)

                else:  #1101 (line in Coconut source)
                    _coconut_match_check_4 = False  #1101 (line in Coconut source)

        if not _coconut_match_check_4:  #1103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1103 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1103 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_46  #1103 (line in Coconut source)
                if not _coconut_match_kwargs:  #1103 (line in Coconut source)
                    _coconut_match_check_4 = True  #1103 (line in Coconut source)
            if _coconut_match_check_4:  #1103 (line in Coconut source)
                run = _coconut_match_set_name_run  #1103 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #1103 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1079 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed:', _coconut_match_args, _coconut_match_kwargs)  #1079 (line in Coconut source)




if TYPE_CHECKING:  #1106 (line in Coconut source)
    @_coconut_tco  #1106 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #1106 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1106 (line in Coconut source)

        if run.passed >= run.options["maxSuccess"]:  #1109 (line in Coconut source)
            return _enough_passed(run)  #1109 (line in Coconut source)
        if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1110 (line in Coconut source)
            return run.finish(  #1110 (line in Coconut source)
                GaveUp(  #1111 (line in Coconut source)
                    run.passed,  #1112 (line in Coconut source)
                    run.discarded,  #1113 (line in Coconut source)
                    "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1114 (line in Coconut source)
                        run.discarded  #1115 (line in Coconut source)
                    ) + " discarded tests."))  #1116 (line in Coconut source)
        max_size = run.options["maxSize"]  #1120 (line in Coconut source)
        size = min(  #1121 (line in Coconut source)
            max_size,  #1122 (line in Coconut source)
            (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1123 (line in Coconut source)
        first = run.passed == run.discarded == 0  #1125 (line in Coconut source)
        used_seed, used_size = (  #1126 (line in Coconut source)
            run.options["replay"]  #1127 (line in Coconut source)
            if first and run.options["replay"]  #1128 (line in Coconut source)
            else (rng.getrandbits(64), size))  #1129 (line in Coconut source)
        rose = p.rose(used_size, _random.Random(used_seed))  #1131 (line in Coconut source)
        return _after_test(  #1132 (line in Coconut source)
            rose,  #1133 (line in Coconut source)
            used_seed,  #1134 (line in Coconut source)
            used_size,  #1135 (line in Coconut source)
            run._replace(options=run.options | rose.outcome.options))  #1136 (line in Coconut source)


else:  #1106 (line in Coconut source)
    @_coconut_tco  #1106 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #1107 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1106 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1106 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1106 (line in Coconut source)
        if not _coconut_match_check_5:  #1109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1109 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1109 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1109 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_47  #1109 (line in Coconut source)
                if not _coconut_match_kwargs:  #1109 (line in Coconut source)
                    _coconut_match_check_5 = True  #1109 (line in Coconut source)
            if _coconut_match_check_5:  #1109 (line in Coconut source)
                run = _coconut_match_set_name_run  #1109 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #1109 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #1109 (line in Coconut source)
                else:  #1109 (line in Coconut source)
                    _coconut_match_check_5 = False  #1109 (line in Coconut source)

        if not _coconut_match_check_5:  #1110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1110 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1110 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_48  #1110 (line in Coconut source)
                if not _coconut_match_kwargs:  #1110 (line in Coconut source)
                    _coconut_match_check_5 = True  #1110 (line in Coconut source)
            if _coconut_match_check_5:  #1110 (line in Coconut source)
                run = _coconut_match_set_name_run  #1110 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1110 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1110 (line in Coconut source)
                        GaveUp(  #1111 (line in Coconut source)
                            run.passed,  #1112 (line in Coconut source)
                            run.discarded,  #1113 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1114 (line in Coconut source)
                                run.discarded  #1115 (line in Coconut source)
                            ) + " discarded tests."))  #1116 (line in Coconut source)
                else:  #1110 (line in Coconut source)
                    _coconut_match_check_5 = False  #1110 (line in Coconut source)

        if not _coconut_match_check_5:  #1119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1119 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #1119 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1119 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1119 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_49  #1119 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_50  #1119 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_51  #1119 (line in Coconut source)
                if not _coconut_match_kwargs:  #1119 (line in Coconut source)
                    _coconut_match_check_5 = True  #1119 (line in Coconut source)
            if _coconut_match_check_5:  #1119 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #1119 (line in Coconut source)
                p = _coconut_match_set_name_p  #1119 (line in Coconut source)
                run = _coconut_match_set_name_run  #1119 (line in Coconut source)

                max_size = run.options["maxSize"]  #1120 (line in Coconut source)
                size = min(  #1121 (line in Coconut source)
                    max_size,  #1122 (line in Coconut source)
                    (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1123 (line in Coconut source)
                first = run.passed == run.discarded == 0  #1125 (line in Coconut source)
                used_seed, used_size = (  #1126 (line in Coconut source)
                    run.options["replay"]  #1127 (line in Coconut source)
                    if first and run.options["replay"]  #1128 (line in Coconut source)
                    else (rng.getrandbits(64), size))  #1129 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #1131 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(  #1132 (line in Coconut source)
                    rose,  #1133 (line in Coconut source)
                    used_seed,  #1134 (line in Coconut source)
                    used_size,  #1135 (line in Coconut source)
                    run._replace(options=run.options | rose.outcome.options))  #1136 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args, _coconut_match_kwargs)  #1106 (line in Coconut source)




@_coconut_tco  #1140 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #1140 (line in Coconut source)
    outcome = rose.outcome  #1141 (line in Coconut source)
    if run.options.get("verbose"):  #1142 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[  #1143 (line in Coconut source)
            outcome.ok]  #1144 (line in Coconut source)
        _builtins.print(  #1146 (line in Coconut source)
            shown + ":" + "".join(("\n" + line for line in _shown_args(outcome))) + "\n")  #1147 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #1149 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1150 (line in Coconut source)
    if TYPE_CHECKING:  #1150 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1150 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #1150 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1150 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1150 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #1150 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1151 (line in Coconut source)
        if TYPE_CHECKING:  #1151 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1151 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #1151 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1151 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1151 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #1151 (line in Coconut source)
                passed=run.passed + 1,  #1152 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #1153 (line in Coconut source)
                tables=reduce(  #1154 (line in Coconut source)
                    lambda tables, table: tables | {table[0]: _tally(tables.get(table[0], {}), table[1])},  #1155 (line in Coconut source)
                    outcome.tables,  #1156 (line in Coconut source)
                    run.tables))  #1157 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1160 (line in Coconut source)
        if TYPE_CHECKING:  #1160 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1160 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1160 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1160 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1160 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1160 (line in Coconut source)
            if TYPE_CHECKING:  #1160 (line in Coconut source)
                assert not run.options.get("expect", True)  #1160 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1160 (line in Coconut source)
                Success(run.passed + 1, {}, f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).", run.discarded))  #1161 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #1140 (line in Coconut source)


@_coconut_tco  #1166 (line in Coconut source)
def _check(args: Args, prop: T.Any) -> Result:  #1166 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(Result,  #1167 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1172 (line in Coconut source)
        iterate(  #1168 (line in Coconut source)
            _coconut_partial(_test_once, _random.Random(args.seed), property(prop)),  #1169 (line in Coconut source)
            _Run(options=args._asdict())))), (0)))  #1170 (line in Coconut source)
        .result)  #1174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1166 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1179 (line in Coconut source)
    return ident(  #1180 (line in Coconut source)
        result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1179 (line in Coconut source)


@_coconut_tco  #1185 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1185 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1188 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1185 (line in Coconut source)


@_coconut_tco  #1192 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1192 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1195 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1192 (line in Coconut source)


@_coconut_tco  #1199 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1199 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1202 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1199 (line in Coconut source)


@_coconut_tco  #1206 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1206 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1211 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1206 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1215 (line in Coconut source)
    result = _check(args, prop)  #1216 (line in Coconut source)
    if not isSuccess(result):  #1217 (line in Coconut source)
        raise AssertionError(result.output)  #1218 (line in Coconut source)
    return ()  #1219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1215 (line in Coconut source)


@_coconut_tco  #1222 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1222 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1227 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1228 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1222 (line in Coconut source)


chooseInt = choose  #1235 (line in Coconut source)
chooseInteger = choose  #1236 (line in Coconut source)
chooseBoundedIntegral = choose  #1237 (line in Coconut source)


@_coconut_tco  #1240 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1240 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1243 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1244 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1240 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1248 (line in Coconut source)

def chooseAny(tp: TypeForm[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #1248 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1252 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1253 (line in Coconut source)
    from prelude.System.Random import random  #1253 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1248 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1257 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_A_25]:  #1257 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1262 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1257 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1266 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1266 (line in Coconut source)

@_coconut_tco  #1266 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_26], func: _coconut.typing.Callable[[_coconut_typevar_A_26], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1266 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1270 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1271 (line in Coconut source)
        return bool(m)  #1271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1271 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(  #1271 (line in Coconut source)
        lambda m: T.cast(T.Any, m).x,  #1272 (line in Coconut source)
        suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1266 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1276 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1276 (line in Coconut source)


@_coconut_tco  #1280 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1280 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1284 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1280 (line in Coconut source)


@_coconut_tco  #1288 (line in Coconut source)
def applyArbitrary3(  #1288 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1289 (line in Coconut source)
    a: T.Any,  #1290 (line in Coconut source)
    b: T.Any,  #1291 (line in Coconut source)
    c: T.Any  #1292 (line in Coconut source)
    ) -> Gen[T.Any]:  #1293 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1296 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1288 (line in Coconut source)


@_coconut_tco  #1300 (line in Coconut source)
def applyArbitrary4(  #1300 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #1301 (line in Coconut source)
    a: T.Any,  #1302 (line in Coconut source)
    b: T.Any,  #1303 (line in Coconut source)
    c: T.Any,  #1304 (line in Coconut source)
    d: T.Any  #1305 (line in Coconut source)
    ) -> Gen[T.Any]:  #1306 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1309 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1300 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1313 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_27]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_27]]:  #1313 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1317 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1313 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1321 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_28], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #1321 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1323 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1321 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1326 (line in Coconut source)

@_coconut_tco  #1326 (line in Coconut source)
def infiniteList(tp: TypeForm[_coconut_typevar_A_29]=int) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_29]]:  #1326 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1329 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1326 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1333 (line in Coconut source)

@_coconut_tco  #1333 (line in Coconut source)
def orderedList(tp: TypeForm[_coconut_typevar_A_30]=int) -> Gen[T.List[_coconut_typevar_A_30]]:  #1333 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1336 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1337 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1333 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1341 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1344 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1347 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1347 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1350 (line in Coconut source)

@_coconut_tco  #1350 (line in Coconut source)
def arbitraryBoundedEnum(tp: TypeForm[_coconut_typevar_A_31]) -> Gen[_coconut_typevar_A_31]:  #1350 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1353 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1350 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", bound='int', infer_variance=True)  #1357 (line in Coconut source)

@_coconut_tco  #1357 (line in Coconut source)
def arbitraryBoundedIntegral(tp: type[_coconut_typevar_A_32]) -> Gen[_coconut_typevar_A_32]:  #1357 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1361 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1357 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1365 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1365 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1365 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat(  #1369 (line in Coconut source)
    (fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1370 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1369 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1374 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1377 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1377 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1383 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1386 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1389 (line in Coconut source)
    return []  #1390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1386 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1393 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1393 (line in Coconut source)

@_coconut_tco  #1393 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_33], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut.typing.Iterable[_coconut_typevar_A_33]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1393 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1397 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1393 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1401 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1401 (line in Coconut source)

@_coconut_tco  #1401 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[_coconut_typevar_A_34], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_34], tp: TypeForm[_coconut_typevar_A_34], x: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #1401 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1405 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1401 (line in Coconut source)


@_coconut_tco  #1409 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1409 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1412 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1409 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1416 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1420 (line in Coconut source)
    return (  #1421 (line in Coconut source)
        (list)(  #1424 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1423 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1422 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1416 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1431 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1431 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_35, _coconut_typevar_B_4]):  #1431 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1438 (line in Coconut source)

    def __init__(  #1440 (line in Coconut source)
        self,  #1441 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1442 (line in Coconut source)
        default: T.Any,  #1443 (line in Coconut source)
        result_type: T.Any,  #1444 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None  #1445 (line in Coconut source)
        ) -> None:  #1446 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1447 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1448 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1449 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1450 (line in Coconut source)


    @classmethod  #1452 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1453 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1455 (line in Coconut source)

        return Gen(lambda n, r: Fun({}, _coconut_where_results_0.run(0, r), result_type, _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1454 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1457 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1458 (line in Coconut source)
        if key not in self._known:  #1459 (line in Coconut source)
            if self._choose is None:  #1460 (line in Coconut source)
                return self._default  #1461 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1462 (line in Coconut source)
        return self._known[key][1]  #1463 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]]:  #1465 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1466 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #1467 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1468 (line in Coconut source)
            lambda: (  #1469 (line in Coconut source)
                self._with(dict(entries), self._default)  #1470 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1471 (line in Coconut source)
            lambda: (  #1473 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1474 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1475 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1476 (line in Coconut source)
            lambda: (  #1478 (line in Coconut source)
                self._with(self._known, z)  #1479 (line in Coconut source)
                for z in shrink(self._result_type, self._default))))))  #1480 (line in Coconut source)


    def _with(  #1484 (line in Coconut source)
        self,  #1485 (line in Coconut source)
        known: T.Mapping[str, T.Any],  #1486 (line in Coconut source)
        default: T.Any) -> Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]:  #1487 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1488 (line in Coconut source)


    def __show__(self) -> str:  #1490 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(  #1491 (line in Coconut source)
            self._default  #1492 (line in Coconut source)
            ) + "}"  #1493 (line in Coconut source)


    @_coconut_tco  #1495 (line in Coconut source)
    def __repr__(self) -> str:  #1495 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1495 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1495 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1498 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1498 (line in Coconut source)


@_coconut_tco  #1502 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1502 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1506 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1502 (line in Coconut source)


@_coconut_tco  #1510 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1510 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1513 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1510 (line in Coconut source)


@_coconut_tco  #1517 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1517 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1520 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1521 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1517 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1527 (line in Coconut source)
if TYPE_CHECKING:  #1527 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_36'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #1527 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1527 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_36'):  #1527 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1527 (line in Coconut source)
        @_coconut.property  #1527 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_36':  #1527 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1527 (line in Coconut source)
else:  #1527 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_36')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #1527 (line in Coconut source)
        __slots__ = ()  #1527 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #1527 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1530 (line in Coconut source)

    __slots__ = ()  #1527 (line in Coconut source)
    _coconut_is_data = True  #1527 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1527 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1527 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1527 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1527 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1527 (line in Coconut source)
    def __eq__(self, other):  #1527 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1527 (line in Coconut source)
    def __hash__(self):  #1527 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1527 (line in Coconut source)
    if not TYPE_CHECKING:  #1527 (line in Coconut source)
        getNegative: _coconut_typevar_A_36  #1527 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1527 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1527 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1527 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1527 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1527 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1527 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1527 (line in Coconut source)

    @classmethod  #1532 (line in Coconut source)
    @_coconut_tco  #1533 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1533 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1534 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1536 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, T.cast(T.Any, self.getNegative)) if y < 0)  #1537 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1537 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #1540 (line in Coconut source)
if TYPE_CHECKING:  #1540 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_37'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_37]):  #1540 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1540 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_37'):  #1540 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1540 (line in Coconut source)
        @_coconut.property  #1540 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_37':  #1540 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1540 (line in Coconut source)
else:  #1540 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_37')]), _coconut.typing.Generic[_coconut_typevar_A_37]):  #1540 (line in Coconut source)
        __slots__ = ()  #1540 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_37], _coconut.typing.Generic[_coconut_typevar_A_37]):  #1540 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1543 (line in Coconut source)

    __slots__ = ()  #1540 (line in Coconut source)
    _coconut_is_data = True  #1540 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1540 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1540 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1540 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1540 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1540 (line in Coconut source)
    def __eq__(self, other):  #1540 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1540 (line in Coconut source)
    def __hash__(self):  #1540 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1540 (line in Coconut source)
    if not TYPE_CHECKING:  #1540 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_37  #1540 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1540 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1540 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1540 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1540 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1540 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1540 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1540 (line in Coconut source)

    @classmethod  #1545 (line in Coconut source)
    @_coconut_tco  #1546 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1546 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1547 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1549 (line in Coconut source)
        return (NonPositive(y)  #1551 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonPositive))  #1552 (line in Coconut source)
            if y <= 0)  #1553 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1550 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #1557 (line in Coconut source)
if TYPE_CHECKING:  #1557 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_38'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_38]):  #1557 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1557 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_38'):  #1557 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1557 (line in Coconut source)
        @_coconut.property  #1557 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_38':  #1557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1557 (line in Coconut source)
else:  #1557 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_38')]), _coconut.typing.Generic[_coconut_typevar_A_38]):  #1557 (line in Coconut source)
        __slots__ = ()  #1557 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_38], _coconut.typing.Generic[_coconut_typevar_A_38]):  #1557 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1561 (line in Coconut source)

    __slots__ = ()  #1557 (line in Coconut source)
    _coconut_is_data = True  #1557 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1557 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1557 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1557 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1557 (line in Coconut source)
    def __eq__(self, other):  #1557 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1557 (line in Coconut source)
    def __hash__(self):  #1557 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1557 (line in Coconut source)
    if not TYPE_CHECKING:  #1557 (line in Coconut source)
        getBlind: _coconut_typevar_A_38  #1557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1557 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1557 (line in Coconut source)

    @classmethod  #1563 (line in Coconut source)
    @_coconut_tco  #1564 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1564 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1564 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1566 (line in Coconut source)
        return []  #1566 (line in Coconut source)


    def __show__(self) -> str:  #1568 (line in Coconut source)
        return "(*)"  #1568 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1568 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #1571 (line in Coconut source)
if TYPE_CHECKING:  #1571 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_39'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_39]):  #1571 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1571 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_39'):  #1571 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1571 (line in Coconut source)
        @_coconut.property  #1571 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_39':  #1571 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1571 (line in Coconut source)
else:  #1571 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_39')]), _coconut.typing.Generic[_coconut_typevar_A_39]):  #1571 (line in Coconut source)
        __slots__ = ()  #1571 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_39], _coconut.typing.Generic[_coconut_typevar_A_39]):  #1571 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1575 (line in Coconut source)

    __slots__ = ()  #1571 (line in Coconut source)
    _coconut_is_data = True  #1571 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1571 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1571 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1571 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1571 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1571 (line in Coconut source)
    def __eq__(self, other):  #1571 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1571 (line in Coconut source)
    def __hash__(self):  #1571 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1571 (line in Coconut source)
    if not TYPE_CHECKING:  #1571 (line in Coconut source)
        getFixed: _coconut_typevar_A_39  #1571 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1571 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1571 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1571 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1571 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1571 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1571 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1571 (line in Coconut source)

    @classmethod  #1577 (line in Coconut source)
    @_coconut_tco  #1578 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1578 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1578 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1580 (line in Coconut source)
        return []  #1580 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1580 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #1583 (line in Coconut source)
if TYPE_CHECKING:  #1583 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_40]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_40]):  #1583 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1583 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_40]'):  #1583 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1583 (line in Coconut source)
        @_coconut.property  #1583 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_40]':  #1583 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1583 (line in Coconut source)
else:  #1583 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_40]')]), _coconut.typing.Generic[_coconut_typevar_A_40]):  #1583 (line in Coconut source)
        __slots__ = ()  #1583 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_40], _coconut.typing.Generic[_coconut_typevar_A_40]):  #1583 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1586 (line in Coconut source)

    __slots__ = ()  #1583 (line in Coconut source)
    _coconut_is_data = True  #1583 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1583 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1583 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1583 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1583 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1583 (line in Coconut source)
    def __eq__(self, other):  #1583 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1583 (line in Coconut source)
    def __hash__(self):  #1583 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1583 (line in Coconut source)
    if not TYPE_CHECKING:  #1583 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_40]  #1583 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1583 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1583 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1583 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1583 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1583 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1583 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1583 (line in Coconut source)

    @classmethod  #1588 (line in Coconut source)
    @_coconut_tco  #1589 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1589 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1589 (line in Coconut source)
            OrderedList,  #1590 (line in Coconut source)
            orderedList(tp))  #1589 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1593 (line in Coconut source)
        return (OrderedList(ys)  #1595 (line in Coconut source)
            for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered)  #1596 (line in Coconut source)
            if ys == sorted(ys))  #1597 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1594 (line in Coconut source)

SortedList = OrderedList  #1601 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #1604 (line in Coconut source)
if TYPE_CHECKING:  #1604 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_41'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_41]):  #1604 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1604 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_41'):  #1604 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1604 (line in Coconut source)
        @_coconut.property  #1604 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_41':  #1604 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1604 (line in Coconut source)
else:  #1604 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_41')]), _coconut.typing.Generic[_coconut_typevar_A_41]):  #1604 (line in Coconut source)
        __slots__ = ()  #1604 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_41], _coconut.typing.Generic[_coconut_typevar_A_41]):  #1604 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1608 (line in Coconut source)

    __slots__ = ()  #1604 (line in Coconut source)
    _coconut_is_data = True  #1604 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1604 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1604 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1604 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1604 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1604 (line in Coconut source)
    def __eq__(self, other):  #1604 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1604 (line in Coconut source)
    def __hash__(self):  #1604 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1604 (line in Coconut source)
    if not TYPE_CHECKING:  #1604 (line in Coconut source)
        getLarge: _coconut_typevar_A_41  #1604 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1604 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1604 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1604 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1604 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1604 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1604 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1604 (line in Coconut source)

    @classmethod  #1610 (line in Coconut source)
    @_coconut_tco  #1611 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1611 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1611 (line in Coconut source)
            Large,  #1612 (line in Coconut source)
            choose((-(2**63), 2**63 - 1)))  #1611 (line in Coconut source)


    @_coconut_tco  #1615 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1615 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1616 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1615 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #1620 (line in Coconut source)
if TYPE_CHECKING:  #1620 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_42'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_42]):  #1620 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1620 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_42'):  #1620 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1620 (line in Coconut source)
        @_coconut.property  #1620 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_42':  #1620 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1620 (line in Coconut source)
else:  #1620 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_42')]), _coconut.typing.Generic[_coconut_typevar_A_42]):  #1620 (line in Coconut source)
        __slots__ = ()  #1620 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_42], _coconut.typing.Generic[_coconut_typevar_A_42]):  #1620 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1624 (line in Coconut source)

    __slots__ = ()  #1620 (line in Coconut source)
    _coconut_is_data = True  #1620 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1620 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1620 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1620 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1620 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1620 (line in Coconut source)
    def __eq__(self, other):  #1620 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1620 (line in Coconut source)
    def __hash__(self):  #1620 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1620 (line in Coconut source)
    if not TYPE_CHECKING:  #1620 (line in Coconut source)
        getSmall: _coconut_typevar_A_42  #1620 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1620 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1620 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1620 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1620 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1620 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1620 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1620 (line in Coconut source)

    @classmethod  #1626 (line in Coconut source)
    @_coconut_tco  #1627 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1627 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1627 (line in Coconut source)


    @_coconut_tco  #1629 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1629 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1630 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1629 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #1634 (line in Coconut source)
if TYPE_CHECKING:  #1634 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_43'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_43]):  #1634 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1634 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_43'):  #1634 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1634 (line in Coconut source)
        @_coconut.property  #1634 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_43':  #1634 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1634 (line in Coconut source)
else:  #1634 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_43')]), _coconut.typing.Generic[_coconut_typevar_A_43]):  #1634 (line in Coconut source)
        __slots__ = ()  #1634 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_43], _coconut.typing.Generic[_coconut_typevar_A_43]):  #1634 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1638 (line in Coconut source)

    __slots__ = ()  #1634 (line in Coconut source)
    _coconut_is_data = True  #1634 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1634 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1634 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1634 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1634 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1634 (line in Coconut source)
    def __eq__(self, other):  #1634 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1634 (line in Coconut source)
    def __hash__(self):  #1634 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1634 (line in Coconut source)
    if not TYPE_CHECKING:  #1634 (line in Coconut source)
        getShrink2: _coconut_typevar_A_43  #1634 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1634 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1634 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1634 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1634 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1634 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1634 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1634 (line in Coconut source)

    @classmethod  #1640 (line in Coconut source)
    @_coconut_tco  #1641 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1641 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1641 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1643 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1644 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1644 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #1647 (line in Coconut source)
if TYPE_CHECKING:  #1647 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_44]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #1647 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1647 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_44]', shown: 'int'):  #1647 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1647 (line in Coconut source)
        @_coconut.property  #1647 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_44]':  #1647 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1647 (line in Coconut source)
        @_coconut.property  #1647 (line in Coconut source)
        def shown(self) -> 'int':  #1647 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1647 (line in Coconut source)
else:  #1647 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_44]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #1647 (line in Coconut source)
        __slots__ = ()  #1647 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #1647 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1651 (line in Coconut source)

    __slots__ = ()  #1647 (line in Coconut source)
    _coconut_is_data = True  #1647 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1647 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1647 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1647 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1647 (line in Coconut source)
    def __eq__(self, other):  #1647 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1647 (line in Coconut source)
    def __hash__(self):  #1647 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1647 (line in Coconut source)
    if not TYPE_CHECKING:  #1647 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44]  #1647 (line in Coconut source)
        shown: int  #1647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1647 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1647 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44], shown: int=10):  #1647 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1647 (line in Coconut source)
    if not TYPE_CHECKING:  #1647 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1647 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1647 (line in Coconut source)

    @classmethod  #1653 (line in Coconut source)
    @_coconut_tco  #1654 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1654 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1654 (line in Coconut source)
            InfiniteList,  #1655 (line in Coconut source)
            infiniteList(tp))  #1654 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1658 (line in Coconut source)
        return []  #1658 (line in Coconut source)


    def __show__(self) -> str:  #1660 (line in Coconut source)
        return (show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ...")  #1661 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1660 (line in Coconut source)

class ASCIIString(_coconut.typing.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1665 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1668 (line in Coconut source)

    __slots__ = ()  #1665 (line in Coconut source)
    _coconut_is_data = True  #1665 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1665 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1665 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1665 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1665 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1665 (line in Coconut source)
    def __eq__(self, other):  #1665 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1665 (line in Coconut source)
    def __hash__(self):  #1665 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1665 (line in Coconut source)
    if not TYPE_CHECKING:  #1665 (line in Coconut source)
        getASCIIString: str  #1665 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1665 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1665 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1665 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1665 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1665 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1665 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1665 (line in Coconut source)

    @classmethod  #1670 (line in Coconut source)
    @_coconut_tco  #1671 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1671 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1671 (line in Coconut source)
            _coconut_base_compose("".join, (ASCIIString, 0, False)),  #1672 (line in Coconut source)
            listOf(arbitraryASCIIChar))  #1671 (line in Coconut source)


    @_coconut_tco  #1675 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1675 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1676 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1675 (line in Coconut source)

class UnicodeString(_coconut.typing.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1680 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1683 (line in Coconut source)

    __slots__ = ()  #1680 (line in Coconut source)
    _coconut_is_data = True  #1680 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1680 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1680 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1680 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1680 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1680 (line in Coconut source)
    def __eq__(self, other):  #1680 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1680 (line in Coconut source)
    def __hash__(self):  #1680 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1680 (line in Coconut source)
    if not TYPE_CHECKING:  #1680 (line in Coconut source)
        getUnicodeString: str  #1680 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1680 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1680 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1680 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1680 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1680 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1680 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1680 (line in Coconut source)

    @classmethod  #1685 (line in Coconut source)
    @_coconut_tco  #1686 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1686 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1686 (line in Coconut source)
            _coconut_base_compose("".join, (UnicodeString, 0, False)),  #1687 (line in Coconut source)
            listOf(arbitraryUnicodeChar))  #1686 (line in Coconut source)


    @_coconut_tco  #1690 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1690 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1691 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1690 (line in Coconut source)

class PrintableString(_coconut.typing.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1695 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1698 (line in Coconut source)

    __slots__ = ()  #1695 (line in Coconut source)
    _coconut_is_data = True  #1695 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1695 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1695 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1695 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1695 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1695 (line in Coconut source)
    def __eq__(self, other):  #1695 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1695 (line in Coconut source)
    def __hash__(self):  #1695 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1695 (line in Coconut source)
    if not TYPE_CHECKING:  #1695 (line in Coconut source)
        getPrintableString: str  #1695 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1695 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1695 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1695 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1695 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1695 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1695 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1695 (line in Coconut source)

    @classmethod  #1700 (line in Coconut source)
    @_coconut_tco  #1701 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1701 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1701 (line in Coconut source)
            _coconut_base_compose("".join, (PrintableString, 0, False)),  #1702 (line in Coconut source)
            listOf(arbitraryPrintableChar))  #1701 (line in Coconut source)


    @_coconut_tco  #1705 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[PrintableString]:  #1705 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1705 (line in Coconut source)
            PrintableString,  #1706 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1705 (line in Coconut source)


# More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1705 (line in Coconut source)

def discard() -> T.NoReturn:  #1713 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1717 (line in Coconut source)
    raise Discard()  #1718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1713 (line in Coconut source)


@_coconut_tco  #1721 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1721 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1724 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1721 (line in Coconut source)


@_coconut_tco  #1728 (line in Coconut source)
def forAllShrinkBlind(  #1728 (line in Coconut source)
    gen: Gen,  #1729 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #1730 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #1731 (line in Coconut source)
    ) -> Property:  #1732 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1736 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1737 (line in Coconut source)
        lambda o: o._replace(args=o.args[1:]),  #1738 (line in Coconut source)
        forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1728 (line in Coconut source)


@_coconut_tco  #1743 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1743 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1746 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1743 (line in Coconut source)


@_coconut_tco  #1750 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1750 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1754 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1750 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1758 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1763 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1764 (line in Coconut source)
    return Property(  #1765 (line in Coconut source)
        lambda n, r: _call_rose(  #1766 (line in Coconut source)
            lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1758 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1772 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1776 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1772 (line in Coconut source)


idempotentIOProperty = ioProperty  #1780 (line in Coconut source)


@_coconut_tco  #1783 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1783 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1787 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1783 (line in Coconut source)


withNumTests = withMaxSuccess  #1791 (line in Coconut source)


@_coconut_tco  #1794 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1794 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1797 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1794 (line in Coconut source)


@_coconut_tco  #1801 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1801 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1804 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1801 (line in Coconut source)


@_coconut_tco  #1808 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1808 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1811 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1808 (line in Coconut source)


@_coconut_tco  #1815 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1815 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1819 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1815 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1823 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1826 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1823 (line in Coconut source)


@_coconut_tco  #1830 (line in Coconut source)
def _within(  #1830 (line in Coconut source)
    microseconds: int,  #1831 (line in Coconut source)
    prop: T.Any,  #1832 (line in Coconut source)
    late: _Rose,  #1833 (line in Coconut source)
    n: int,  #1834 (line in Coconut source)
    r: _random.Random  #1835 (line in Coconut source)
    ) -> _Rose:  #1836 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(  #1837 (line in Coconut source)
        late, ident,  #1838 (line in Coconut source)
        unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1830 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1842 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1847 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1848 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1842 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1853 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1857 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1853 (line in Coconut source)


@_coconut_tco  #1861 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1861 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1865 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1861 (line in Coconut source)


@_coconut_tco  #1869 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1869 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1873 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1869 (line in Coconut source)


@_coconut_tco  #1877 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1877 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1881 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1877 (line in Coconut source)


@_coconut_tco  #1885 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1885 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1886 (line in Coconut source)
        lambda o: o._replace(  #1887 (line in Coconut source)
            options=o.options | {"cover": o.options.get("cover", {}) | wanted}),  #1888 (line in Coconut source)
        prop)  #1890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1885 (line in Coconut source)


@_coconut_tco  #1894 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1894 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1899 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1894 (line in Coconut source)


@_coconut_tco  #1903 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1903 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1907 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1903 (line in Coconut source)


@_coconut_tco  #1911 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1911 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1914 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1911 (line in Coconut source)


@_coconut_tco  #1918 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1918 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1923 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1918 (line in Coconut source)


@_coconut_tco  #1927 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1927 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1931 (line in Coconut source)
    if x != y:  #1932 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #1932 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " == " + show(y), False)  #1932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1927 (line in Coconut source)


@_coconut_tco  #1935 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1935 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1938 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1935 (line in Coconut source)


@_coconut_tco  #1942 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1942 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1945 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1942 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1949 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1953 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1949 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #1961 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #1962 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #1963 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #1964 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #1970 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1970 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1973 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #1974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #1970 (line in Coconut source)


@_coconut_tco  #1977 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #1977 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #1980 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #1981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #1977 (line in Coconut source)


@_coconut_tco  #1984 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1984 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1987 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #1988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #1984 (line in Coconut source)


@_coconut_tco  #1991 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #1991 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #1995 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #1996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #1991 (line in Coconut source)


if TYPE_CHECKING:  #1999 (line in Coconut source)
    @_coconut_tco  #1999 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #1999 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1999 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #2005 (line in Coconut source)
            _coconut_case_result_0 = result  #2005 (line in Coconut source)
            return quickCheckWith(  #2005 (line in Coconut source)
                stdArgs._replace(replay=(_coconut_case_result_0.usedSeed, _coconut_case_result_0.usedSize)), once(prop))  #2006 (line in Coconut source)
        return quickCheck(prop)  #2008 (line in Coconut source)


else:  #1999 (line in Coconut source)
    @_coconut_tco  #1999 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #2003 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1999 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #1999 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #1999 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1999 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1999 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1999 (line in Coconut source)
        if not _coconut_match_check_6:  #2005 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #2005 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2005 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #2005 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2005 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, Failure):  #2005 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_52  #2005 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_53  #2005 (line in Coconut source)
                    if not _coconut_match_kwargs:  #2005 (line in Coconut source)
                        _coconut_match_check_6 = True  #2005 (line in Coconut source)
            if _coconut_match_check_6:  #2005 (line in Coconut source)
                result = _coconut_match_set_name_result  #2005 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2005 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #2005 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #2006 (line in Coconut source)

        if not _coconut_match_check_6:  #2008 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #2008 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2008 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2008 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_54  #2008 (line in Coconut source)
                if not _coconut_match_kwargs:  #2008 (line in Coconut source)
                    _coconut_match_check_6 = True  #2008 (line in Coconut source)
            if _coconut_match_check_6:  #2008 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2008 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #2008 (line in Coconut source)



        if _coconut_match_check_6 is False:  #1999 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck:', _coconut_match_args, _coconut_match_kwargs)  #1999 (line in Coconut source)




@_coconut_tco  #2011 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #2011 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #2014 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2015 (line in Coconut source)
        lambda: ident((),  #2016 (line in Coconut source)
            side_effect=lambda _: [  #2018 (line in Coconut source)
                _builtins.print(line)  #2019 (line in Coconut source)
                for line in _labelled_examples(args, property(prop))]))  #2020 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #2011 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #2026 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #2032 (line in Coconut source)
    _coconut_where_roses_2 = [  #2033 (line in Coconut source)
        prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1)  #2034 (line in Coconut source)
        for i in range(args.maxSuccess)]  #2035 (line in Coconut source)
    _coconut_where_examples_0 = {  #2037 (line in Coconut source)
        name: rose  #2038 (line in Coconut source)
        for rose in reversed(_coconut_where_roses_2)  #2039 (line in Coconut source)
        if rose.outcome.ok  #2040 (line in Coconut source)
        for name in rose.outcome.labels}  #2041 (line in Coconut source)


    return [  #2027 (line in Coconut source)
        f"*** Found example of {name}" + "".join(("\n" + line for line in _shown_args(smallest.outcome))) + "\n"  #2028 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #2029 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #2030 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #2026 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #2045 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #2046 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #2047 (line in Coconut source)
        return next(  #2048 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #2049 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #2048 (line in Coconut source)


    return ((list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1]  #2047 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #2045 (line in Coconut source)


@_coconut_tco  #2053 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #2053 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #2057 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #2058 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #2053 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #2061 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #2066 (line in Coconut source)
    return [  #2067 (line in Coconut source)
        (name, property(x)) for name,  #2068 (line in Coconut source)
        x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #2069 (line in Coconut source)
        if name.startswith("prop_")]  #2070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #2061 (line in Coconut source)


@_coconut_tco  #2074 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2074 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #2079 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2080 (line in Coconut source)
        lambda: _builtins.all(  #2081 (line in Coconut source)
            [_check_named(args, name, prop) for name, prop in allProperties(module)]))  #2082 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #2074 (line in Coconut source)


@_coconut_tco  #2087 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #2087 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #2088 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #2089 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #2087 (line in Coconut source)


@_coconut_tco  #2092 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2092 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #2095 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2096 (line in Coconut source)
        lambda: _builtins.all([  #2097 (line in Coconut source)
                _check_named(args, name, verbose(prop))  #2099 (line in Coconut source)
                for name, prop in allProperties(module)]))  #2100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #2092 (line in Coconut source)


__all__ = [  #2106 (line in Coconut source)
    "Gen",  #2107 (line in Coconut source)
    "asGen",  #2108 (line in Coconut source)
    "choose",  #2109 (line in Coconut source)
    "elements",  #2110 (line in Coconut source)
    "oneof",  #2111 (line in Coconut source)
    "frequency",  #2112 (line in Coconut source)
    "sized",  #2113 (line in Coconut source)
    "getSize",  #2114 (line in Coconut source)
    "resize",  #2115 (line in Coconut source)
    "scale",  #2116 (line in Coconut source)
    "vectorOf",  #2117 (line in Coconut source)
    "listOf",  #2118 (line in Coconut source)
    "listOf1",  #2119 (line in Coconut source)
    "suchThat",  #2120 (line in Coconut source)
    "suchThatMaybe",  #2121 (line in Coconut source)
    "sublistOf",  #2122 (line in Coconut source)
    "shuffle",  #2123 (line in Coconut source)
    "generate",  #2124 (line in Coconut source)
    "sample_",  #2125 (line in Coconut source)
    "sample",  #2126 (line in Coconut source)
    "arbitrary",  #2127 (line in Coconut source)
    "vector",  #2128 (line in Coconut source)
    "shrinkIntegral",  #2129 (line in Coconut source)
    "shrinkList",  #2130 (line in Coconut source)
    "shrink",  #2131 (line in Coconut source)
    "Positive",  #2132 (line in Coconut source)
    "NonNegative",  #2133 (line in Coconut source)
    "NonZero",  #2134 (line in Coconut source)
    "NonEmptyList",  #2135 (line in Coconut source)
    "Property",  #2136 (line in Coconut source)
    "property",  #2137 (line in Coconut source)
    "forAllShrinkShow",  #2138 (line in Coconut source)
    "forAllShrink",  #2139 (line in Coconut source)
    "forAll",  #2140 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #2141 (line in Coconut source)
    "counterexample",  #2144 (line in Coconut source)
    "label",  #2145 (line in Coconut source)
    "collect",  #2146 (line in Coconut source)
    "classify",  #2147 (line in Coconut source)
    "noShrinking",  #2148 (line in Coconut source)
    "withMaxSuccess",  #2149 (line in Coconut source)
    "once",  #2150 (line in Coconut source)
    "conjoin",  #2151 (line in Coconut source)
    "disjoin",  #2152 (line in Coconut source)
    "Args",  #2153 (line in Coconut source)
    "stdArgs",  #2154 (line in Coconut source)
    "Result",  #2155 (line in Coconut source)
    "Success",  #2156 (line in Coconut source)
    "GaveUp",  #2157 (line in Coconut source)
    "Failure",  #2158 (line in Coconut source)
    "isSuccess",  #2159 (line in Coconut source)
    "quickCheckWithResult",  #2160 (line in Coconut source)
    "quickCheckResult",  #2161 (line in Coconut source)
    "quickCheckWith",  #2162 (line in Coconut source)
    "quickCheck",  #2163 (line in Coconut source)
    "assertProperty",  #2164 (line in Coconut source)
    "chooseInt",  #2165 (line in Coconut source)
    "chooseInteger",  #2166 (line in Coconut source)
    "chooseEnum",  #2167 (line in Coconut source)
    "chooseBoundedIntegral",  #2168 (line in Coconut source)
    "chooseAny",  #2169 (line in Coconut source)
    "growingElements",  #2170 (line in Coconut source)
    "suchThatMap",  #2171 (line in Coconut source)
    "applyArbitrary2",  #2172 (line in Coconut source)
    "applyArbitrary3",  #2173 (line in Coconut source)
    "applyArbitrary4",  #2174 (line in Coconut source)
    "infiniteListOf",  #2175 (line in Coconut source)
    "infiniteList",  #2176 (line in Coconut source)
    "orderedList",  #2177 (line in Coconut source)
    "arbitrarySizedIntegral",  #2178 (line in Coconut source)
    "arbitrarySizedNatural",  #2179 (line in Coconut source)
    "arbitrarySizedFractional",  #2180 (line in Coconut source)
    "arbitraryBoundedEnum",  #2181 (line in Coconut source)
    "arbitraryBoundedIntegral",  #2182 (line in Coconut source)
    "arbitraryUnicodeChar",  #2183 (line in Coconut source)
    "arbitraryASCIIChar",  #2184 (line in Coconut source)
    "arbitraryPrintableChar",  #2185 (line in Coconut source)
    "genericShrink",  #2186 (line in Coconut source)
    "shrinkNothing",  #2187 (line in Coconut source)
    "shrinkMap",  #2188 (line in Coconut source)
    "shrinkMapBy",  #2189 (line in Coconut source)
    "shrinkRealFrac",  #2190 (line in Coconut source)
    "shrinkBoundedEnum",  #2191 (line in Coconut source)
    "Fun",  #2192 (line in Coconut source)
    "applyFun",  #2193 (line in Coconut source)
    "applyFun2",  #2194 (line in Coconut source)
    "applyFun3",  #2195 (line in Coconut source)
    "Negative",  #2196 (line in Coconut source)
    "NonPositive",  #2197 (line in Coconut source)
    "Blind",  #2198 (line in Coconut source)
    "Fixed",  #2199 (line in Coconut source)
    "OrderedList",  #2200 (line in Coconut source)
    "SortedList",  #2201 (line in Coconut source)
    "Large",  #2202 (line in Coconut source)
    "Small",  #2203 (line in Coconut source)
    "Shrink2",  #2204 (line in Coconut source)
    "InfiniteList",  #2205 (line in Coconut source)
    "ASCIIString",  #2206 (line in Coconut source)
    "UnicodeString",  #2207 (line in Coconut source)
    "PrintableString",  #2208 (line in Coconut source)
    "Discard",  #2209 (line in Coconut source)
    "discard",  #2210 (line in Coconut source)
    "forAllShow",  #2211 (line in Coconut source)
    "forAllBlind",  #2212 (line in Coconut source)
    "forAllShrinkBlind",  #2213 (line in Coconut source)
    "shrinking",  #2214 (line in Coconut source)
    "total",  #2215 (line in Coconut source)
    "ioProperty",  #2216 (line in Coconut source)
    "idempotentIOProperty",  #2217 (line in Coconut source)
    "verbose",  #2218 (line in Coconut source)
    "withNumTests",  #2219 (line in Coconut source)
    "withDiscardRatio",  #2220 (line in Coconut source)
    "withMaxSize",  #2221 (line in Coconut source)
    "withMaxShrinks",  #2222 (line in Coconut source)
    "within",  #2223 (line in Coconut source)
    "discardAfter",  #2224 (line in Coconut source)
    "again",  #2225 (line in Coconut source)
    "mapSize",  #2226 (line in Coconut source)
    "whenFail",  #2227 (line in Coconut source)
    "expectFailure",  #2228 (line in Coconut source)
    "tabulate",  #2229 (line in Coconut source)
    "cover",  #2230 (line in Coconut source)
    "coverTable",  #2231 (line in Coconut source)
    "Confidence",  #2232 (line in Coconut source)
    "stdConfidence",  #2233 (line in Coconut source)
    "checkCoverage",  #2234 (line in Coconut source)
    "checkCoverageWith",  #2235 (line in Coconut source)
    "notEqual",  #2236 (line in Coconut source)
    "bothProperties",  #2237 (line in Coconut source)
    "eitherProperty",  #2238 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #2239 (line in Coconut source)
    "NoExpectedFailure",  #2244 (line in Coconut source)
    "recheck",  #2245 (line in Coconut source)
    "verboseCheck",  #2246 (line in Coconut source)
    "verboseCheckWith",  #2247 (line in Coconut source)
    "verboseCheckResult",  #2248 (line in Coconut source)
    "verboseCheckWithResult",  #2249 (line in Coconut source)
    "labelledExamples",  #2250 (line in Coconut source)
    "labelledExamplesWith",  #2251 (line in Coconut source)
    "quickCheckAll",  #2252 (line in Coconut source)
    "verboseCheckAll",  #2253 (line in Coconut source)
    "allProperties"]  #2254 (line in Coconut source)
