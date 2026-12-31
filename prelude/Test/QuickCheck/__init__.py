#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ac04ab1

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)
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
    class _coconut_data_fields_Gen(_coconut.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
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

@_coconut_tco  #71 (line in Coconut source)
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
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #85 (line in Coconut source)


    return Gen(  #80 (line in Coconut source)
        lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if  #81 (line in Coconut source)
        (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #75 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #91 (line in Coconut source)
    return Gen(lambda _, r: r.choice(xs))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #88 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #95 (line in Coconut source)

def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #95 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #98 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choice(gens)).run(n, r))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #95 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #102 (line in Coconut source)

def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #102 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #106 (line in Coconut source)
    return Gen(  #107 (line in Coconut source)
        lambda n, r: asGen(  #108 (line in Coconut source)
            r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]  #109 (line in Coconut source)
        ).run(n, r))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #102 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #114 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #114 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #117 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #118 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #114 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #125 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #125 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #128 (line in Coconut source)
    return Gen(lambda _, r: asGen(g).run(n, r))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #125 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #132 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #132 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #135 (line in Coconut source)
    return Gen(lambda n, r: asGen(g).run(func(n), r))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #132 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #139 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #139 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #142 (line in Coconut source)
    return Gen(lambda n, r: [asGen(g).run(n, r) for _ in range(k)])  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #139 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #146 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #146 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #150 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #146 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #154 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #154 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #158 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #154 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #162 (line in Coconut source)
    return ((next)(  #166 (line in Coconut source)
        (filter)(pred,  #165 (line in Coconut source)
        (fmap)(lambda k: asGen(g).run(k, r),  #164 (line in Coconut source)
        iterate(lambda k: k + 1, n)))))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #162 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #170 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #170 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #174 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #170 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #178 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #178 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #182 (line in Coconut source)
    return Gen(lambda n, r: find(pred, map(lambda k: asGen(g).run(k, r), range(n, 2 * n + 20))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #178 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #186 (line in Coconut source)

def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #186 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #189 (line in Coconut source)
    return Gen(lambda _, r: [x for x in xs if r.random() < 0.5])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #186 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #193 (line in Coconut source)

def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #193 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #196 (line in Coconut source)
    return Gen(lambda _, r: r.sample(list(xs), len(xs)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #193 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def generate(g: Gen[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #200 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #200 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def sample_(g: Gen[_coconut_typevar_A_16]) -> IO[T.List[_coconut_typevar_A_16]]:  #208 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #208 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #216 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #216 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def sample(g: Gen[T.Any]) -> IO[Unit]:  #220 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #225 (line in Coconut source)
        lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]),  #226 (line in Coconut source)
        sample_(g))  #225 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #220 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #236 (line in Coconut source)
    if r.random() < 0.9:  #237 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #237 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #236 (line in Coconut source)


def _mentions(tp: T.Any, owner: T.Any) -> bool:  #240 (line in Coconut source)
    """Whether a field of type tp can hold an owner, however far inside."""  #241 (line in Coconut source)
    return owner in _types_inside(tp)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #240 (line in Coconut source)


@memoize(1024)  #245 (line in Coconut source)
@_coconut_tco  #246 (line in Coconut source)
def _types_inside(tp: T.Any) -> frozenset[T.Any]:  #246 (line in Coconut source)
    return _coconut_tail_call_of(_types_within)([tp,], frozenset())  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_inside)  #245 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def _types_within(tps: _coconut.typing.Sequence[T.Any], known: frozenset[T.Any]) -> frozenset[T.Any]:  #249 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #249 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((tps,)))  #252 (line in Coconut source)
        if _coconut.isinstance(tps, _coconut.abc.Sequence) and not _coconut.isinstance(tps, (_coconut.str, _coconut.bytes)) and _coconut.len(tps) == 0:  #252 (line in Coconut source)
            return known  #252 (line in Coconut source)
        parts = [type_parts(tp) for tp in tps if not (isinstance)(tp, list)]  #254 (line in Coconut source)
        new = frozenset((origin for origin, _ in parts)) - known  #255 (line in Coconut source)
        return _types_within([  #256 (line in Coconut source)
                *(arg for _, args in parts for arg in args), *(  #258 (line in Coconut source)
                    field  #260 (line in Coconut source)
                    for origin, args in dict(parts).items()  #261 (line in Coconut source)
                    # (one that makes its own values has to see to their size too)
                    if origin in new and (isinstance)(origin, type) and not (defines)(origin, "__arbitrary__")  #263 (line in Coconut source)
                    for con in (  #264 (line in Coconut source)
                        (origin,)  #265 (line in Coconut source)
                        if (hasattr)(origin, "_fields")  #266 (line in Coconut source)
                        else _union_variants(origin))  #267 (line in Coconut source)
                    for field in field_types(con, args, origin).values())],  #269 (line in Coconut source)
            known | new)  #272 (line in Coconut source)


else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('0 tps, known', {"tps": '_coconut.typing.Sequence[T.Any]', "known": 'frozenset[T.Any]', "return": 'frozenset[T.Any]'})  #249 (line in Coconut source)
    def _types_within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #249 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
        if not _coconut_match_check_0:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #252 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #252 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_1  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_0 = True  #252 (line in Coconut source)
            if _coconut_match_check_0:  #252 (line in Coconut source)
                known = _coconut_match_set_name_known  #252 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #252 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], known)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #252 (line in Coconut source)

                return known  #252 (line in Coconut source)

        if not _coconut_match_check_0:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tps")  #253 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #253 (line in Coconut source)
                _coconut_match_set_name_tps = _coconut_match_temp_2  #253 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_3  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #253 (line in Coconut source)
                known = _coconut_match_set_name_known  #253 (line in Coconut source)

                parts = [type_parts(tp) for tp in tps if not (isinstance)(tp, list)]  #254 (line in Coconut source)
                new = frozenset((origin for origin, _ in parts)) - known  #255 (line in Coconut source)
                return _coconut_tail_call_of(_types_within)([  #256 (line in Coconut source)
                        *(arg for _, args in parts for arg in args), *(  #258 (line in Coconut source)
                            field  #260 (line in Coconut source)
                            for origin, args in dict(parts).items()  #261 (line in Coconut source)
                            if origin in new and (isinstance)(origin, type) and not (defines)(origin, "__arbitrary__")  #263 (line in Coconut source)
                            for con in (  #264 (line in Coconut source)
                                (origin,)  #265 (line in Coconut source)
                                if (hasattr)(origin, "_fields")  #266 (line in Coconut source)
                                else _union_variants(origin))  #267 (line in Coconut source)
                            for field in field_types(con, args, origin).values())],  #269 (line in Coconut source)
                    known | new)  #272 (line in Coconut source)



        if _coconut_match_check_0 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _types_within', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #276 (line in Coconut source)
    """A cls, which is owner or a variant of it, with smaller sizes for the fields that are (or contain) owners."""  #277 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #279 (line in Coconut source)
    _coconut_where_field_0 = lambda tp: _arbitrary_inside(  #280 (line in Coconut source)
        *type_parts(tp), tp  #281 (line in Coconut source)
        ) if (_mentions)(tp, owner) else arbitrary(tp)  #282 (line in Coconut source)


    return Gen(lambda n, r: cls(*(_coconut_where_field_0(tp).run(n, r) for tp in _coconut_where_types_0)))  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #276 (line in Coconut source)


if TYPE_CHECKING:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def _arbitrary_inside(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #285 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #285 (line in Coconut source)

        _coconut_case_item_0 = origin  #291 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #291 (line in Coconut source)
        _coconut_case_item_1 = args  #291 (line in Coconut source)
        if _coconut.bool():  #291 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #291 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #291 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #291 (line in Coconut source)
            _coconut_case_elem_tp_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #291 (line in Coconut source)
            return _sharing(_coconut_case_elem_tp_0, tuple)  #291 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #292 (line in Coconut source)
        _coconut_case_item_3 = args  #292 (line in Coconut source)
        if _coconut.bool():  #292 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #292 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #292 (line in Coconut source)
            _coconut_case_origin_0 = origin  #292 (line in Coconut source)
            _coconut_case_elem_tp_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            if _coconut_case_origin_0 in (list, _abc.Sequence, _abc.Iterable):  #295 (line in Coconut source)
                return _sharing(_coconut_case_elem_tp_1, list)  #296 (line in Coconut source)
        _coconut_case_origin_1 = origin  # type: ignore  #297 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping) and args:  # type: ignore  #297 (line in Coconut source)
            return _sharing(tuple[args], dict)  # type: ignore  #297 (line in Coconut source)
        return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #298 (line in Coconut source)


else:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #285 (line in Coconut source)
    def _arbitrary_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #285 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #285 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
        if not _coconut_match_check_1:  #291 (line in Coconut source)
            if _coconut_match_args_len == 3:  #291 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #291 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #291 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[1] == Ellipsis):  #291 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_4[0]  #291 (line in Coconut source)
                        if not _coconut_match_kwargs:  #291 (line in Coconut source)
                            _coconut_match_check_1 = True  #291 (line in Coconut source)
            if _coconut_match_check_1:  #291 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #291 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #291 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #291 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #291 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #291 (line in Coconut source)

                return _coconut_tail_call_of(_sharing)(elem_tp, tuple)  #291 (line in Coconut source)

        if not _coconut_match_check_1:  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable)):  #292 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #292 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1]))  #292 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_5) >= 1:  #292 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_5[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_1 = True  #292 (line in Coconut source)
            if _coconut_match_check_1:  #292 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #292 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #292 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #295 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #292 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #292 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #292 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem_tp, *_), _ if origin in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(elem_tp, list)  #296 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_1 = False  #292 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #297 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #297 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #297 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #297 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #297 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #297 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #297 (line in Coconut source)
                if not TYPE_CHECKING:  # type: ignore  #297 (line in Coconut source)
                    args, = _coconut_match_iterators_0.give_all(args)  # type: ignore  #297 (line in Coconut source)
                if origin in (dict, _abc.Mapping) and args:  # type: ignore  #297 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  # type: ignore  #297 (line in Coconut source)
                        args, = _coconut_match_iterators_0.finish((0,), args)  # type: ignore  #297 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(tuple[args], dict)  # type: ignore  #297 (line in Coconut source)
                else:  # type: ignore  #297 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #297 (line in Coconut source)

        if not _coconut_match_check_1:  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #298 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_1 = True  #298 (line in Coconut source)
            if _coconut_match_check_1:  #298 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #298 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #298 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #298 (line in Coconut source)

                return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #298 (line in Coconut source)



        if _coconut_match_check_1 is False:  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_inside', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)




def _sharing(elem_tp: T.Any, build: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Gen:  #301 (line in Coconut source)
    return Gen(  #302 (line in Coconut source)
        lambda n, r:  #303 (line in Coconut source)
            (lambda k: build([arbitrary(elem_tp).run((n - 1) // k, r) for _ in range(k)])  #304 (line in Coconut source)
        )(r.randint(0, n)))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sharing)  #301 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #309 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #310 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #312 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #313 (line in Coconut source)
    _coconut_where_simple_0 = [  #314 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #315 (line in Coconut source)
        if not _builtins.any(  #316 (line in Coconut source)
            ((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #317 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #309 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def arbitrary(tp: TypeForm[_coconut_typevar_A_17]=int) -> Gen[_coconut_typevar_A_17]:  #322 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #330 (line in Coconut source)
    _load_instances()  #332 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #333 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #322 (line in Coconut source)


@memoize()  #336 (line in Coconut source)
def _load_instances() -> None:  #337 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #338 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_instances)  #336 (line in Coconut source)


if TYPE_CHECKING:  #342 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #342 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #342 (line in Coconut source)

        _coconut_case_origin_2 = origin  #345 (line in Coconut source)
        if (defines)(_coconut_case_origin_2, "__arbitrary__"):  #348 (line in Coconut source)
            return method(_coconut_case_origin_2, "__arbitrary__")(*args)  #349 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #350 (line in Coconut source)
        if _coconut_case_origin_3 is T.Any or _coconut_case_origin_3 is int:  #353 (line in Coconut source)
            return Gen(lambda n, r: r.randint(-n, n))  #354 (line in Coconut source)
        _coconut_case_item_4 = origin  #355 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            return Gen(  #355 (line in Coconut source)
                lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #356 (line in Coconut source)
        _coconut_case_item_5 = origin  #358 (line in Coconut source)
        if _coconut.bool():  #358 (line in Coconut source)
            return Gen(lambda _, r: r.random() < 0.5)  #358 (line in Coconut source)
        _coconut_case_item_6 = origin  #359 (line in Coconut source)
        if _coconut.bool():  #359 (line in Coconut source)
            return Gen(  #359 (line in Coconut source)
                lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #360 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #362 (line in Coconut source)
        _coconut_case_tp_0 = tp  #362 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_0 is None:  #362 (line in Coconut source)
            return Gen.__pure__(None)  #362 (line in Coconut source)
        if _coconut.bool():  #363 (line in Coconut source)
            return oneof([arbitrary(a) for a in args])  #363 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_7 = origin  #365 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #365 (line in Coconut source)
        _coconut_case_item_8 = args  #365 (line in Coconut source)
        if _coconut.bool():  #365 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #365 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #365 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #365 (line in Coconut source)
            elem_tp = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #365 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #365 (line in Coconut source)
        _coconut_case_item_10 = origin  #366 (line in Coconut source)
        if _coconut.bool():  #366 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #366 (line in Coconut source)
            return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in _coconut_case_args_0)))  #366 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_1 = _coconut_sentinel  #367 (line in Coconut source)
        if _coconut_case_origin_5 in (list, _abc.Sequence, _abc.Iterable):  #367 (line in Coconut source)
            return listOf(  #367 (line in Coconut source)
                arbitrary(_coconut_case_args_1[0] if _coconut_case_args_1 else int))  #368 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_2 = _coconut_sentinel  #370 (line in Coconut source)
        if _coconut_case_origin_6 in (frozenset, set, _abc.Set):  #373 (line in Coconut source)
            return (fmap)(_coconut_case_origin_6 if  #374 (line in Coconut source)
                _coconut_case_origin_6 in (frozenset, set) else frozenset,  #375 (line in Coconut source)
                listOf(arbitrary(_coconut_case_args_2[0] if _coconut_case_args_2 else int)))  #374 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_3 = _coconut_sentinel  # type: ignore  #377 (line in Coconut source)
        if _coconut_case_origin_7 in (dict, _abc.Mapping):  # type: ignore  #377 (line in Coconut source)
            return ((fmap)(dict, listOf(arbitrary(tuple[_coconut_case_args_3] if _coconut_case_args_3 else tuple[int, int]))))  # type: ignore  #377 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_4 = _coconut_sentinel  #380 (line in Coconut source)
        if _coconut_case_origin_8 is Maybe or _coconut_case_origin_8 is Just:  #380 (line in Coconut source)
            return frequency([  #380 (line in Coconut source)
                    (1, Gen.__pure__(nothing)),  #382 (line in Coconut source)
                    (3, (fmap)(Just, arbitrary(_coconut_case_args_4[0] if _coconut_case_args_4 else int)))])  #383 (line in Coconut source)
        _coconut_case_item_11 = origin  #386 (line in Coconut source)
        if _coconut.bool():  #386 (line in Coconut source)
            _coconut_case_args_5 = _coconut_sentinel  #386 (line in Coconut source)
            return oneof([  #386 (line in Coconut source)
                    (fmap)(Left,  #388 (line in Coconut source)
                    arbitrary(  #389 (line in Coconut source)
                    _coconut_case_args_5[0] if  #388 (line in Coconut source)
                    _coconut_case_args_5 else int)), (fmap)(Right,  #389 (line in Coconut source)
                    arbitrary(  #388 (line in Coconut source)
                    _coconut_case_args_5[1] if len(_coconut_case_args_5) > 1 else int))])  #389 (line in Coconut source)
        if _coconut.bool():  #392 (line in Coconut source)
            _coconut_case_args_6 = _coconut_sentinel  #392 (line in Coconut source)
            return Fun.__arbitrary__(*(_coconut_case_args_6 or (int, int)))  #392 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_7 = _coconut_sentinel  #393 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_9, "_fields"):  #396 (line in Coconut source)
            return _arbitrary_data(_coconut_case_origin_9, _coconut_case_args_7, _coconut_case_origin_9)  #397 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_8 = _coconut_sentinel  #398 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_10, type) and _union_variants(_coconut_case_origin_10):  #401 (line in Coconut source)
            return _arbitrary_union(_coconut_case_origin_10, _coconut_case_args_8)  #402 (line in Coconut source)
        raise TypeError("no Arbitrary instance for " + repr(tp))  #404 (line in Coconut source)


else:  #342 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #342 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #342 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #342 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #342 (line in Coconut source)
        if not _coconut_match_check_2:  #345 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #345 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #345 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_2 = True  #345 (line in Coconut source)
            if _coconut_match_check_2:  #345 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #345 (line in Coconut source)
                args = _coconut_match_set_name_args  #345 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #348 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #349 (line in Coconut source)
                else:  #348 (line in Coconut source)
                    _coconut_match_check_2 = False  #345 (line in Coconut source)

        if not _coconut_match_check_2:  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #350 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_2 = True  #350 (line in Coconut source)
            if _coconut_match_check_2:  #350 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #350 (line in Coconut source)
                if origin is T.Any or origin is int:  #353 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #354 (line in Coconut source)
                else:  #353 (line in Coconut source)
                    _coconut_match_check_2 = False  #350 (line in Coconut source)

        if not _coconut_match_check_2:  #355 (line in Coconut source)
            if _coconut_match_args_len == 3:  #355 (line in Coconut source)
                if _coconut_match_args[0] == float:  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_2 = True  #355 (line in Coconut source)
            if _coconut_match_check_2:  #355 (line in Coconut source)

                return Gen(  #355 (line in Coconut source)
                    lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #356 (line in Coconut source)

        if not _coconut_match_check_2:  #358 (line in Coconut source)
            if _coconut_match_args_len == 3:  #358 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #358 (line in Coconut source)
                    if not _coconut_match_kwargs:  #358 (line in Coconut source)
                        _coconut_match_check_2 = True  #358 (line in Coconut source)
            if _coconut_match_check_2:  #358 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #358 (line in Coconut source)

        if not _coconut_match_check_2:  #359 (line in Coconut source)
            if _coconut_match_args_len == 3:  #359 (line in Coconut source)
                if _coconut_match_args[0] == str:  #359 (line in Coconut source)
                    if not _coconut_match_kwargs:  #359 (line in Coconut source)
                        _coconut_match_check_2 = True  #359 (line in Coconut source)
            if _coconut_match_check_2:  #359 (line in Coconut source)

                return Gen(  #359 (line in Coconut source)
                    lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #360 (line in Coconut source)

        if not _coconut_match_check_2:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #362 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #362 (line in Coconut source)
                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                    _coconut_match_check_2 = True  #362 (line in Coconut source)
            if _coconut_match_check_2:  #362 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #362 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #362 (line in Coconut source)
                if origin is type(None) or tp is None:  #362 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #362 (line in Coconut source)
                else:  #362 (line in Coconut source)
                    _coconut_match_check_2 = False  #362 (line in Coconut source)

        if not _coconut_match_check_2:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #363 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_2 = True  #363 (line in Coconut source)
            if _coconut_match_check_2:  #363 (line in Coconut source)
                args = _coconut_match_set_name_args  #363 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #363 (line in Coconut source)


        if not _coconut_match_check_2:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 3:  #365 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #365 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #365 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2) and (_coconut_match_temp_8[1] == Ellipsis):  #365 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_8[0]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_2 = True  #365 (line in Coconut source)
            if _coconut_match_check_2:  #365 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #365 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #365 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #365 (line in Coconut source)

        if not _coconut_match_check_2:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #366 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #366 (line in Coconut source)
                    if not _coconut_match_kwargs:  #366 (line in Coconut source)
                        _coconut_match_check_2 = True  #366 (line in Coconut source)
            if _coconut_match_check_2:  #366 (line in Coconut source)
                args = _coconut_match_set_name_args  #366 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #366 (line in Coconut source)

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
                if origin in (list, _abc.Sequence, _abc.Iterable):  #367 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #367 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #368 (line in Coconut source)
                else:  #367 (line in Coconut source)
                    _coconut_match_check_2 = False  #367 (line in Coconut source)

        if not _coconut_match_check_2:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #370 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #370 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #370 (line in Coconut source)
                if not _coconut_match_kwargs:  #370 (line in Coconut source)
                    _coconut_match_check_2 = True  #370 (line in Coconut source)
            if _coconut_match_check_2:  #370 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #370 (line in Coconut source)
                args = _coconut_match_set_name_args  #370 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #373 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #374 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #375 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #374 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_2 = False  #370 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #377 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #377 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #377 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #377 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #377 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #377 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #377 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #377 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  # type: ignore  #377 (line in Coconut source)
                else:  # type: ignore  #377 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #377 (line in Coconut source)

        if not _coconut_match_check_2:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #380 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_2 = True  #380 (line in Coconut source)
            if _coconut_match_check_2:  #380 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #380 (line in Coconut source)
                args = _coconut_match_set_name_args  #380 (line in Coconut source)
                if origin is Maybe or origin is Just:  #380 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)([  #380 (line in Coconut source)
                            (1, Gen.__pure__(nothing)),  #382 (line in Coconut source)
                            (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #383 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    _coconut_match_check_2 = False  #380 (line in Coconut source)

        if not _coconut_match_check_2:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #386 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #386 (line in Coconut source)
                    if not _coconut_match_kwargs:  #386 (line in Coconut source)
                        _coconut_match_check_2 = True  #386 (line in Coconut source)
            if _coconut_match_check_2:  #386 (line in Coconut source)
                args = _coconut_match_set_name_args  #386 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #386 (line in Coconut source)
                        [(fmap)(Left,  #388 (line in Coconut source)
                        arbitrary(args[  #389 (line in Coconut source)
                        0] if args else int)),  #388 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #389 (line in Coconut source)

        if not _coconut_match_check_2:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #392 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #392 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_2 = True  #392 (line in Coconut source)
            if _coconut_match_check_2:  #392 (line in Coconut source)
                args = _coconut_match_set_name_args  #392 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #392 (line in Coconut source)

        if not _coconut_match_check_2:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_2 = True  #393 (line in Coconut source)
            if _coconut_match_check_2:  #393 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #393 (line in Coconut source)
                args = _coconut_match_set_name_args  #393 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #396 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #397 (line in Coconut source)
                else:  #396 (line in Coconut source)
                    _coconut_match_check_2 = False  #393 (line in Coconut source)

        if not _coconut_match_check_2:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_2 = True  #398 (line in Coconut source)
            if _coconut_match_check_2:  #398 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #398 (line in Coconut source)
                args = _coconut_match_set_name_args  #398 (line in Coconut source)
                if (isinstance)(origin, type) and _union_variants(origin):  #401 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #402 (line in Coconut source)
                else:  #401 (line in Coconut source)
                    _coconut_match_check_2 = False  #398 (line in Coconut source)

        if not _coconut_match_check_2:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #403 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_2 = True  #403 (line in Coconut source)
            if _coconut_match_check_2:  #403 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #403 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #404 (line in Coconut source)



        if _coconut_match_check_2 is False:  #342 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as', _coconut_match_args, _coconut_match_kwargs)  #342 (line in Coconut source)




_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def vector(tp: TypeForm[_coconut_typevar_A_18], k: int) -> Gen[T.List[_coconut_typevar_A_18]]:  #407 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #407 (line in Coconut source)


def _quot2(i: int) -> int:  #414 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #414 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #418 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #422 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #418 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #426 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #428 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #429 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #430 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #431 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #427 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #426 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #435 (line in Coconut source)
    if (isinstance)(xs, str):  #436 (line in Coconut source)
        return y  #436 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #435 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #439 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #444 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #446 (line in Coconut source)
    _coconut_where_removals_0 = (  #447 (line in Coconut source)
        xs[:i] + xs[i + k:]  #448 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #449 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #450 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #452 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #453 (line in Coconut source)
        for i, x in enumerate(xs)  #454 (line in Coconut source)
        for y in shrink_elem(x))  #455 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #445 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #439 (line in Coconut source)


def _shrink_tuple(  #459 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])],  #460 (line in Coconut source)
    xs: T.Tuple[T.Any, ...]  #461 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #462 (line in Coconut source)
    return (  #463 (line in Coconut source)
        xs[:i] + (y,) + xs[i + 1:]  #464 (line in Coconut source)
        for i, (x, shr) in enumerate(zip(xs, shrinkers))  #465 (line in Coconut source)
        for y in shr(x))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #459 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #470 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def shrink(tp: T.Any, x: _coconut_typevar_A_19) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #470 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #474 (line in Coconut source)
    _load_instances()  #476 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #477 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_1, _coconut_where_args_1, x)  #475 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #470 (line in Coconut source)


if TYPE_CHECKING:  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #480 (line in Coconut source)
        """shrink, given tp's origin and args."""  #480 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
        _coconut_case_x_0 = x  #483 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__shrink__"):  #483 (line in Coconut source)
            return method(_coconut_case_x_0, "__shrink__")(*args)  #483 (line in Coconut source)
        _coconut_case_item_12 = origin  #484 (line in Coconut source)
        if _coconut.bool():  #484 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #484 (line in Coconut source)
            return [False,] if _coconut_case_x_1 else []  #484 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #485 (line in Coconut source)
        _coconut_case_origin_11 = origin  #485 (line in Coconut source)
        if _coconut_case_origin_11 is int or _coconut_case_origin_11 is T.Any and (isinstance)(_coconut_case_x_2, int):  #485 (line in Coconut source)
            return ([] if (isinstance)(_coconut_case_x_2, bool) else shrinkIntegral(_coconut_case_x_2))  #486 (line in Coconut source)
        _coconut_case_item_13 = origin  #488 (line in Coconut source)
        if _coconut.bool():  #488 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #488 (line in Coconut source)
            return _shrink_float(_coconut_case_x_3)  #488 (line in Coconut source)
        _coconut_case_item_14 = origin  #489 (line in Coconut source)
        if _coconut.bool():  #489 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #489 (line in Coconut source)
            return shrinkList(lambda c: ["a",] if c != "a" else [], _coconut_case_x_4)  #489 (line in Coconut source)
        if _coconut.bool():  #490 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #490 (line in Coconut source)
            return next((shrink(a, _coconut_case_x_5) for a in args if _matches(a, _coconut_case_x_5)), [])  #490 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_15 = origin  #492 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #492 (line in Coconut source)
        _coconut_case_item_16 = args  #492 (line in Coconut source)
        if _coconut.bool():  #492 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #492 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #492 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #492 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #492 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #492 (line in Coconut source)
            return shrinkList(_coconut_partial(shrink, elem_tp), _coconut_case_x_6)  #492 (line in Coconut source)
        _coconut_case_item_18 = origin  #493 (line in Coconut source)
        if _coconut.bool():  #493 (line in Coconut source)
            _coconut_case_args_9 = _coconut_case_x_7 = _coconut_sentinel  #493 (line in Coconut source)
            return _shrink_tuple([_coconut_partial(shrink, a) for a in _coconut_case_args_9], _coconut_case_x_7)  #493 (line in Coconut source)
        _coconut_case_args_10 = _coconut_case_x_8 = _coconut_sentinel  #494 (line in Coconut source)
        _coconut_case_origin_12 = origin  #494 (line in Coconut source)
        if _coconut_case_origin_12 in (list, _abc.Sequence, _abc.Iterable):  #494 (line in Coconut source)
            return shrinkList(  #494 (line in Coconut source)
                _coconut_partial(shrink, _coconut_case_args_10[0] if _coconut_case_args_10 else int), _coconut_case_x_8)  #495 (line in Coconut source)
        _coconut_case_args_11 = _coconut_case_x_9 = _coconut_sentinel  #497 (line in Coconut source)
        _coconut_case_origin_13 = origin  #497 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #497 (line in Coconut source)
            return ((fmap)(type(_coconut_case_x_9),  #499 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, _coconut_case_args_11[0] if _coconut_case_args_11 else int), sorted(_coconut_case_x_9, key=repr))))  #498 (line in Coconut source)
        _coconut_case_args_12 = _coconut_case_x_10 = _coconut_sentinel  #501 (line in Coconut source)
        _coconut_case_origin_14 = origin  #501 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #501 (line in Coconut source)
            return ((fmap)(dict,  #503 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, tuple[_coconut_case_args_12] if _coconut_case_args_12 else tuple[int, int]), list(_coconut_case_x_10.items()))))  #502 (line in Coconut source)
        _coconut_case_item_19 = x  #505 (line in Coconut source)
        if _coconut.bool():  #505 (line in Coconut source)
            _coconut_case_args_13 = _coconut_case_y_0 = _coconut_sentinel  #505 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Just)  #505 (line in Coconut source)
            _coconut_case_origin_15 = origin  #505 (line in Coconut source)
            if _coconut_case_origin_15 is Maybe or _coconut_case_origin_15 is Just:  #505 (line in Coconut source)
                return [nothing,] + [  #505 (line in Coconut source)
                    Just(z) for z in shrink(_coconut_case_args_13[0] if _coconut_case_args_13 else int, _coconut_case_y_0)]  #506 (line in Coconut source)
        _coconut_case_item_20 = origin  #508 (line in Coconut source)
        _coconut_case_item_21 = x  #508 (line in Coconut source)
        if _coconut.bool():  #509 (line in Coconut source)
            _coconut_case_args_14 = l = _coconut_sentinel  #508 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, Left)  #509 (line in Coconut source)
            return [Left(z) for z in shrink(_coconut_case_args_14[0] if _coconut_case_args_14 else int, l)]  #509 (line in Coconut source)
        _coconut_case_item_22 = origin  #511 (line in Coconut source)
        _coconut_case_item_23 = x  #511 (line in Coconut source)
        if _coconut.bool():  #512 (line in Coconut source)
            _coconut_case_args_15 = r = _coconut_sentinel  #511 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Right)  #512 (line in Coconut source)
            return [Right(z) for z in shrink(_coconut_case_args_15[1] if len(_coconut_case_args_15) > 1 else int, r)]  #512 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_args_16 = _coconut_case_x_11 = _coconut_sentinel  #514 (line in Coconut source)
        if (hasattr)(_coconut_case_x_11, "_fields") and (isinstance)(_coconut_case_x_11, _coconut_case_origin_16):  #514 (line in Coconut source)
            _coconut_where_fields_0 = tuple((getattr(_coconut_case_x_11, name) for name in _coconut_case_x_11._fields))  #521 (line in Coconut source)
            _coconut_where_types_1 = (tuple)(field_types(type(_coconut_case_x_11), _coconut_case_args_16, _coconut_case_origin_16).values())  #522 (line in Coconut source)
            return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is _coconut_case_origin_16),  #515 (line in Coconut source)
                    lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(_coconut_case_x_11))(*ys),  #518 (line in Coconut source)
                    _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #517 (line in Coconut source)

        return []  #523 (line in Coconut source)


else:  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #480 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
        """shrink, given tp's origin and args."""  #480 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #480 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #480 (line in Coconut source)
        if not _coconut_match_check_3:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #483 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #483 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #483 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #483 (line in Coconut source)
                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                    _coconut_match_check_3 = True  #483 (line in Coconut source)
            if _coconut_match_check_3:  #483 (line in Coconut source)
                args = _coconut_match_set_name_args  #483 (line in Coconut source)
                x = _coconut_match_set_name_x  #483 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #483 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #483 (line in Coconut source)
                else:  #483 (line in Coconut source)
                    _coconut_match_check_3 = False  #483 (line in Coconut source)

        if not _coconut_match_check_3:  #484 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #484 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #484 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #484 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #484 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #484 (line in Coconut source)
                    if not _coconut_match_kwargs:  #484 (line in Coconut source)
                        _coconut_match_check_3 = True  #484 (line in Coconut source)
            if _coconut_match_check_3:  #484 (line in Coconut source)
                x = _coconut_match_set_name_x  #484 (line in Coconut source)

                return [False,] if x else []  #484 (line in Coconut source)

        if not _coconut_match_check_3:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #485 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #485 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #485 (line in Coconut source)
                if not _coconut_match_kwargs:  #485 (line in Coconut source)
                    _coconut_match_check_3 = True  #485 (line in Coconut source)
            if _coconut_match_check_3:  #485 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #485 (line in Coconut source)
                x = _coconut_match_set_name_x  #485 (line in Coconut source)
                if origin is int or origin is T.Any and (isinstance)(x, int):  #485 (line in Coconut source)

                    if (isinstance)(x, bool):  #486 (line in Coconut source)
                        return []  #486 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #486 (line in Coconut source)
                else:  #485 (line in Coconut source)
                    _coconut_match_check_3 = False  #485 (line in Coconut source)

        if not _coconut_match_check_3:  #488 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #488 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                if _coconut_match_args[0] == float:  #488 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #488 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #488 (line in Coconut source)
                    if not _coconut_match_kwargs:  #488 (line in Coconut source)
                        _coconut_match_check_3 = True  #488 (line in Coconut source)
            if _coconut_match_check_3:  #488 (line in Coconut source)
                x = _coconut_match_set_name_x  #488 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #488 (line in Coconut source)

        if not _coconut_match_check_3:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                if _coconut_match_args[0] == str:  #489 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #489 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_3 = True  #489 (line in Coconut source)
            if _coconut_match_check_3:  #489 (line in Coconut source)
                x = _coconut_match_set_name_x  #489 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #489 (line in Coconut source)

        if not _coconut_match_check_3:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #490 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #490 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #490 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_16  #490 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_3 = True  #490 (line in Coconut source)
            if _coconut_match_check_3:  #490 (line in Coconut source)
                args = _coconut_match_set_name_args  #490 (line in Coconut source)
                x = _coconut_match_set_name_x  #490 (line in Coconut source)

                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #490 (line in Coconut source)


        if not _coconut_match_check_3:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #492 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #492 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #492 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut_match_temp_18[1] == Ellipsis):  #492 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_18[0]  #492 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_3 = True  #492 (line in Coconut source)
            if _coconut_match_check_3:  #492 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #492 (line in Coconut source)
                x = _coconut_match_set_name_x  #492 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #492 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #492 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #492 (line in Coconut source)

        if not _coconut_match_check_3:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #493 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #493 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #493 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_20  #493 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_3 = True  #493 (line in Coconut source)
            if _coconut_match_check_3:  #493 (line in Coconut source)
                args = _coconut_match_set_name_args  #493 (line in Coconut source)
                x = _coconut_match_set_name_x  #493 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #493 (line in Coconut source)

        if not _coconut_match_check_3:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #494 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #494 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #494 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #494 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #494 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #494 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #494 (line in Coconut source)
                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                    _coconut_match_check_3 = True  #494 (line in Coconut source)
            if _coconut_match_check_3:  #494 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #494 (line in Coconut source)
                args = _coconut_match_set_name_args  #494 (line in Coconut source)
                x = _coconut_match_set_name_x  #494 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #494 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #494 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #495 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut_match_check_3 = False  #494 (line in Coconut source)

        if not _coconut_match_check_3:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #497 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #497 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #497 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #497 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #497 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_3 = True  #497 (line in Coconut source)
            if _coconut_match_check_3:  #497 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #497 (line in Coconut source)
                args = _coconut_match_set_name_args  #497 (line in Coconut source)
                x = _coconut_match_set_name_x  #497 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #497 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x),  #499 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #498 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_3 = False  #497 (line in Coconut source)

        if not _coconut_match_check_3:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #501 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #501 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #501 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_28  #501 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_29  #501 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #501 (line in Coconut source)
                if not _coconut_match_kwargs:  #501 (line in Coconut source)
                    _coconut_match_check_3 = True  #501 (line in Coconut source)
            if _coconut_match_check_3:  #501 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #501 (line in Coconut source)
                args = _coconut_match_set_name_args  #501 (line in Coconut source)
                x = _coconut_match_set_name_x  #501 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #501 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict,  #503 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #502 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    _coconut_match_check_3 = False  #501 (line in Coconut source)

        if not _coconut_match_check_3:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #505 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #505 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #505 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #505 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #505 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just):  #505 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #505 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[0]  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_3 = True  #505 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #505 (line in Coconut source)
                        _coconut_match_check_3 = None  #505 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #505 (line in Coconut source)
            if _coconut_match_check_3:  #505 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #505 (line in Coconut source)
                args = _coconut_match_set_name_args  #505 (line in Coconut source)
                y = _coconut_match_set_name_y  #505 (line in Coconut source)
                if origin is Maybe or origin is Just:  #505 (line in Coconut source)

                    return [nothing,] + [  #505 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #506 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    _coconut_match_check_3 = False  #505 (line in Coconut source)

        if not _coconut_match_check_3:  #508 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #508 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #508 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #508 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #508 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2]  #508 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Left):  #508 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #508 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_34[0]  #508 (line in Coconut source)
                            if not _coconut_match_kwargs:  #508 (line in Coconut source)
                                _coconut_match_check_3 = True  #508 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #508 (line in Coconut source)
                            _coconut_match_check_3 = None  #508 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_33, Left, 'Left', 1, ())  #508 (line in Coconut source)
            if _coconut_match_check_3:  #508 (line in Coconut source)
                args = _coconut_match_set_name_args  #508 (line in Coconut source)
                l = _coconut_match_set_name_l  #508 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #509 (line in Coconut source)

        if not _coconut_match_check_3:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #511 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #511 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #511 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2]  #511 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Right):  #511 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Right, 'Right', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #511 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_36[0]  #511 (line in Coconut source)
                            if not _coconut_match_kwargs:  #511 (line in Coconut source)
                                _coconut_match_check_3 = True  #511 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #511 (line in Coconut source)
                            _coconut_match_check_3 = None  #511 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_35, Right, 'Right', 1, ())  #511 (line in Coconut source)
            if _coconut_match_check_3:  #511 (line in Coconut source)
                args = _coconut_match_set_name_args  #511 (line in Coconut source)
                r = _coconut_match_set_name_r  #511 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #512 (line in Coconut source)

        if not _coconut_match_check_3:  #514 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #514 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #514 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #514 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #514 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #514 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #514 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #514 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #514 (line in Coconut source)
                if not _coconut_match_kwargs:  #514 (line in Coconut source)
                    _coconut_match_check_3 = True  #514 (line in Coconut source)
            if _coconut_match_check_3:  #514 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #514 (line in Coconut source)
                args = _coconut_match_set_name_args  #514 (line in Coconut source)
                x = _coconut_match_set_name_x  #514 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #514 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #521 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #522 (line in Coconut source)
                    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #515 (line in Coconut source)
                            lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys),  #518 (line in Coconut source)
                            _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #517 (line in Coconut source)

                else:  #514 (line in Coconut source)
                    _coconut_match_check_3 = False  #514 (line in Coconut source)

        if not _coconut_match_check_3:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 3:  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_3 = True  #523 (line in Coconut source)
            if _coconut_match_check_3:  #523 (line in Coconut source)

                return []  #523 (line in Coconut source)



        if not _coconut_match_check_3:  #480 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #480 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #526 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #527 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #526 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #533 (line in Coconut source)
if TYPE_CHECKING:  #533 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_20'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #533 (line in Coconut source)
        __match_args__ = ('getPositive',)  #533 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_20'):  #533 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #533 (line in Coconut source)
        @_coconut.property  #533 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_20':  #533 (line in Coconut source)
            raise _coconut.NotImplementedError()  #533 (line in Coconut source)
else:  #533 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_20')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #533 (line in Coconut source)
        __slots__ = ()  #533 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #533 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #537 (line in Coconut source)

    __slots__ = ()  #533 (line in Coconut source)
    _coconut_is_data = True  #533 (line in Coconut source)
    __match_args__ = ('getPositive',)  #533 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #533 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #533 (line in Coconut source)
    def __eq__(self, other):  #533 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #533 (line in Coconut source)
    def __hash__(self):  #533 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #533 (line in Coconut source)
    if not TYPE_CHECKING:  #533 (line in Coconut source)
        getPositive: _coconut_typevar_A_20  #533 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #533 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #533 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #533 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #533 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #533 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #533 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #533 (line in Coconut source)

    @classmethod  #539 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #540 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #541 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #543 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, T.cast(T.Any, self.getPositive)) if y > 0)  #544 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #544 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #547 (line in Coconut source)
if TYPE_CHECKING:  #547 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_21'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #547 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #547 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_21'):  #547 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #547 (line in Coconut source)
        @_coconut.property  #547 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_21':  #547 (line in Coconut source)
            raise _coconut.NotImplementedError()  #547 (line in Coconut source)
else:  #547 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_21')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #547 (line in Coconut source)
        __slots__ = ()  #547 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_21], _coconut.typing.Generic[_coconut_typevar_A_21]):  #547 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #550 (line in Coconut source)

    __slots__ = ()  #547 (line in Coconut source)
    _coconut_is_data = True  #547 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #547 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #547 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #547 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #547 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #547 (line in Coconut source)
    def __eq__(self, other):  #547 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #547 (line in Coconut source)
    def __hash__(self):  #547 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #547 (line in Coconut source)
    if not TYPE_CHECKING:  #547 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_21  #547 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #547 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #547 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #547 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #547 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #547 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #547 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #547 (line in Coconut source)

    @classmethod  #552 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #553 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #554 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #556 (line in Coconut source)
        return (NonNegative(y)  #557 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonNegative))  #558 (line in Coconut source)
            if y >= 0)  #559 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #556 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #563 (line in Coconut source)
if TYPE_CHECKING:  #563 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_22'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #563 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #563 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_22'):  #563 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #563 (line in Coconut source)
        @_coconut.property  #563 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_22':  #563 (line in Coconut source)
            raise _coconut.NotImplementedError()  #563 (line in Coconut source)
else:  #563 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_22')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #563 (line in Coconut source)
        __slots__ = ()  #563 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_22], _coconut.typing.Generic[_coconut_typevar_A_22]):  #563 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #566 (line in Coconut source)

    __slots__ = ()  #563 (line in Coconut source)
    _coconut_is_data = True  #563 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #563 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #563 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #563 (line in Coconut source)
    def __eq__(self, other):  #563 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #563 (line in Coconut source)
    def __hash__(self):  #563 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #563 (line in Coconut source)
    if not TYPE_CHECKING:  #563 (line in Coconut source)
        getNonZero: _coconut_typevar_A_22  #563 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #563 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #563 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #563 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #563 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #563 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #563 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #563 (line in Coconut source)

    @classmethod  #568 (line in Coconut source)
    @_coconut_tco  #569 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #569 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #570 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #572 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #573 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #573 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #576 (line in Coconut source)
if TYPE_CHECKING:  #576 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #576 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #576 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_23]'):  #576 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #576 (line in Coconut source)
        @_coconut.property  #576 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_23]':  #576 (line in Coconut source)
            raise _coconut.NotImplementedError()  #576 (line in Coconut source)
else:  #576 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #576 (line in Coconut source)
        __slots__ = ()  #576 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #576 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #580 (line in Coconut source)

    __slots__ = ()  #576 (line in Coconut source)
    _coconut_is_data = True  #576 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #576 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #576 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #576 (line in Coconut source)
    def __eq__(self, other):  #576 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #576 (line in Coconut source)
    def __hash__(self):  #576 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #576 (line in Coconut source)
    if not TYPE_CHECKING:  #576 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_23]  #576 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #576 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #576 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #576 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #576 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #576 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #576 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #576 (line in Coconut source)

    @classmethod  #582 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #583 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #584 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #586 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #587 (line in Coconut source)


    # Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #587 (line in Coconut source)

class _Outcome(_coconut.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #593 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #607 (line in Coconut source)


    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #593 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #593 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]  #593 (line in Coconut source)
        labels: T.Tuple[str, ...]  #593 (line in Coconut source)
        messages: T.Tuple[str, ...]  #593 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #593 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #593 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #593 (line in Coconut source)
        options: T.Dict[str, T.Any]  #593 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)
    def __new__(cls,  #593 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #594 (line in Coconut source)
        args: T.Tuple[_coconut.typing.Union[str, (_coconut.typing.Callable[[], str])], ...]=(),  #595 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #596 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #597 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #598 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #599 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #600 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #601 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #602 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #593 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #593 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #593 (line in Coconut source)

class Discard(Exception):  #610 (line in Coconut source)
    """What discard raises."""  #611 (line in Coconut source)


class _Rose(_coconut.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #614 (line in Coconut source)
    __slots__ = ()  #614 (line in Coconut source)
    _coconut_is_data = True  #614 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #614 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #614 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #614 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #614 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #614 (line in Coconut source)
    def __eq__(self, other):  #614 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #614 (line in Coconut source)
    def __hash__(self):  #614 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #614 (line in Coconut source)
    if not TYPE_CHECKING:  #614 (line in Coconut source)
        outcome: _Outcome  #614 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #614 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #614 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #614 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #614 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #614 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #614 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #614 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #614 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #614 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #614 (line in Coconut source)
    if not TYPE_CHECKING:  #614 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #614 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #614 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #614 (line in Coconut source)


class Property(_coconut.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #617 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #621 (line in Coconut source)
    __slots__ = ()  #617 (line in Coconut source)
    _coconut_is_data = True  #617 (line in Coconut source)
    __match_args__ = ('rose',)  #617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #617 (line in Coconut source)
    def __eq__(self, other):  #617 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #617 (line in Coconut source)
    def __hash__(self):  #617 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #617 (line in Coconut source)
    if not TYPE_CHECKING:  #617 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #617 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #617 (line in Coconut source)

    def __repr__(self) -> str:  #622 (line in Coconut source)
        return "<Property>"  #622 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #622 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #625 (line in Coconut source)
    return _Rose(_Outcome(ok))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #625 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #629 (line in Coconut source)
    try:  #630 (line in Coconut source)
        result = func()  #631 (line in Coconut source)
    except Discard:  #632 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #633 (line in Coconut source)
    except Exception as err:  #634 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #635 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #629 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #639 (line in Coconut source)
    import inspect  #640 (line in Coconut source)
    hints = T.get_type_hints(func)  #641 (line in Coconut source)
    return [  #642 (line in Coconut source)
        hints.get(p.name, T.Any)  #643 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #644 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (  #645 (line in Coconut source)
            p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #639 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def _function_property(  #651 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #652 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #653 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=()  #654 (line in Coconut source)
    ) -> Property:  #655 (line in Coconut source)
    if not types:  #656 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #656 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #656 (line in Coconut source)
        arbitrary(types[0]),  #657 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #658 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #651 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def property(prop: T.Any) -> Property:  #663 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #670 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #671 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #672 (line in Coconut source)
    if TYPE_CHECKING:  #672 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #672 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #672 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #672 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #672 (line in Coconut source)
            _coconut_case_match_check_0 = True  #672 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #672 (line in Coconut source)
        if TYPE_CHECKING:  #672 (line in Coconut source)
            assert _coconut.isinstance(prop, Property)  #672 (line in Coconut source)
        return prop  #673 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #674 (line in Coconut source)
        if TYPE_CHECKING:  #674 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #674 (line in Coconut source)
            assert not _coconut.isinstance(prop, Property)  #674 (line in Coconut source)
        _coconut_case_match_check_0 = True  #674 (line in Coconut source)
        if _coconut_case_match_check_0:  #674 (line in Coconut source)
            _coconut_case_match_check_0 = False  #674 (line in Coconut source)
            if not _coconut_case_match_check_0:  #674 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #674 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #674 (line in Coconut source)

            if not _coconut_case_match_check_0:  #674 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #674 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #674 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #674 (line in Coconut source)
            if TYPE_CHECKING:  #674 (line in Coconut source)
                assert _coconut.isinstance(prop, bool) or prop is None  #674 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #675 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #676 (line in Coconut source)
        if TYPE_CHECKING:  #676 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #676 (line in Coconut source)
            assert not _coconut.isinstance(prop, bool) and prop is not None  #676 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO):  #676 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut_matched_fields  #676 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #676 (line in Coconut source)
                _coconut_case_match_check_0 = True  #676 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #676 (line in Coconut source)
            if TYPE_CHECKING:  #676 (line in Coconut source)
                assert _coconut.isinstance(prop, IO)  #676 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #677 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #678 (line in Coconut source)
        if TYPE_CHECKING:  #678 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #678 (line in Coconut source)
            assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #678 (line in Coconut source)
        _coconut_case_match_check_0 = True  #678 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #678 (line in Coconut source)
            _coconut_case_match_check_0 = False  #678 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #678 (line in Coconut source)
            if TYPE_CHECKING:  #678 (line in Coconut source)
                assert type(prop) is tuple and not prop  #678 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #679 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #680 (line in Coconut source)
        if TYPE_CHECKING:  #680 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #680 (line in Coconut source)
        _coconut_case_match_check_0 = True  #680 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #680 (line in Coconut source)
            _coconut_case_match_check_0 = False  #680 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                assert callable(prop)  #680 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #681 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #671 (line in Coconut source)
        if TYPE_CHECKING:  #671 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #671 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #671 (line in Coconut source)
                _coconut.match_already_handled()  #671 (line in Coconut source)
            else:  #671 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #671 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #671 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #663 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def _with_arg(show_arg: _coconut.typing.Callable[[], str], rose: _Rose) -> _Rose:  #685 (line in Coconut source)
    """An argument for a test, which is only shown now if the test failed (most of them don't)."""  #686 (line in Coconut source)
    _coconut_where_arg_0 = show_arg() if rose.outcome.ok is False else show_arg  #688 (line in Coconut source)


    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(_coconut_where_arg_0,) + rose.outcome.args))  #687 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #685 (line in Coconut source)


def _shown_args(outcome: _Outcome) -> T.List[str]:  #691 (line in Coconut source)
    return [arg if (isinstance)(arg, str) else arg() for arg in outcome.args]  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_args)  #691 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def _rose_for(  #695 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #696 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #697 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #698 (line in Coconut source)
    n: int,  #699 (line in Coconut source)
    seed: int,  #700 (line in Coconut source)
    x: T.Any  #701 (line in Coconut source)
    ) -> _Rose:  #702 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #703 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #709 (line in Coconut source)
    # (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(_coconut_partial(show_arg, x), rose), _coconut_where_rose_0)  #711 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(  #704 (line in Coconut source)
        children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (  #705 (line in Coconut source)
            _rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)),  #706 (line in Coconut source)
        lambda: _coconut_where_tagged_0.children()))))  #707 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #695 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def _for_all_rose(  #714 (line in Coconut source)
    gen: Gen,  #715 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #716 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #717 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #718 (line in Coconut source)
    n: int,  #719 (line in Coconut source)
    r: _random.Random  #720 (line in Coconut source)
    ) -> _Rose:  #721 (line in Coconut source)
    _coconut_where_x_0 = asGen(gen).run(n, r)  #723 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #722 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #714 (line in Coconut source)


def forAllShrinkShow(  #726 (line in Coconut source)
    gen: Gen,  #727 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #728 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #729 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #730 (line in Coconut source)
    ) -> Property:  #731 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #734 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #726 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def forAllShrink(  #738 (line in Coconut source)
    gen: Gen,  #739 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #740 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #741 (line in Coconut source)
    ) -> Property:  #742 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #738 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #749 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #749 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #757 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #757 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #761 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #761 (line in Coconut source)


@_coconut_tco  #765 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #765 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #765 (line in Coconut source)


@_coconut_tco  #769 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #769 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #769 (line in Coconut source)


@_coconut_tco  #773 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #773 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #777 (line in Coconut source)
    if cond:  #778 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #778 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #778 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #773 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #784 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #789 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #784 (line in Coconut source)


@_coconut_tco  #795 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #795 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #799 (line in Coconut source)
    if x == y:  #800 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #800 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " /= " + show(y), False)  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #795 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #803 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #803 (line in Coconut source)


@_coconut_tco  #811 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #811 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #815 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #811 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #819 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #819 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #826 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #829 (line in Coconut source)
    if cond:  #830 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #830 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #826 (line in Coconut source)


@_coconut_tco  #833 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #833 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #833 (line in Coconut source)


@_coconut_tco  #840 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #840 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #843 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #840 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def once(prop: T.Any) -> Property:  #847 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #850 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #847 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #854 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #861 (line in Coconut source)


    return (_Rose(_Outcome(  #855 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #856 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #857 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #858 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #859 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #855 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #854 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #864 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #868 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #864 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #872 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #878 (line in Coconut source)


    return (_Rose(  #873 (line in Coconut source)
        _Outcome(  #874 (line in Coconut source)
            False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if  #875 (line in Coconut source)
        (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #873 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #872 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #881 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #885 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #886 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #881 (line in Coconut source)


class Args(_coconut.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #892 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #905 (line in Coconut source)


    __slots__ = ()  #892 (line in Coconut source)
    _coconut_is_data = True  #892 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #892 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #892 (line in Coconut source)
    def __eq__(self, other):  #892 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #892 (line in Coconut source)
    def __hash__(self):  #892 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #892 (line in Coconut source)
    if not TYPE_CHECKING:  #892 (line in Coconut source)
        maxSuccess: int  #892 (line in Coconut source)
        maxDiscardRatio: int  #892 (line in Coconut source)
        maxSize: int  #892 (line in Coconut source)
        maxShrinks: int  #892 (line in Coconut source)
        chatty: bool  #892 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #892 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #892 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #892 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #892 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #892 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #892 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #892 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #892 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #892 (line in Coconut source)
    def __new__(cls,  #892 (line in Coconut source)
        maxSuccess: int=100,  #893 (line in Coconut source)
        maxDiscardRatio: int=10,  #894 (line in Coconut source)
        maxSize: int=100,  #895 (line in Coconut source)
        maxShrinks: int=1000,  #896 (line in Coconut source)
        chatty: bool=True,  #897 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #898 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #899 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #892 (line in Coconut source)
    if not TYPE_CHECKING:  #892 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #892 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #892 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #892 (line in Coconut source)

stdArgs = Args()  #908 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #911 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #914 (line in Coconut source)

    __slots__ = ()  #911 (line in Coconut source)
    if TYPE_CHECKING:  #911 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #911 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #911 (line in Coconut source)
    else:  #911 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #911 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #911 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #916 (line in Coconut source)
    __slots__ = ()  #916 (line in Coconut source)
    _coconut_is_data = True  #916 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #916 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #916 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #916 (line in Coconut source)
    def __eq__(self, other):  #916 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #916 (line in Coconut source)
    def __hash__(self):  #916 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #916 (line in Coconut source)
    if not TYPE_CHECKING:  #916 (line in Coconut source)
        numTests: int  #916 (line in Coconut source)
        labels: T.Dict[str, int]  #916 (line in Coconut source)
        output: str  #916 (line in Coconut source)
        numDiscarded: int  #916 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #916 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #916 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #916 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #916 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #916 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #916 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #916 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #916 (line in Coconut source)
    def __new__(cls,  #916 (line in Coconut source)
        numTests: int,  #917 (line in Coconut source)
        labels: T.Dict[str, int],  #918 (line in Coconut source)
        output: str,  #919 (line in Coconut source)
        numDiscarded: int=0,  #920 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #921 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #916 (line in Coconut source)
    if not TYPE_CHECKING:  #916 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #916 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #916 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #916 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #924 (line in Coconut source)
    __slots__ = ()  #924 (line in Coconut source)
    _coconut_is_data = True  #924 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #924 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #924 (line in Coconut source)
    def __eq__(self, other):  #924 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #924 (line in Coconut source)
    def __hash__(self):  #924 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #924 (line in Coconut source)
    if not TYPE_CHECKING:  #924 (line in Coconut source)
        numTests: int  #924 (line in Coconut source)
        numDiscarded: int  #924 (line in Coconut source)
        output: str  #924 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #924 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #924 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #924 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #924 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #924 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #924 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #924 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #924 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #926 (line in Coconut source)
    __slots__ = ()  #926 (line in Coconut source)
    _coconut_is_data = True  #926 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #926 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #926 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #926 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #926 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #926 (line in Coconut source)
    def __eq__(self, other):  #926 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #926 (line in Coconut source)
    def __hash__(self):  #926 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #926 (line in Coconut source)
    if not TYPE_CHECKING:  #926 (line in Coconut source)
        numTests: int  #926 (line in Coconut source)
        numShrinks: int  #926 (line in Coconut source)
        failingTestCase: T.List[str]  #926 (line in Coconut source)
        reason: str  #926 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #926 (line in Coconut source)
        output: str  #926 (line in Coconut source)
        usedSeed: int  #926 (line in Coconut source)
        usedSize: int  #926 (line in Coconut source)
        numDiscarded: int  #926 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #926 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #926 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #926 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #926 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #926 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #926 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #926 (line in Coconut source)
    def __new__(cls,  #926 (line in Coconut source)
        numTests: int,  #927 (line in Coconut source)
        numShrinks: int,  #928 (line in Coconut source)
        failingTestCase: T.List[str],  #929 (line in Coconut source)
        reason: str,  #930 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #931 (line in Coconut source)
        output: str,  #932 (line in Coconut source)
        usedSeed: int=0,  #933 (line in Coconut source)
        usedSize: int=0,  #934 (line in Coconut source)
        numDiscarded: int=0):  #935 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #926 (line in Coconut source)
    if not TYPE_CHECKING:  #926 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #926 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #926 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #926 (line in Coconut source)

class NoExpectedFailure(_coconut_union_Result, _coconut.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #938 (line in Coconut source)
    __slots__ = ()  #938 (line in Coconut source)
    _coconut_is_data = True  #938 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #938 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #938 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #938 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #938 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #938 (line in Coconut source)
    def __eq__(self, other):  #938 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #938 (line in Coconut source)
    def __hash__(self):  #938 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #938 (line in Coconut source)
    if not TYPE_CHECKING:  #938 (line in Coconut source)
        numTests: int  #938 (line in Coconut source)
        output: str  #938 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #938 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #938 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #938 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #938 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #938 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #938 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #938 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #938 (line in Coconut source)


if TYPE_CHECKING:  #911 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = Success | GaveUp | Failure | NoExpectedFailure  #911 (line in Coconut source)
else:  #911 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #911 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #911 (line in Coconut source)
    Result = _coconut_union_Result  #911 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #941 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #944 (line in Coconut source)
    return (isinstance)(result, Success)  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #941 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #948 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #948 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #952 (line in Coconut source)
    _coconut_where_steps_0 = (  #954 (line in Coconut source)
        (list)(  #958 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()), iterate(_first_failing_child, rose))), _coconut.slice(None,  #955 (line in Coconut source)
            max_shrinks + 1))))  #956 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #953 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #952 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #962 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #963 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #962 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #966 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #966 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #969 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #969 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #973 (line in Coconut source)
    return "".join(  #974 (line in Coconut source)
        ("\n" + str(round(100 * k / passed)) + "% " + name  #975 (line in Coconut source)
        for name, k in _by_frequency(labels)))  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #973 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #980 (line in Coconut source)
    return "".join(  #981 (line in Coconut source)
        (f"\n\n{name} ({total} in total):" + "".join(  #982 (line in Coconut source)
            (f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)))  #983 (line in Coconut source)
        for name, counts in tables.items()  #985 (line in Coconut source)
        for total in [sum(counts.values()),]))  #986 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #980 (line in Coconut source)


class _Run(_coconut.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #990 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #998 (line in Coconut source)

    __slots__ = ()  #990 (line in Coconut source)
    _coconut_is_data = True  #990 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #990 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #990 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #990 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #990 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #990 (line in Coconut source)
    def __eq__(self, other):  #990 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #990 (line in Coconut source)
    def __hash__(self):  #990 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #990 (line in Coconut source)
    if not TYPE_CHECKING:  #990 (line in Coconut source)
        passed: int  #990 (line in Coconut source)
        discarded: int  #990 (line in Coconut source)
        labels: T.Dict[str, int]  #990 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #990 (line in Coconut source)
        options: T.Dict[str, T.Any]  #990 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #990 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #990 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #990 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #990 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #990 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #990 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #990 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #990 (line in Coconut source)
    def __new__(cls,  #990 (line in Coconut source)
        passed: int=0,  #991 (line in Coconut source)
        discarded: int=0,  #992 (line in Coconut source)
        labels: T.Dict[str, int]={},  #993 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #994 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #995 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #996 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #990 (line in Coconut source)
    if not TYPE_CHECKING:  #990 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #990 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #990 (line in Coconut source)

    @_coconut_tco  #1000 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #1000 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #1000 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #1000 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #1003 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #1003 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #1007 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #1011 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #1012 (line in Coconut source)
    _coconut_where_failed_0 = ident(  #1013 (line in Coconut source)
        _coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #1014 (line in Coconut source)
    _coconut_where_shown_0 = _shown_args(_coconut_where_failed_0)  #1016 (line in Coconut source)
    _coconut_where_reason_0 = ((  #1017 (line in Coconut source)
        "Falsified"  #1018 (line in Coconut source)
        if _coconut_where_failed_0.error is None  #1019 (line in Coconut source)
        else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if  #1020 (line in Coconut source)
        (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #1017 (line in Coconut source)
    _coconut_where_output_0 = (  #1022 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #1023 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #1024 (line in Coconut source)
        + "".join(("\n" + line for line in _coconut_where_shown_0 + list(_coconut_where_failed_0.messages))))  #1025 (line in Coconut source)


    # Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #1008 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, _coconut_where_shown_0, _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #1009 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #1007 (line in Coconut source)


class Confidence(_coconut.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #1032 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #1037 (line in Coconut source)


    __slots__ = ()  #1032 (line in Coconut source)
    _coconut_is_data = True  #1032 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #1032 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1032 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1032 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1032 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1032 (line in Coconut source)
    def __eq__(self, other):  #1032 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1032 (line in Coconut source)
    def __hash__(self):  #1032 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1032 (line in Coconut source)
    if not TYPE_CHECKING:  #1032 (line in Coconut source)
        certainty: int  #1032 (line in Coconut source)
        tolerance: float  #1032 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1032 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1032 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1032 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1032 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1032 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #1032 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1032 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #1032 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #1040 (line in Coconut source)


class _Coverage(_coconut.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #1043 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #1044 (line in Coconut source)

    __slots__ = ()  #1043 (line in Coconut source)
    _coconut_is_data = True  #1043 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #1043 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1043 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1043 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1043 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1043 (line in Coconut source)
    def __eq__(self, other):  #1043 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1043 (line in Coconut source)
    def __hash__(self):  #1043 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1043 (line in Coconut source)
    if not TYPE_CHECKING:  #1043 (line in Coconut source)
        what: str  #1043 (line in Coconut source)
        count: int  #1043 (line in Coconut source)
        total: int  #1043 (line in Coconut source)
        wanted: float  #1043 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1043 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1043 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1043 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1043 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1043 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #1043 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1043 (line in Coconut source)

    def bound(self, p: float) -> float:  #1046 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #1047 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #1051 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #1052 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #1053 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (  #1048 (line in Coconut source)
            1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #1049 (line in Coconut source)


    def warning(  #1055 (line in Coconut source)
        self  #1056 (line in Coconut source)
        ) -> str:  #1057 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #1057 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #1055 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #1060 (line in Coconut source)
    return [  #1061 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #1062 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #1063 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #1064 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #1065 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #1060 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #1069 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #1070 (line in Coconut source)
    return "".join(  #1071 (line in Coconut source)
        ("\n" + c.warning()  #1072 (line in Coconut source)
        for c in _coverage(run)  #1073 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100))  #1074 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #1069 (line in Coconut source)


@_coconut_tco  #1078 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #1078 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #1082 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #1078 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100  #1079 (line in Coconut source)
        for c in _coverage(run)))  #1080 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #1078 (line in Coconut source)


def _passed(run: _Run) -> Result:  #1085 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #1086 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(  #1096 (line in Coconut source)
        ("\n" + c.warning()  #1097 (line in Coconut source)
        for c in _coverage(run)  #1098 (line in Coconut source)
        if c.count < c.total * c.wanted / 100))  #1099 (line in Coconut source)


    return Success(  #1087 (line in Coconut source)
        run.passed,  #1088 (line in Coconut source)
        dict(run.labels),  #1089 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #1090 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #1091 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #1092 (line in Coconut source)
        run.discarded,  #1093 (line in Coconut source)
        run.tables)  #1094 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #1085 (line in Coconut source)


if TYPE_CHECKING:  #1103 (line in Coconut source)
    @_coconut_tco  #1103 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #1103 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1103 (line in Coconut source)

        if not run.options.get("expect", True):  #1106 (line in Coconut source)
            return run.finish(  #1106 (line in Coconut source)
                NoExpectedFailure(  #1107 (line in Coconut source)
                    run.passed,  #1108 (line in Coconut source)
                    f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1109 (line in Coconut source)
        if "checkCoverage" not in run.options:  #1112 (line in Coconut source)
            return run.finish(_passed(run))  #1112 (line in Coconut source)
        if _not_covered(run):  #1113 (line in Coconut source)
            return run.finish(  #1113 (line in Coconut source)
                Failure(  #1114 (line in Coconut source)
                    run.passed,  #1115 (line in Coconut source)
                    0, [],  #1116 (line in Coconut source)
                    "Insufficient coverage",  #1118 (line in Coconut source)
                    None,  #1119 (line in Coconut source)
                    f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1120 (line in Coconut source)
                        run)))  #1121 (line in Coconut source)
        _coconut_case_run_0 = _coconut_sentinel  #1125 (line in Coconut source)
        if _surely_covered(_coconut_case_run_0):  #1125 (line in Coconut source)
            return _coconut_case_run_0.finish(_passed(_coconut_case_run_0))  #1125 (line in Coconut source)
        # until it's sure either way, keep doubling the number of tests
        _coconut_case_run_1 = _coconut_sentinel  #1127 (line in Coconut source)
        return _coconut_case_run_1._replace(options=_coconut_case_run_1.options | {"maxSuccess": 2 * _coconut_case_run_1.passed})  #1127 (line in Coconut source)


else:  #1103 (line in Coconut source)
    @_coconut_tco  #1103 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #1103 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1103 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1103 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1103 (line in Coconut source)
        if not _coconut_match_check_4:  #1106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1106 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1106 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_42  #1106 (line in Coconut source)
                if not _coconut_match_kwargs:  #1106 (line in Coconut source)
                    _coconut_match_check_4 = True  #1106 (line in Coconut source)
            if _coconut_match_check_4:  #1106 (line in Coconut source)
                run = _coconut_match_set_name_run  #1106 (line in Coconut source)
                if not run.options.get("expect", True):  #1106 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1106 (line in Coconut source)
                        NoExpectedFailure(  #1107 (line in Coconut source)
                            run.passed,  #1108 (line in Coconut source)
                            f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1109 (line in Coconut source)
                else:  #1106 (line in Coconut source)
                    _coconut_match_check_4 = False  #1106 (line in Coconut source)

        if not _coconut_match_check_4:  #1112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1112 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1112 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_43  #1112 (line in Coconut source)
                if not _coconut_match_kwargs:  #1112 (line in Coconut source)
                    _coconut_match_check_4 = True  #1112 (line in Coconut source)
            if _coconut_match_check_4:  #1112 (line in Coconut source)
                run = _coconut_match_set_name_run  #1112 (line in Coconut source)
                if "checkCoverage" not in run.options:  #1112 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1112 (line in Coconut source)
                else:  #1112 (line in Coconut source)
                    _coconut_match_check_4 = False  #1112 (line in Coconut source)

        if not _coconut_match_check_4:  #1113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1113 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1113 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #1113 (line in Coconut source)
                if not _coconut_match_kwargs:  #1113 (line in Coconut source)
                    _coconut_match_check_4 = True  #1113 (line in Coconut source)
            if _coconut_match_check_4:  #1113 (line in Coconut source)
                run = _coconut_match_set_name_run  #1113 (line in Coconut source)
                if _not_covered(run):  #1113 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1113 (line in Coconut source)
                        Failure(  #1114 (line in Coconut source)
                            run.passed,  #1115 (line in Coconut source)
                            0, [],  #1116 (line in Coconut source)
                            "Insufficient coverage",  #1118 (line in Coconut source)
                            None,  #1119 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1120 (line in Coconut source)
                                run)))  #1121 (line in Coconut source)
                else:  #1113 (line in Coconut source)
                    _coconut_match_check_4 = False  #1113 (line in Coconut source)

        if not _coconut_match_check_4:  #1125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1125 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1125 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_45  #1125 (line in Coconut source)
                if not _coconut_match_kwargs:  #1125 (line in Coconut source)
                    _coconut_match_check_4 = True  #1125 (line in Coconut source)
            if _coconut_match_check_4:  #1125 (line in Coconut source)
                run = _coconut_match_set_name_run  #1125 (line in Coconut source)
                if _surely_covered(run):  #1125 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1125 (line in Coconut source)

                else:  #1125 (line in Coconut source)
                    _coconut_match_check_4 = False  #1125 (line in Coconut source)

        if not _coconut_match_check_4:  #1127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1127 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1127 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_46  #1127 (line in Coconut source)
                if not _coconut_match_kwargs:  #1127 (line in Coconut source)
                    _coconut_match_check_4 = True  #1127 (line in Coconut source)
            if _coconut_match_check_4:  #1127 (line in Coconut source)
                run = _coconut_match_set_name_run  #1127 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #1127 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed', _coconut_match_args, _coconut_match_kwargs)  #1103 (line in Coconut source)




if TYPE_CHECKING:  #1130 (line in Coconut source)
    @_coconut_tco  #1130 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #1130 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1130 (line in Coconut source)

        if run.passed >= run.options["maxSuccess"]:  #1133 (line in Coconut source)
            return _enough_passed(run)  #1133 (line in Coconut source)
        if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1138 (line in Coconut source)
            return run.finish(  #1139 (line in Coconut source)
                GaveUp(  #1140 (line in Coconut source)
                    run.passed,  #1141 (line in Coconut source)
                    run.discarded,  #1142 (line in Coconut source)
                    "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1143 (line in Coconut source)
                        run.discarded  #1144 (line in Coconut source)
                    ) + " discarded tests."))  #1145 (line in Coconut source)
        max_size = run.options["maxSize"]  #1149 (line in Coconut source)
        size = min(  #1150 (line in Coconut source)
            max_size,  #1151 (line in Coconut source)
            (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1152 (line in Coconut source)
        first = run.passed == run.discarded == 0  #1154 (line in Coconut source)
        used_seed, used_size = (  #1155 (line in Coconut source)
            run.options["replay"]  #1156 (line in Coconut source)
            if first and run.options["replay"]  #1157 (line in Coconut source)
            else (rng.getrandbits(64), size))  #1158 (line in Coconut source)
        rose = p.rose(used_size, _random.Random(used_seed))  #1160 (line in Coconut source)
        return _after_test(  #1161 (line in Coconut source)
            rose,  #1162 (line in Coconut source)
            used_seed,  #1163 (line in Coconut source)
            used_size,  #1164 (line in Coconut source)
            run._replace(options=run.options | rose.outcome.options))  #1165 (line in Coconut source)


else:  #1130 (line in Coconut source)
    @_coconut_tco  #1130 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #1130 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1130 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1130 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1130 (line in Coconut source)
        if not _coconut_match_check_5:  #1133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1133 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1133 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1133 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_47  #1133 (line in Coconut source)
                if not _coconut_match_kwargs:  #1133 (line in Coconut source)
                    _coconut_match_check_5 = True  #1133 (line in Coconut source)
            if _coconut_match_check_5:  #1133 (line in Coconut source)
                run = _coconut_match_set_name_run  #1133 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #1133 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #1133 (line in Coconut source)
                else:  #1133 (line in Coconut source)
                    _coconut_match_check_5 = False  #1133 (line in Coconut source)

        if not _coconut_match_check_5:  #1134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1134 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1134 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1134 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_48  #1134 (line in Coconut source)
                if not _coconut_match_kwargs:  #1134 (line in Coconut source)
                    _coconut_match_check_5 = True  #1134 (line in Coconut source)
            if _coconut_match_check_5:  #1134 (line in Coconut source)
                run = _coconut_match_set_name_run  #1134 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1138 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1139 (line in Coconut source)
                        GaveUp(  #1140 (line in Coconut source)
                            run.passed,  #1141 (line in Coconut source)
                            run.discarded,  #1142 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1143 (line in Coconut source)
                                run.discarded  #1144 (line in Coconut source)
                            ) + " discarded tests."))  #1145 (line in Coconut source)
                else:  #1138 (line in Coconut source)
                    _coconut_match_check_5 = False  #1134 (line in Coconut source)

        if not _coconut_match_check_5:  #1148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1148 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #1148 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1148 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1148 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_49  #1148 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_50  #1148 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_51  #1148 (line in Coconut source)
                if not _coconut_match_kwargs:  #1148 (line in Coconut source)
                    _coconut_match_check_5 = True  #1148 (line in Coconut source)
            if _coconut_match_check_5:  #1148 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #1148 (line in Coconut source)
                p = _coconut_match_set_name_p  #1148 (line in Coconut source)
                run = _coconut_match_set_name_run  #1148 (line in Coconut source)

                max_size = run.options["maxSize"]  #1149 (line in Coconut source)
                size = min(  #1150 (line in Coconut source)
                    max_size,  #1151 (line in Coconut source)
                    (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1152 (line in Coconut source)
                first = run.passed == run.discarded == 0  #1154 (line in Coconut source)
                used_seed, used_size = (  #1155 (line in Coconut source)
                    run.options["replay"]  #1156 (line in Coconut source)
                    if first and run.options["replay"]  #1157 (line in Coconut source)
                    else (rng.getrandbits(64), size))  #1158 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #1160 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(  #1161 (line in Coconut source)
                    rose,  #1162 (line in Coconut source)
                    used_seed,  #1163 (line in Coconut source)
                    used_size,  #1164 (line in Coconut source)
                    run._replace(options=run.options | rose.outcome.options))  #1165 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once', _coconut_match_args, _coconut_match_kwargs)  #1130 (line in Coconut source)




@_coconut_tco  #1169 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #1169 (line in Coconut source)
    outcome = rose.outcome  #1170 (line in Coconut source)
    if run.options.get("verbose"):  #1171 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[  #1172 (line in Coconut source)
            outcome.ok]  #1173 (line in Coconut source)
        _builtins.print(  #1175 (line in Coconut source)
            shown + ":" + "".join(("\n" + line for line in _shown_args(outcome))) + "\n")  #1176 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #1178 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1179 (line in Coconut source)
    if TYPE_CHECKING:  #1179 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1179 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #1179 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1179 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1179 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #1179 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1180 (line in Coconut source)
        if TYPE_CHECKING:  #1180 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1180 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #1180 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1180 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1180 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #1180 (line in Coconut source)
                passed=run.passed + 1,  #1181 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #1182 (line in Coconut source)
                tables=reduce(  #1183 (line in Coconut source)
                    lambda tables, table: tables | {  #1184 (line in Coconut source)
                        table[0]: _tally(tables.get(table[0], {}), table[1])},  #1185 (line in Coconut source)
                    outcome.tables,  #1187 (line in Coconut source)
                    run.tables))  #1188 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1191 (line in Coconut source)
        if TYPE_CHECKING:  #1191 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1191 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1191 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1191 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1191 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1191 (line in Coconut source)
            if TYPE_CHECKING:  #1191 (line in Coconut source)
                assert not run.options.get("expect", True)  #1191 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1191 (line in Coconut source)
                Success(  #1192 (line in Coconut source)
                    run.passed + 1, {},  #1193 (line in Coconut source)
                    f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).",  #1195 (line in Coconut source)
                    run.discarded))  #1196 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #1169 (line in Coconut source)


def _check(args: Args, prop: T.Any) -> Result:  #1202 (line in Coconut source)
    return ((T.cast)(Result,  #1210 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1207 (line in Coconut source)
        iterate(  #1203 (line in Coconut source)
            _coconut_partial(_test_once, _random.Random(args.seed), property(prop)),  #1204 (line in Coconut source)
            _Run(options=args._asdict())))), (0)))  #1205 (line in Coconut source)
        .result))  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1202 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1214 (line in Coconut source)
    return ident(  #1215 (line in Coconut source)
        result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1214 (line in Coconut source)


@_coconut_tco  #1220 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1220 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1223 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1220 (line in Coconut source)


@_coconut_tco  #1227 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1227 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1230 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1227 (line in Coconut source)


@_coconut_tco  #1234 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1234 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1237 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1234 (line in Coconut source)


@_coconut_tco  #1241 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1241 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1246 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1241 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1250 (line in Coconut source)
    result = _check(args, prop)  #1251 (line in Coconut source)
    if not isSuccess(result):  #1252 (line in Coconut source)
        raise AssertionError(result.output)  #1253 (line in Coconut source)
    return ()  #1254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1250 (line in Coconut source)


@_coconut_tco  #1257 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1257 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1262 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1263 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1257 (line in Coconut source)


chooseInt = choose  #1270 (line in Coconut source)
chooseInteger = choose  #1271 (line in Coconut source)
chooseBoundedIntegral = choose  #1272 (line in Coconut source)


@_coconut_tco  #1275 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1275 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1278 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1279 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1275 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1283 (line in Coconut source)

def chooseAny(tp: TypeForm[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #1283 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1287 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1288 (line in Coconut source)
    from prelude.System.Random import random  #1288 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1283 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1292 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_A_25]:  #1292 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1297 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1292 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1301 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1301 (line in Coconut source)

@_coconut_tco  #1305 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_26], func: _coconut.typing.Callable[[_coconut_typevar_A_26], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1301 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1305 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1306 (line in Coconut source)
        return bool(m)  #1306 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1306 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(  #1306 (line in Coconut source)
        lambda m: T.cast(T.Any, m).x,  #1307 (line in Coconut source)
        suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1301 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1311 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1311 (line in Coconut source)


@_coconut_tco  #1315 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1315 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1319 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1315 (line in Coconut source)


@_coconut_tco  #1323 (line in Coconut source)
def applyArbitrary3(  #1323 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1324 (line in Coconut source)
    a: T.Any,  #1325 (line in Coconut source)
    b: T.Any,  #1326 (line in Coconut source)
    c: T.Any  #1327 (line in Coconut source)
    ) -> Gen[T.Any]:  #1328 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1331 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1323 (line in Coconut source)


@_coconut_tco  #1335 (line in Coconut source)
def applyArbitrary4(  #1335 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #1336 (line in Coconut source)
    a: T.Any,  #1337 (line in Coconut source)
    b: T.Any,  #1338 (line in Coconut source)
    c: T.Any,  #1339 (line in Coconut source)
    d: T.Any  #1340 (line in Coconut source)
    ) -> Gen[T.Any]:  #1341 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1344 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1335 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1348 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_27]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_27]]:  #1348 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1352 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1348 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1356 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_28], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #1356 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1358 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1356 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1361 (line in Coconut source)

@_coconut_tco  #1364 (line in Coconut source)
def infiniteList(tp: TypeForm[_coconut_typevar_A_29]=int) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_29]]:  #1361 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1364 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1361 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1368 (line in Coconut source)

@_coconut_tco  #1371 (line in Coconut source)
def orderedList(tp: TypeForm[_coconut_typevar_A_30]=int) -> Gen[T.List[_coconut_typevar_A_30]]:  #1368 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1371 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1372 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1368 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1376 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1376 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1379 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1379 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1382 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1385 (line in Coconut source)

@_coconut_tco  #1388 (line in Coconut source)
def arbitraryBoundedEnum(tp: TypeForm[_coconut_typevar_A_31]) -> Gen[_coconut_typevar_A_31]:  #1385 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1388 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1385 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", bound='int', infer_variance=True)  #1392 (line in Coconut source)

@_coconut_tco  #1396 (line in Coconut source)
def arbitraryBoundedIntegral(tp: type[_coconut_typevar_A_32]) -> Gen[_coconut_typevar_A_32]:  #1392 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1396 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1392 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1400 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1400 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1400 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat(  #1404 (line in Coconut source)
    (fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1404 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1409 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1409 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1412 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1418 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1421 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1424 (line in Coconut source)
    return []  #1425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1421 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1428 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1428 (line in Coconut source)

@_coconut_tco  #1432 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_33], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut.typing.Iterable[_coconut_typevar_A_33]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1428 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1432 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1428 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1436 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1436 (line in Coconut source)

@_coconut_tco  #1440 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[_coconut_typevar_A_34], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_34], tp: TypeForm[_coconut_typevar_A_34], x: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #1436 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1440 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1436 (line in Coconut source)


@_coconut_tco  #1444 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1444 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1447 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1444 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1451 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1455 (line in Coconut source)
    return (  #1456 (line in Coconut source)
        (list)(  #1459 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1458 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1457 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1451 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1466 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1466 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_35, _coconut_typevar_B_4]):  #1466 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1473 (line in Coconut source)

    def __init__(  #1475 (line in Coconut source)
        self,  #1476 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1477 (line in Coconut source)
        default: T.Any,  #1478 (line in Coconut source)
        result_type: T.Any,  #1479 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None  #1480 (line in Coconut source)
        ) -> None:  #1481 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1482 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1483 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1484 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1485 (line in Coconut source)


    @classmethod  #1487 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1488 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1497 (line in Coconut source)

        return Gen(  #1489 (line in Coconut source)
            lambda n, r: Fun({},  #1490 (line in Coconut source)
                _coconut_where_results_0.run(0, r),  #1492 (line in Coconut source)
                result_type,  #1493 (line in Coconut source)
                _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1494 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1499 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1500 (line in Coconut source)
        if key not in self._known:  #1501 (line in Coconut source)
            if self._choose is None:  #1502 (line in Coconut source)
                return self._default  #1503 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1504 (line in Coconut source)
        return self._known[key][1]  #1505 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]]:  #1507 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1508 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #1509 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1510 (line in Coconut source)
            lambda: (  #1511 (line in Coconut source)
                self._with(dict(entries), self._default)  #1512 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1513 (line in Coconut source)
            lambda: (  #1515 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1516 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1517 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1518 (line in Coconut source)
            lambda: (  #1520 (line in Coconut source)
                self._with(self._known, z)  #1521 (line in Coconut source)
                for z in shrink(self._result_type, self._default))))))  #1522 (line in Coconut source)


    def _with(  #1526 (line in Coconut source)
        self,  #1527 (line in Coconut source)
        known: T.Mapping[str, T.Any],  #1528 (line in Coconut source)
        default: T.Any) -> Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]:  #1529 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1530 (line in Coconut source)


    def __show__(self) -> str:  #1532 (line in Coconut source)
        return "{" + "".join((key + "->" + show(y) + ", " for key, (_, y) in self._known.items())) + "_->" + show(  #1533 (line in Coconut source)
            self._default  #1534 (line in Coconut source)
            ) + "}"  #1535 (line in Coconut source)


    @_coconut_tco  #1537 (line in Coconut source)
    def __repr__(self) -> str:  #1537 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1537 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1537 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1540 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1540 (line in Coconut source)


@_coconut_tco  #1544 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1544 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1548 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1544 (line in Coconut source)


@_coconut_tco  #1552 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1552 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1555 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1552 (line in Coconut source)


@_coconut_tco  #1559 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1559 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1562 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1563 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1559 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1569 (line in Coconut source)
if TYPE_CHECKING:  #1569 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_36'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #1569 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1569 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_36'):  #1569 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1569 (line in Coconut source)
        @_coconut.property  #1569 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_36':  #1569 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1569 (line in Coconut source)
else:  #1569 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_36')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #1569 (line in Coconut source)
        __slots__ = ()  #1569 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #1569 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1572 (line in Coconut source)

    __slots__ = ()  #1569 (line in Coconut source)
    _coconut_is_data = True  #1569 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1569 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1569 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1569 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1569 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1569 (line in Coconut source)
    def __eq__(self, other):  #1569 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1569 (line in Coconut source)
    def __hash__(self):  #1569 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1569 (line in Coconut source)
    if not TYPE_CHECKING:  #1569 (line in Coconut source)
        getNegative: _coconut_typevar_A_36  #1569 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1569 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1569 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1569 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1569 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1569 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1569 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1569 (line in Coconut source)

    @classmethod  #1574 (line in Coconut source)
    @_coconut_tco  #1575 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1575 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1576 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1578 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, T.cast(T.Any, self.getNegative)) if y < 0)  #1579 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1579 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #1582 (line in Coconut source)
if TYPE_CHECKING:  #1582 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_37'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_37]):  #1582 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1582 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_37'):  #1582 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1582 (line in Coconut source)
        @_coconut.property  #1582 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_37':  #1582 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1582 (line in Coconut source)
else:  #1582 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_37')]), _coconut.typing.Generic[_coconut_typevar_A_37]):  #1582 (line in Coconut source)
        __slots__ = ()  #1582 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_37], _coconut.typing.Generic[_coconut_typevar_A_37]):  #1582 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1585 (line in Coconut source)

    __slots__ = ()  #1582 (line in Coconut source)
    _coconut_is_data = True  #1582 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1582 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1582 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1582 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1582 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1582 (line in Coconut source)
    def __eq__(self, other):  #1582 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1582 (line in Coconut source)
    def __hash__(self):  #1582 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1582 (line in Coconut source)
    if not TYPE_CHECKING:  #1582 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_37  #1582 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1582 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1582 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1582 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1582 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1582 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1582 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1582 (line in Coconut source)

    @classmethod  #1587 (line in Coconut source)
    @_coconut_tco  #1588 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1588 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1589 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1591 (line in Coconut source)
        return (NonPositive(y)  #1592 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonPositive))  #1593 (line in Coconut source)
            if y <= 0)  #1594 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1591 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #1598 (line in Coconut source)
if TYPE_CHECKING:  #1598 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_38'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_38]):  #1598 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1598 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_38'):  #1598 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1598 (line in Coconut source)
        @_coconut.property  #1598 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_38':  #1598 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1598 (line in Coconut source)
else:  #1598 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_38')]), _coconut.typing.Generic[_coconut_typevar_A_38]):  #1598 (line in Coconut source)
        __slots__ = ()  #1598 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_38], _coconut.typing.Generic[_coconut_typevar_A_38]):  #1598 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1602 (line in Coconut source)

    __slots__ = ()  #1598 (line in Coconut source)
    _coconut_is_data = True  #1598 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1598 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1598 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1598 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1598 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1598 (line in Coconut source)
    def __eq__(self, other):  #1598 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1598 (line in Coconut source)
    def __hash__(self):  #1598 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1598 (line in Coconut source)
    if not TYPE_CHECKING:  #1598 (line in Coconut source)
        getBlind: _coconut_typevar_A_38  #1598 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1598 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1598 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1598 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1598 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1598 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1598 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1598 (line in Coconut source)

    @classmethod  #1604 (line in Coconut source)
    @_coconut_tco  #1605 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1605 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1605 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1607 (line in Coconut source)
        return []  #1607 (line in Coconut source)


    def __show__(self) -> str:  #1609 (line in Coconut source)
        return "(*)"  #1609 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1609 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #1612 (line in Coconut source)
if TYPE_CHECKING:  #1612 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_39'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_39]):  #1612 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1612 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_39'):  #1612 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1612 (line in Coconut source)
        @_coconut.property  #1612 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_39':  #1612 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1612 (line in Coconut source)
else:  #1612 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_39')]), _coconut.typing.Generic[_coconut_typevar_A_39]):  #1612 (line in Coconut source)
        __slots__ = ()  #1612 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_39], _coconut.typing.Generic[_coconut_typevar_A_39]):  #1612 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1616 (line in Coconut source)

    __slots__ = ()  #1612 (line in Coconut source)
    _coconut_is_data = True  #1612 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1612 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1612 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1612 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1612 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1612 (line in Coconut source)
    def __eq__(self, other):  #1612 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1612 (line in Coconut source)
    def __hash__(self):  #1612 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1612 (line in Coconut source)
    if not TYPE_CHECKING:  #1612 (line in Coconut source)
        getFixed: _coconut_typevar_A_39  #1612 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1612 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1612 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1612 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1612 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1612 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1612 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1612 (line in Coconut source)

    @classmethod  #1618 (line in Coconut source)
    @_coconut_tco  #1619 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1619 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1619 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1621 (line in Coconut source)
        return []  #1621 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1621 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #1624 (line in Coconut source)
if TYPE_CHECKING:  #1624 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_40]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_40]):  #1624 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1624 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_40]'):  #1624 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1624 (line in Coconut source)
        @_coconut.property  #1624 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_40]':  #1624 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1624 (line in Coconut source)
else:  #1624 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_40]')]), _coconut.typing.Generic[_coconut_typevar_A_40]):  #1624 (line in Coconut source)
        __slots__ = ()  #1624 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_40], _coconut.typing.Generic[_coconut_typevar_A_40]):  #1624 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1627 (line in Coconut source)

    __slots__ = ()  #1624 (line in Coconut source)
    _coconut_is_data = True  #1624 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1624 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1624 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1624 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1624 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1624 (line in Coconut source)
    def __eq__(self, other):  #1624 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1624 (line in Coconut source)
    def __hash__(self):  #1624 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1624 (line in Coconut source)
    if not TYPE_CHECKING:  #1624 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_40]  #1624 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1624 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1624 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1624 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1624 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1624 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1624 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1624 (line in Coconut source)

    @classmethod  #1629 (line in Coconut source)
    @_coconut_tco  #1630 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1630 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1630 (line in Coconut source)
            OrderedList,  #1631 (line in Coconut source)
            orderedList(tp))  #1630 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1634 (line in Coconut source)
        return (OrderedList(ys)  #1635 (line in Coconut source)
            for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered)  #1636 (line in Coconut source)
            if ys == sorted(ys))  #1637 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1634 (line in Coconut source)

SortedList = OrderedList  #1641 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #1644 (line in Coconut source)
if TYPE_CHECKING:  #1644 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_41'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_41]):  #1644 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1644 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_41'):  #1644 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1644 (line in Coconut source)
        @_coconut.property  #1644 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_41':  #1644 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1644 (line in Coconut source)
else:  #1644 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_41')]), _coconut.typing.Generic[_coconut_typevar_A_41]):  #1644 (line in Coconut source)
        __slots__ = ()  #1644 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_41], _coconut.typing.Generic[_coconut_typevar_A_41]):  #1644 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1648 (line in Coconut source)

    __slots__ = ()  #1644 (line in Coconut source)
    _coconut_is_data = True  #1644 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1644 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1644 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1644 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1644 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1644 (line in Coconut source)
    def __eq__(self, other):  #1644 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1644 (line in Coconut source)
    def __hash__(self):  #1644 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1644 (line in Coconut source)
    if not TYPE_CHECKING:  #1644 (line in Coconut source)
        getLarge: _coconut_typevar_A_41  #1644 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1644 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1644 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1644 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1644 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1644 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1644 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1644 (line in Coconut source)

    @classmethod  #1650 (line in Coconut source)
    @_coconut_tco  #1651 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1651 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1651 (line in Coconut source)
            Large,  #1652 (line in Coconut source)
            choose((-(2**63), 2**63 - 1)))  #1651 (line in Coconut source)


    @_coconut_tco  #1655 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1655 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1656 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1655 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #1660 (line in Coconut source)
if TYPE_CHECKING:  #1660 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_42'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_42]):  #1660 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1660 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_42'):  #1660 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1660 (line in Coconut source)
        @_coconut.property  #1660 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_42':  #1660 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1660 (line in Coconut source)
else:  #1660 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_42')]), _coconut.typing.Generic[_coconut_typevar_A_42]):  #1660 (line in Coconut source)
        __slots__ = ()  #1660 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_42], _coconut.typing.Generic[_coconut_typevar_A_42]):  #1660 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1664 (line in Coconut source)

    __slots__ = ()  #1660 (line in Coconut source)
    _coconut_is_data = True  #1660 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1660 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1660 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1660 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1660 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1660 (line in Coconut source)
    def __eq__(self, other):  #1660 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1660 (line in Coconut source)
    def __hash__(self):  #1660 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1660 (line in Coconut source)
    if not TYPE_CHECKING:  #1660 (line in Coconut source)
        getSmall: _coconut_typevar_A_42  #1660 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1660 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1660 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1660 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1660 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1660 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1660 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1660 (line in Coconut source)

    @classmethod  #1666 (line in Coconut source)
    @_coconut_tco  #1667 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1667 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1667 (line in Coconut source)


    @_coconut_tco  #1669 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1669 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1670 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1669 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #1674 (line in Coconut source)
if TYPE_CHECKING:  #1674 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_43'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_43]):  #1674 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1674 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_43'):  #1674 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1674 (line in Coconut source)
        @_coconut.property  #1674 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_43':  #1674 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1674 (line in Coconut source)
else:  #1674 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_43')]), _coconut.typing.Generic[_coconut_typevar_A_43]):  #1674 (line in Coconut source)
        __slots__ = ()  #1674 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_43], _coconut.typing.Generic[_coconut_typevar_A_43]):  #1674 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1678 (line in Coconut source)

    __slots__ = ()  #1674 (line in Coconut source)
    _coconut_is_data = True  #1674 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1674 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1674 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1674 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1674 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1674 (line in Coconut source)
    def __eq__(self, other):  #1674 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1674 (line in Coconut source)
    def __hash__(self):  #1674 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1674 (line in Coconut source)
    if not TYPE_CHECKING:  #1674 (line in Coconut source)
        getShrink2: _coconut_typevar_A_43  #1674 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1674 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1674 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1674 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1674 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1674 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1674 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1674 (line in Coconut source)

    @classmethod  #1680 (line in Coconut source)
    @_coconut_tco  #1681 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1681 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1681 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1683 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1684 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1684 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #1687 (line in Coconut source)
if TYPE_CHECKING:  #1687 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_44]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #1687 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1687 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_44]', shown: 'int'):  #1687 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1687 (line in Coconut source)
        @_coconut.property  #1687 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_44]':  #1687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1687 (line in Coconut source)
        @_coconut.property  #1687 (line in Coconut source)
        def shown(self) -> 'int':  #1687 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1687 (line in Coconut source)
else:  #1687 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_44]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #1687 (line in Coconut source)
        __slots__ = ()  #1687 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #1687 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1691 (line in Coconut source)

    __slots__ = ()  #1687 (line in Coconut source)
    _coconut_is_data = True  #1687 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1687 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1687 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1687 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1687 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1687 (line in Coconut source)
    def __eq__(self, other):  #1687 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1687 (line in Coconut source)
    def __hash__(self):  #1687 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1687 (line in Coconut source)
    if not TYPE_CHECKING:  #1687 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44]  #1687 (line in Coconut source)
        shown: int  #1687 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1687 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1687 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1687 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1687 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1687 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1687 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1687 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44], shown: int=10):  #1687 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1687 (line in Coconut source)
    if not TYPE_CHECKING:  #1687 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1687 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1687 (line in Coconut source)

    @classmethod  #1693 (line in Coconut source)
    @_coconut_tco  #1694 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1694 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1694 (line in Coconut source)
            InfiniteList,  #1695 (line in Coconut source)
            infiniteList(tp))  #1694 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1698 (line in Coconut source)
        return []  #1698 (line in Coconut source)


    def __show__(self) -> str:  #1700 (line in Coconut source)
        return (show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ...")  #1701 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1700 (line in Coconut source)

class ASCIIString(_coconut.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1705 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1708 (line in Coconut source)

    __slots__ = ()  #1705 (line in Coconut source)
    _coconut_is_data = True  #1705 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1705 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1705 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1705 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1705 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1705 (line in Coconut source)
    def __eq__(self, other):  #1705 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1705 (line in Coconut source)
    def __hash__(self):  #1705 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1705 (line in Coconut source)
    if not TYPE_CHECKING:  #1705 (line in Coconut source)
        getASCIIString: str  #1705 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1705 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1705 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1705 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1705 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1705 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1705 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1705 (line in Coconut source)

    @classmethod  #1710 (line in Coconut source)
    @_coconut_tco  #1711 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1711 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1711 (line in Coconut source)
            _coconut_base_compose("".join, (ASCIIString, 0, False)),  #1712 (line in Coconut source)
            listOf(arbitraryASCIIChar))  #1711 (line in Coconut source)


    @_coconut_tco  #1715 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1715 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1716 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1715 (line in Coconut source)

class UnicodeString(_coconut.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1720 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1723 (line in Coconut source)

    __slots__ = ()  #1720 (line in Coconut source)
    _coconut_is_data = True  #1720 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1720 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1720 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1720 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1720 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1720 (line in Coconut source)
    def __eq__(self, other):  #1720 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1720 (line in Coconut source)
    def __hash__(self):  #1720 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1720 (line in Coconut source)
    if not TYPE_CHECKING:  #1720 (line in Coconut source)
        getUnicodeString: str  #1720 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1720 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1720 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1720 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1720 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1720 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1720 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1720 (line in Coconut source)

    @classmethod  #1725 (line in Coconut source)
    @_coconut_tco  #1726 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1726 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1726 (line in Coconut source)
            _coconut_base_compose("".join, (UnicodeString, 0, False)),  #1727 (line in Coconut source)
            listOf(arbitraryUnicodeChar))  #1726 (line in Coconut source)


    @_coconut_tco  #1730 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1730 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1731 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1730 (line in Coconut source)

class PrintableString(_coconut.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1735 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1738 (line in Coconut source)

    __slots__ = ()  #1735 (line in Coconut source)
    _coconut_is_data = True  #1735 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1735 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1735 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1735 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1735 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1735 (line in Coconut source)
    def __eq__(self, other):  #1735 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1735 (line in Coconut source)
    def __hash__(self):  #1735 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1735 (line in Coconut source)
    if not TYPE_CHECKING:  #1735 (line in Coconut source)
        getPrintableString: str  #1735 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1735 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1735 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1735 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1735 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1735 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1735 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1735 (line in Coconut source)

    @classmethod  #1740 (line in Coconut source)
    @_coconut_tco  #1741 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1741 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1741 (line in Coconut source)
            _coconut_base_compose("".join, (PrintableString, 0, False)),  #1742 (line in Coconut source)
            listOf(arbitraryPrintableChar))  #1741 (line in Coconut source)


    @_coconut_tco  #1745 (line in Coconut source)
    def __shrink__(  #1745 (line in Coconut source)
        self) -> _coconut.typing.Iterable[PrintableString]:  #1746 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1747 (line in Coconut source)
            PrintableString,  #1748 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1747 (line in Coconut source)


    # More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1745 (line in Coconut source)

def discard() -> T.NoReturn:  #1755 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1759 (line in Coconut source)
    raise Discard()  #1760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1755 (line in Coconut source)


@_coconut_tco  #1763 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1763 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1766 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1763 (line in Coconut source)


@_coconut_tco  #1770 (line in Coconut source)
def forAllShrinkBlind(  #1770 (line in Coconut source)
    gen: Gen,  #1771 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #1772 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #1773 (line in Coconut source)
    ) -> Property:  #1774 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1778 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1779 (line in Coconut source)
        lambda o: o._replace(args=o.args[1:]),  #1780 (line in Coconut source)
        forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1770 (line in Coconut source)


@_coconut_tco  #1785 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1785 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1788 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1785 (line in Coconut source)


@_coconut_tco  #1792 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1792 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1796 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1792 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1800 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1805 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1806 (line in Coconut source)
    return Property(  #1807 (line in Coconut source)
        lambda n, r: _call_rose(  #1808 (line in Coconut source)
            lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1800 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1814 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1818 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1814 (line in Coconut source)


idempotentIOProperty = ioProperty  #1822 (line in Coconut source)


@_coconut_tco  #1825 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1825 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1829 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1825 (line in Coconut source)


withNumTests = withMaxSuccess  #1833 (line in Coconut source)


@_coconut_tco  #1836 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1836 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1839 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1836 (line in Coconut source)


@_coconut_tco  #1843 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1843 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1846 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1843 (line in Coconut source)


@_coconut_tco  #1850 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1850 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1853 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1850 (line in Coconut source)


@_coconut_tco  #1857 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1857 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1861 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1857 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1865 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1868 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1865 (line in Coconut source)


@_coconut_tco  #1872 (line in Coconut source)
def _within(  #1872 (line in Coconut source)
    microseconds: int,  #1873 (line in Coconut source)
    prop: T.Any,  #1874 (line in Coconut source)
    late: _Rose,  #1875 (line in Coconut source)
    n: int,  #1876 (line in Coconut source)
    r: _random.Random  #1877 (line in Coconut source)
    ) -> _Rose:  #1878 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(  #1879 (line in Coconut source)
        late, ident,  #1880 (line in Coconut source)
        unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1872 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1884 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1889 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1890 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1884 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1895 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1899 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1895 (line in Coconut source)


@_coconut_tco  #1903 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1903 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1907 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1903 (line in Coconut source)


@_coconut_tco  #1911 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1911 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1915 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1911 (line in Coconut source)


@_coconut_tco  #1919 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1919 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1923 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1919 (line in Coconut source)


@_coconut_tco  #1927 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1927 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1928 (line in Coconut source)
        lambda o: o._replace(  #1929 (line in Coconut source)
            options=o.options | {"cover": o.options.get("cover", {}) | wanted}),  #1930 (line in Coconut source)
        prop)  #1932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1927 (line in Coconut source)


@_coconut_tco  #1936 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1936 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1941 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1936 (line in Coconut source)


@_coconut_tco  #1945 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1945 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1949 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1950 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1945 (line in Coconut source)


@_coconut_tco  #1953 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1953 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1956 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1953 (line in Coconut source)


@_coconut_tco  #1960 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1960 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1965 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1960 (line in Coconut source)


@_coconut_tco  #1969 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1969 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1973 (line in Coconut source)
    if x != y:  #1974 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #1974 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " == " + show(y), False)  #1974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1969 (line in Coconut source)


@_coconut_tco  #1977 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1977 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1980 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1977 (line in Coconut source)


@_coconut_tco  #1984 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1984 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1987 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1984 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #1991 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #1995 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #1996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #1991 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #2003 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #2004 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #2005 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #2006 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #2012 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #2012 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #2015 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #2016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #2012 (line in Coconut source)


@_coconut_tco  #2019 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #2019 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #2022 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #2023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #2019 (line in Coconut source)


@_coconut_tco  #2026 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #2026 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #2029 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #2030 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #2026 (line in Coconut source)


@_coconut_tco  #2033 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #2033 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #2037 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #2038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #2033 (line in Coconut source)


if TYPE_CHECKING:  #2041 (line in Coconut source)
    @_coconut_tco  #2041 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #2041 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #2041 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #2047 (line in Coconut source)
            _coconut_case_result_0 = result  #2047 (line in Coconut source)
            return quickCheckWith(  #2047 (line in Coconut source)
                stdArgs._replace(replay=(_coconut_case_result_0.usedSeed, _coconut_case_result_0.usedSize)), once(prop))  #2048 (line in Coconut source)
        return quickCheck(prop)  #2050 (line in Coconut source)


else:  #2041 (line in Coconut source)
    @_coconut_tco  #2041 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #2041 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #2041 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #2041 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #2041 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #2041 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #2041 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #2041 (line in Coconut source)
        if not _coconut_match_check_6:  #2047 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #2047 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2047 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #2047 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2047 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_52, Failure):  #2047 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_52  #2047 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_53  #2047 (line in Coconut source)
                    if not _coconut_match_kwargs:  #2047 (line in Coconut source)
                        _coconut_match_check_6 = True  #2047 (line in Coconut source)
            if _coconut_match_check_6:  #2047 (line in Coconut source)
                result = _coconut_match_set_name_result  #2047 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2047 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #2047 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #2048 (line in Coconut source)

        if not _coconut_match_check_6:  #2050 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #2050 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2050 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2050 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_54  #2050 (line in Coconut source)
                if not _coconut_match_kwargs:  #2050 (line in Coconut source)
                    _coconut_match_check_6 = True  #2050 (line in Coconut source)
            if _coconut_match_check_6:  #2050 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2050 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #2050 (line in Coconut source)



        if _coconut_match_check_6 is False:  #2041 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck', _coconut_match_args, _coconut_match_kwargs)  #2041 (line in Coconut source)




@_coconut_tco  #2053 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #2053 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #2056 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2057 (line in Coconut source)
        lambda: ident((),  #2058 (line in Coconut source)
            side_effect=lambda _: [  #2060 (line in Coconut source)
                _builtins.print(line)  #2061 (line in Coconut source)
                for line in _labelled_examples(args, property(prop))]))  #2062 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #2053 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #2068 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #2076 (line in Coconut source)
    _coconut_where_roses_2 = [  #2077 (line in Coconut source)
        prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1)  #2078 (line in Coconut source)
        for i in range(args.maxSuccess)]  #2079 (line in Coconut source)
    _coconut_where_examples_0 = {  #2081 (line in Coconut source)
        name: rose  #2082 (line in Coconut source)
        for rose in reversed(_coconut_where_roses_2)  #2083 (line in Coconut source)
        if rose.outcome.ok  #2084 (line in Coconut source)
        for name in rose.outcome.labels}  #2085 (line in Coconut source)


    return [  #2069 (line in Coconut source)
        f"*** Found example of {name}" + "".join(  #2070 (line in Coconut source)
            ("\n" + line for line in _shown_args(smallest.outcome))  #2071 (line in Coconut source)
        ) + "\n"  #2072 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #2073 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #2074 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #2068 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #2089 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #2090 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #2091 (line in Coconut source)
        return next(  #2096 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #2097 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #2096 (line in Coconut source)


    return (  #2091 (line in Coconut source)
        ((list)(  #2093 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()), iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1])  #2092 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #2089 (line in Coconut source)


@_coconut_tco  #2101 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #2101 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #2105 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #2106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #2101 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #2109 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #2114 (line in Coconut source)
    return [  #2115 (line in Coconut source)
        (name, property(x)) for name,  #2116 (line in Coconut source)
        x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #2117 (line in Coconut source)
        if name.startswith("prop_")]  #2118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #2109 (line in Coconut source)


@_coconut_tco  #2122 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2122 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #2127 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2128 (line in Coconut source)
        lambda: _builtins.all(  #2129 (line in Coconut source)
            [_check_named(args, name, prop) for name, prop in allProperties(module)]))  #2130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #2122 (line in Coconut source)


@_coconut_tco  #2135 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #2135 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #2136 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #2137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #2135 (line in Coconut source)


@_coconut_tco  #2140 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2140 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #2143 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2144 (line in Coconut source)
        lambda: _builtins.all([  #2145 (line in Coconut source)
                _check_named(args, name, verbose(prop))  #2147 (line in Coconut source)
                for name, prop in allProperties(module)]))  #2148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #2140 (line in Coconut source)


__all__ = [  #2154 (line in Coconut source)
    "Gen",  #2155 (line in Coconut source)
    "asGen",  #2156 (line in Coconut source)
    "choose",  #2157 (line in Coconut source)
    "elements",  #2158 (line in Coconut source)
    "oneof",  #2159 (line in Coconut source)
    "frequency",  #2160 (line in Coconut source)
    "sized",  #2161 (line in Coconut source)
    "getSize",  #2162 (line in Coconut source)
    "resize",  #2163 (line in Coconut source)
    "scale",  #2164 (line in Coconut source)
    "vectorOf",  #2165 (line in Coconut source)
    "listOf",  #2166 (line in Coconut source)
    "listOf1",  #2167 (line in Coconut source)
    "suchThat",  #2168 (line in Coconut source)
    "suchThatMaybe",  #2169 (line in Coconut source)
    "sublistOf",  #2170 (line in Coconut source)
    "shuffle",  #2171 (line in Coconut source)
    "generate",  #2172 (line in Coconut source)
    "sample_",  #2173 (line in Coconut source)
    "sample",  #2174 (line in Coconut source)
    "arbitrary",  #2175 (line in Coconut source)
    "vector",  #2176 (line in Coconut source)
    "shrinkIntegral",  #2177 (line in Coconut source)
    "shrinkList",  #2178 (line in Coconut source)
    "shrink",  #2179 (line in Coconut source)
    "Positive",  #2180 (line in Coconut source)
    "NonNegative",  #2181 (line in Coconut source)
    "NonZero",  #2182 (line in Coconut source)
    "NonEmptyList",  #2183 (line in Coconut source)
    "Property",  #2184 (line in Coconut source)
    "property",  #2185 (line in Coconut source)
    "forAllShrinkShow",  #2186 (line in Coconut source)
    "forAllShrink",  #2187 (line in Coconut source)
    "forAll",  #2188 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #2189 (line in Coconut source)
    "counterexample",  #2192 (line in Coconut source)
    "label",  #2193 (line in Coconut source)
    "collect",  #2194 (line in Coconut source)
    "classify",  #2195 (line in Coconut source)
    "noShrinking",  #2196 (line in Coconut source)
    "withMaxSuccess",  #2197 (line in Coconut source)
    "once",  #2198 (line in Coconut source)
    "conjoin",  #2199 (line in Coconut source)
    "disjoin",  #2200 (line in Coconut source)
    "Args",  #2201 (line in Coconut source)
    "stdArgs",  #2202 (line in Coconut source)
    "Result",  #2203 (line in Coconut source)
    "Success",  #2204 (line in Coconut source)
    "GaveUp",  #2205 (line in Coconut source)
    "Failure",  #2206 (line in Coconut source)
    "isSuccess",  #2207 (line in Coconut source)
    "quickCheckWithResult",  #2208 (line in Coconut source)
    "quickCheckResult",  #2209 (line in Coconut source)
    "quickCheckWith",  #2210 (line in Coconut source)
    "quickCheck",  #2211 (line in Coconut source)
    "assertProperty",  #2212 (line in Coconut source)
    "chooseInt",  #2213 (line in Coconut source)
    "chooseInteger",  #2214 (line in Coconut source)
    "chooseEnum",  #2215 (line in Coconut source)
    "chooseBoundedIntegral",  #2216 (line in Coconut source)
    "chooseAny",  #2217 (line in Coconut source)
    "growingElements",  #2218 (line in Coconut source)
    "suchThatMap",  #2219 (line in Coconut source)
    "applyArbitrary2",  #2220 (line in Coconut source)
    "applyArbitrary3",  #2221 (line in Coconut source)
    "applyArbitrary4",  #2222 (line in Coconut source)
    "infiniteListOf",  #2223 (line in Coconut source)
    "infiniteList",  #2224 (line in Coconut source)
    "orderedList",  #2225 (line in Coconut source)
    "arbitrarySizedIntegral",  #2226 (line in Coconut source)
    "arbitrarySizedNatural",  #2227 (line in Coconut source)
    "arbitrarySizedFractional",  #2228 (line in Coconut source)
    "arbitraryBoundedEnum",  #2229 (line in Coconut source)
    "arbitraryBoundedIntegral",  #2230 (line in Coconut source)
    "arbitraryUnicodeChar",  #2231 (line in Coconut source)
    "arbitraryASCIIChar",  #2232 (line in Coconut source)
    "arbitraryPrintableChar",  #2233 (line in Coconut source)
    "genericShrink",  #2234 (line in Coconut source)
    "shrinkNothing",  #2235 (line in Coconut source)
    "shrinkMap",  #2236 (line in Coconut source)
    "shrinkMapBy",  #2237 (line in Coconut source)
    "shrinkRealFrac",  #2238 (line in Coconut source)
    "shrinkBoundedEnum",  #2239 (line in Coconut source)
    "Fun",  #2240 (line in Coconut source)
    "applyFun",  #2241 (line in Coconut source)
    "applyFun2",  #2242 (line in Coconut source)
    "applyFun3",  #2243 (line in Coconut source)
    "Negative",  #2244 (line in Coconut source)
    "NonPositive",  #2245 (line in Coconut source)
    "Blind",  #2246 (line in Coconut source)
    "Fixed",  #2247 (line in Coconut source)
    "OrderedList",  #2248 (line in Coconut source)
    "SortedList",  #2249 (line in Coconut source)
    "Large",  #2250 (line in Coconut source)
    "Small",  #2251 (line in Coconut source)
    "Shrink2",  #2252 (line in Coconut source)
    "InfiniteList",  #2253 (line in Coconut source)
    "ASCIIString",  #2254 (line in Coconut source)
    "UnicodeString",  #2255 (line in Coconut source)
    "PrintableString",  #2256 (line in Coconut source)
    "Discard",  #2257 (line in Coconut source)
    "discard",  #2258 (line in Coconut source)
    "forAllShow",  #2259 (line in Coconut source)
    "forAllBlind",  #2260 (line in Coconut source)
    "forAllShrinkBlind",  #2261 (line in Coconut source)
    "shrinking",  #2262 (line in Coconut source)
    "total",  #2263 (line in Coconut source)
    "ioProperty",  #2264 (line in Coconut source)
    "idempotentIOProperty",  #2265 (line in Coconut source)
    "verbose",  #2266 (line in Coconut source)
    "withNumTests",  #2267 (line in Coconut source)
    "withDiscardRatio",  #2268 (line in Coconut source)
    "withMaxSize",  #2269 (line in Coconut source)
    "withMaxShrinks",  #2270 (line in Coconut source)
    "within",  #2271 (line in Coconut source)
    "discardAfter",  #2272 (line in Coconut source)
    "again",  #2273 (line in Coconut source)
    "mapSize",  #2274 (line in Coconut source)
    "whenFail",  #2275 (line in Coconut source)
    "expectFailure",  #2276 (line in Coconut source)
    "tabulate",  #2277 (line in Coconut source)
    "cover",  #2278 (line in Coconut source)
    "coverTable",  #2279 (line in Coconut source)
    "Confidence",  #2280 (line in Coconut source)
    "stdConfidence",  #2281 (line in Coconut source)
    "checkCoverage",  #2282 (line in Coconut source)
    "checkCoverageWith",  #2283 (line in Coconut source)
    "notEqual",  #2284 (line in Coconut source)
    "bothProperties",  #2285 (line in Coconut source)
    "eitherProperty",  #2286 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #2287 (line in Coconut source)
    "NoExpectedFailure",  #2292 (line in Coconut source)
    "recheck",  #2293 (line in Coconut source)
    "verboseCheck",  #2294 (line in Coconut source)
    "verboseCheckWith",  #2295 (line in Coconut source)
    "verboseCheckResult",  #2296 (line in Coconut source)
    "verboseCheckWithResult",  #2297 (line in Coconut source)
    "labelledExamples",  #2298 (line in Coconut source)
    "labelledExamplesWith",  #2299 (line in Coconut source)
    "quickCheckAll",  #2300 (line in Coconut source)
    "verboseCheckAll",  #2301 (line in Coconut source)
    "allProperties"]  #2302 (line in Coconut source)
