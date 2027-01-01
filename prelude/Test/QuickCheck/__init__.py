#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9ea58fb

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.base.windows import write_report  #41 (line in Coconut source)
from prelude.base.io import IO  #42 (line in Coconut source)
from prelude.base.io import unIO  #42 (line in Coconut source)
from prelude.base.enum import minBound  #43 (line in Coconut source)
from prelude.base.enum import maxBound  #43 (line in Coconut source)
from prelude.base.enum import enumFrom  #43 (line in Coconut source)
from prelude.base.foldable import find  #44 (line in Coconut source)
from prelude.System.Timeout import timeout as _timeout  #45 (line in Coconut source)


# Generators:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.typing.Tuple['_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __match_args__ = ('run',)  #51 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_Gen(_coconut.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class Gen(_coconut_data_fields_Gen[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #55 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('run',)  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        run: _coconut.typing.Callable[[int, _random.Random], _coconut_typevar_A_0]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)

    @staticmethod  #56 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #57 (line in Coconut source)
        return Gen(const(x))  #57 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> Gen:  #59 (line in Coconut source)
        return Gen(lambda n, r: func(self.run(n, r)))  #60 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Gen[_coconut_typevar_B_0]]) -> Gen[_coconut_typevar_B_0]:  #62 (line in Coconut source)
        return Gen(lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #63 (line in Coconut source)


    def __repr__(self) -> str:  #65 (line in Coconut source)
        return "<Gen>"  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #65 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def asGen(g: Gen[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #68 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(g, Gen.__pure__(None))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #68 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #76 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #80 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #86 (line in Coconut source)


    return Gen(  #81 (line in Coconut source)
        lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (_coconut.isinstance)(  #82 (line in Coconut source)
        _coconut_where_lo_0, int) and (_coconut.isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)

def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #89 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #92 (line in Coconut source)
    return Gen(lambda _, r: r.choice(xs))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #89 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)

def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #96 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #99 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choice(gens)).run(n, r))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)

def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #103 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #107 (line in Coconut source)
    return Gen(  #108 (line in Coconut source)
        lambda n, r: asGen(  #109 (line in Coconut source)
            r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]  #110 (line in Coconut source)
        ).run(n, r))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #115 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #115 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #118 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #119 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #115 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #126 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #126 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #129 (line in Coconut source)
    return Gen(lambda _, r: asGen(g).run(n, r))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #126 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #133 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #133 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #136 (line in Coconut source)
    return Gen(lambda n, r: asGen(g).run(func(n), r))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #133 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #140 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #140 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #143 (line in Coconut source)
    return Gen(lambda n, r: [asGen(g).run(n, r) for _ in range(k)])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #140 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #147 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #147 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #151 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #147 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #155 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #155 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #159 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #155 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #163 (line in Coconut source)
    return ((next)(  #167 (line in Coconut source)
        (filter)(pred,  #166 (line in Coconut source)
        (fmap)(lambda k: asGen(g).run(k, r),  #165 (line in Coconut source)
        iterate(lambda k: k + 1, n)))))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #163 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #171 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #171 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #175 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #171 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #179 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #179 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #183 (line in Coconut source)
    return Gen(lambda n, r: find(pred, map(lambda k: asGen(g).run(k, r), range(n, 2 * n + 20))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #179 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #187 (line in Coconut source)

def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #187 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #190 (line in Coconut source)
    return Gen(lambda _, r: [x for x in xs if r.random() < 0.5])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #187 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #194 (line in Coconut source)

def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #194 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #197 (line in Coconut source)
    return Gen(lambda _, r: r.sample(list(xs), len(xs)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #194 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def generate(g: Gen[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #201 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #201 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def sample_(g: Gen[_coconut_typevar_A_16]) -> IO[T.List[_coconut_typevar_A_16]]:  #209 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #209 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #217 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #217 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def sample(g: Gen[T.Any]) -> IO[Unit]:  #221 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #226 (line in Coconut source)
        lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]),  #227 (line in Coconut source)
        sample_(g))  #226 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #221 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #237 (line in Coconut source)
    if r.random() < 0.9:  #238 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #238 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #237 (line in Coconut source)


def _mentions(tp: T.Any, owner: T.Any) -> bool:  #241 (line in Coconut source)
    """Whether a field of type tp can hold an owner, however far inside."""  #242 (line in Coconut source)
    return owner in _types_inside(tp)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #241 (line in Coconut source)


@memoize(1024)  #246 (line in Coconut source)
@_coconut_tco  #247 (line in Coconut source)
@_coconut_lazy_annotated  #247 (line in Coconut source)
def _types_inside(tp: T.Any) -> frozenset[T.Any]:  #247 (line in Coconut source)
    return _coconut_tail_call_of(_types_within)([tp,], frozenset())  #247 (line in Coconut source)



if TYPE_CHECKING:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def _types_within(tps: _coconut.typing.Sequence[T.Any], known: frozenset[T.Any]) -> frozenset[T.Any]:  #250 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #250 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((tps,)))  #253 (line in Coconut source)
        if _coconut.isinstance(tps, _coconut.abc.Sequence) and not _coconut.isinstance(tps, (_coconut.str, _coconut.bytes)) and _coconut.len(tps) == 0:  #253 (line in Coconut source)
            return known  #253 (line in Coconut source)
        parts = [type_parts(tp) for tp in tps if not (_coconut.isinstance)(tp, list)]  #255 (line in Coconut source)
        new = frozenset((origin for origin, _ in parts)) - known  #256 (line in Coconut source)
        return _types_within([  #257 (line in Coconut source)
                *(arg for _, args in parts for arg in args), *(  #259 (line in Coconut source)
                    field  #261 (line in Coconut source)
                    for origin, args in dict(parts).items()  #262 (line in Coconut source)
                    # (one that makes its own values has to see to their size too)
                    if origin in new  #264 (line in Coconut source)
                    and (_coconut.isinstance)(origin, type) and  #265 (line in Coconut source)
                    not (defines)(origin, "__arbitrary__")  #266 (line in Coconut source)
                    for con in (  #267 (line in Coconut source)
                        (origin,)  #268 (line in Coconut source)
                        if (hasattr)(origin, "_fields")  #269 (line in Coconut source)
                        else _union_variants(origin))  #270 (line in Coconut source)
                    for field in field_types(con, args, origin).values())],  #272 (line in Coconut source)
            known | new)  #275 (line in Coconut source)


else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('0 tps, known', {"tps": '_coconut.typing.Sequence[T.Any]', "known": 'frozenset[T.Any]', "return": 'frozenset[T.Any]'})  #250 (line in Coconut source)
    def _types_within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #250 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #250 (line in Coconut source)
        if not _coconut_match_check_0:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #253 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #253 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_1  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                known = _coconut_match_set_name_known  #253 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #253 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], known)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                return known  #253 (line in Coconut source)

        if not _coconut_match_check_0:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tps")  #254 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #254 (line in Coconut source)
                _coconut_match_set_name_tps = _coconut_match_temp_2  #254 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_3  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_0 = True  #254 (line in Coconut source)
            if _coconut_match_check_0:  #254 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #254 (line in Coconut source)
                known = _coconut_match_set_name_known  #254 (line in Coconut source)

                parts = [type_parts(tp) for tp in tps if not (_coconut.isinstance)(tp, list)]  #255 (line in Coconut source)
                new = frozenset((origin for origin, _ in parts)) - known  #256 (line in Coconut source)
                return _coconut_tail_call_of(_types_within)([  #257 (line in Coconut source)
                        *(arg for _, args in parts for arg in args), *(  #259 (line in Coconut source)
                            field  #261 (line in Coconut source)
                            for origin, args in dict(parts).items()  #262 (line in Coconut source)
                            if origin in new  #264 (line in Coconut source)
                            and (_coconut.isinstance)(origin, type) and  #265 (line in Coconut source)
                            not (defines)(origin, "__arbitrary__")  #266 (line in Coconut source)
                            for con in (  #267 (line in Coconut source)
                                (origin,)  #268 (line in Coconut source)
                                if (hasattr)(origin, "_fields")  #269 (line in Coconut source)
                                else _union_variants(origin))  #270 (line in Coconut source)
                            for field in field_types(con, args, origin).values())],  #272 (line in Coconut source)
                    known | new)  #275 (line in Coconut source)



        if _coconut_match_check_0 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _types_within', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #279 (line in Coconut source)
    """A cls, which is owner or a variant of it, with smaller sizes for the fields that are (or contain) owners."""  #280 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #282 (line in Coconut source)
    _coconut_where_field_0 = lambda tp: _arbitrary_inside(  #283 (line in Coconut source)
        *type_parts(tp), tp  #284 (line in Coconut source)
        ) if (_mentions)(tp, owner) else arbitrary(tp)  #285 (line in Coconut source)


    return Gen(lambda n, r: cls(*(_coconut_where_field_0(tp).run(n, r) for tp in _coconut_where_types_0)))  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #279 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def _arbitrary_inside(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #288 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #288 (line in Coconut source)

        _coconut_case_item_0 = origin  #294 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #294 (line in Coconut source)
        _coconut_case_item_1 = args  #294 (line in Coconut source)
        if _coconut.bool():  #294 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #294 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #294 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #294 (line in Coconut source)
            _coconut_case_elem_tp_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #294 (line in Coconut source)
            return _sharing(_coconut_case_elem_tp_0, tuple)  #294 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #295 (line in Coconut source)
        _coconut_case_item_3 = args  #295 (line in Coconut source)
        if _coconut.bool():  #295 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #295 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #295 (line in Coconut source)
            _coconut_case_origin_0 = origin  #295 (line in Coconut source)
            _coconut_case_elem_tp_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #295 (line in Coconut source)
            if _coconut_case_origin_0 in (list, _abc.Sequence, _abc.Iterable):  #299 (line in Coconut source)
                return _sharing(_coconut_case_elem_tp_1, list)  #300 (line in Coconut source)
        _coconut_case_origin_1 = origin  # type: ignore  #301 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping) and args:  # type: ignore  #301 (line in Coconut source)
            return _sharing(tuple[args], dict)  # type: ignore  #301 (line in Coconut source)
        return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #302 (line in Coconut source)


else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #288 (line in Coconut source)
    def _arbitrary_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #288 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #288 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        if not _coconut_match_check_1:  #294 (line in Coconut source)
            if _coconut_match_args_len == 3:  #294 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #294 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #294 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut_match_temp_4[1] == Ellipsis):  #294 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_4[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #294 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #294 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #294 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #294 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #294 (line in Coconut source)

                return _coconut_tail_call_of(_sharing)(elem_tp, tuple)  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #295 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #295 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #295 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_5) >= 1:  #295 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_5[0]  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #295 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #295 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #299 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #295 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #295 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #295 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem_tp, *_), _, if origin in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(elem_tp, list)  #300 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut_match_check_1 = False  #295 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #301 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #301 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #301 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #301 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #301 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #301 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #301 (line in Coconut source)
                if not TYPE_CHECKING:  # type: ignore  #301 (line in Coconut source)
                    args, = _coconut_match_iterators_0.give_all(args)  # type: ignore  #301 (line in Coconut source)
                if origin in (dict, _abc.Mapping) and args:  # type: ignore  #301 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  # type: ignore  #301 (line in Coconut source)
                        args, = _coconut_match_iterators_0.finish((0,), args)  # type: ignore  #301 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(tuple[args], dict)  # type: ignore  #301 (line in Coconut source)
                else:  # type: ignore  #301 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #301 (line in Coconut source)

        if not _coconut_match_check_1:  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #302 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #302 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #302 (line in Coconut source)

                return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #302 (line in Coconut source)



        if _coconut_match_check_1 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_inside', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




def _sharing(elem_tp: T.Any, build: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Gen:  #305 (line in Coconut source)
    return Gen(  #306 (line in Coconut source)
        lambda n, r:  #307 (line in Coconut source)
            (lambda k: build([arbitrary(elem_tp).run((n - 1) // k, r) for _ in range(k)])  #308 (line in Coconut source)
        )(r.randint(0, n)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sharing)  #305 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #313 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #314 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #316 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #317 (line in Coconut source)
    _coconut_where_simple_0 = [  #318 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #319 (line in Coconut source)
        if not _builtins.any(  #320 (line in Coconut source)
            ((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #321 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #313 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def arbitrary(tp: TypeForm[_coconut_typevar_A_17]=int) -> Gen[_coconut_typevar_A_17]:  #326 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #334 (line in Coconut source)
    _load_instances()  #336 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #337 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #326 (line in Coconut source)


@memoize()  #340 (line in Coconut source)
@_coconut_lazy_annotated  #341 (line in Coconut source)
def _load_instances() -> None:  #341 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #342 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #343 (line in Coconut source)



if TYPE_CHECKING:  #346 (line in Coconut source)
    @_coconut_tco  #346 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #346 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #346 (line in Coconut source)

        _coconut_case_origin_2 = origin  #349 (line in Coconut source)
        if (defines)(_coconut_case_origin_2, "__arbitrary__"):  #353 (line in Coconut source)
            return method(_coconut_case_origin_2, "__arbitrary__")(*args)  #354 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #355 (line in Coconut source)
        if _coconut_case_origin_3 is T.Any or _coconut_case_origin_3 is int:  #359 (line in Coconut source)
            return Gen(lambda n, r: r.randint(-n, n))  #360 (line in Coconut source)
        _coconut_case_item_4 = origin  #361 (line in Coconut source)
        if _coconut.bool():  #361 (line in Coconut source)
            return Gen(  #361 (line in Coconut source)
                lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #362 (line in Coconut source)
        _coconut_case_item_5 = origin  #364 (line in Coconut source)
        if _coconut.bool():  #364 (line in Coconut source)
            return Gen(lambda _, r: r.random() < 0.5)  #364 (line in Coconut source)
        _coconut_case_item_6 = origin  #365 (line in Coconut source)
        if _coconut.bool():  #365 (line in Coconut source)
            return Gen(  #365 (line in Coconut source)
                lambda n, r: "".join([_arbitrary_char(n, r) for _coconut_comp__ in range(r.randint(0, n))]))  #366 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #368 (line in Coconut source)
        _coconut_case_tp_0 = tp  #368 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_0 is None:  #368 (line in Coconut source)
            return Gen.__pure__(None)  #368 (line in Coconut source)
        if _coconut.bool():  #369 (line in Coconut source)
            return oneof([arbitrary(a) for a in args])  #369 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_7 = origin  #371 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #371 (line in Coconut source)
        _coconut_case_item_8 = args  #371 (line in Coconut source)
        if _coconut.bool():  #371 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #371 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #371 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)
            elem_tp = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #371 (line in Coconut source)
        _coconut_case_item_10 = origin  #372 (line in Coconut source)
        if _coconut.bool():  #372 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #372 (line in Coconut source)
            return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in _coconut_case_args_0)))  #372 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_1 = _coconut_sentinel  #373 (line in Coconut source)
        if _coconut_case_origin_5 in (list, _abc.Sequence, _abc.Iterable):  #373 (line in Coconut source)
            return listOf(  #373 (line in Coconut source)
                arbitrary(_coconut_case_args_1[0] if _coconut_case_args_1 else int))  #374 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_2 = _coconut_sentinel  #376 (line in Coconut source)
        if _coconut_case_origin_6 in (frozenset, set, _abc.Set):  #380 (line in Coconut source)
            return (fmap)(_coconut_case_origin_6 if  #381 (line in Coconut source)
                _coconut_case_origin_6 in (frozenset, set) else frozenset,  #382 (line in Coconut source)
                listOf(arbitrary(_coconut_case_args_2[0] if _coconut_case_args_2 else int)))  #381 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_3 = _coconut_sentinel  # type: ignore  #384 (line in Coconut source)
        if _coconut_case_origin_7 in (dict, _abc.Mapping):  # type: ignore  #384 (line in Coconut source)
            return ((fmap)(dict, listOf(arbitrary(tuple[_coconut_case_args_3] if _coconut_case_args_3 else tuple[int, int]))))  # type: ignore  #384 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_4 = _coconut_sentinel  #387 (line in Coconut source)
        if _coconut_case_origin_8 is Maybe or _coconut_case_origin_8 is Just:  #387 (line in Coconut source)
            return frequency([  #387 (line in Coconut source)
                    (1, Gen.__pure__(nothing)),  #389 (line in Coconut source)
                    (3, (fmap)(Just, arbitrary(_coconut_case_args_4[0] if _coconut_case_args_4 else int)))])  #390 (line in Coconut source)
        _coconut_case_item_11 = origin  #393 (line in Coconut source)
        if _coconut.bool():  #393 (line in Coconut source)
            _coconut_case_args_5 = _coconut_sentinel  #393 (line in Coconut source)
            return oneof([  #393 (line in Coconut source)
                    (fmap)(Left,  #395 (line in Coconut source)
                    arbitrary(  #396 (line in Coconut source)
                    _coconut_case_args_5[0] if  #395 (line in Coconut source)
                    _coconut_case_args_5 else int)), (fmap)(Right,  #396 (line in Coconut source)
                    arbitrary(  #395 (line in Coconut source)
                    _coconut_case_args_5[1] if len(_coconut_case_args_5) > 1 else int))])  #396 (line in Coconut source)
        if _coconut.bool():  #399 (line in Coconut source)
            _coconut_case_args_6 = _coconut_sentinel  #399 (line in Coconut source)
            return Fun.__arbitrary__(*(_coconut_case_args_6 or (int, int)))  #399 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_7 = _coconut_sentinel  #400 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_9, "_fields"):  #404 (line in Coconut source)
            return _arbitrary_data(_coconut_case_origin_9, _coconut_case_args_7, _coconut_case_origin_9)  #405 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_8 = _coconut_sentinel  #406 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_10, type) and _union_variants(_coconut_case_origin_10):  #410 (line in Coconut source)
            return _arbitrary_union(_coconut_case_origin_10, _coconut_case_args_8)  #411 (line in Coconut source)
        raise TypeError("no Arbitrary instance for " + repr(tp))  #413 (line in Coconut source)


else:  #346 (line in Coconut source)
    @_coconut_tco  #346 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #346 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #346 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #346 (line in Coconut source)
        if not _coconut_match_check_2:  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #349 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_2 = True  #349 (line in Coconut source)
            if _coconut_match_check_2:  #349 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #349 (line in Coconut source)
                args = _coconut_match_set_name_args  #349 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #353 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #354 (line in Coconut source)
                else:  #353 (line in Coconut source)
                    _coconut_match_check_2 = False  #349 (line in Coconut source)

        if not _coconut_match_check_2:  #355 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #355 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #355 (line in Coconut source)
                if not _coconut_match_kwargs:  #355 (line in Coconut source)
                    _coconut_match_check_2 = True  #355 (line in Coconut source)
            if _coconut_match_check_2:  #355 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #355 (line in Coconut source)
                if origin is T.Any or origin is int:  #359 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #360 (line in Coconut source)
                else:  #359 (line in Coconut source)
                    _coconut_match_check_2 = False  #355 (line in Coconut source)

        if not _coconut_match_check_2:  #361 (line in Coconut source)
            if _coconut_match_args_len == 3:  #361 (line in Coconut source)
                if _coconut_match_args[0] == float:  #361 (line in Coconut source)
                    if not _coconut_match_kwargs:  #361 (line in Coconut source)
                        _coconut_match_check_2 = True  #361 (line in Coconut source)
            if _coconut_match_check_2:  #361 (line in Coconut source)

                return Gen(  #361 (line in Coconut source)
                    lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #362 (line in Coconut source)

        if not _coconut_match_check_2:  #364 (line in Coconut source)
            if _coconut_match_args_len == 3:  #364 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #364 (line in Coconut source)
                    if not _coconut_match_kwargs:  #364 (line in Coconut source)
                        _coconut_match_check_2 = True  #364 (line in Coconut source)
            if _coconut_match_check_2:  #364 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #364 (line in Coconut source)

        if not _coconut_match_check_2:  #365 (line in Coconut source)
            if _coconut_match_args_len == 3:  #365 (line in Coconut source)
                if _coconut_match_args[0] == str:  #365 (line in Coconut source)
                    if not _coconut_match_kwargs:  #365 (line in Coconut source)
                        _coconut_match_check_2 = True  #365 (line in Coconut source)
            if _coconut_match_check_2:  #365 (line in Coconut source)

                return Gen(  #365 (line in Coconut source)
                    lambda n, r: "".join([_arbitrary_char(n, r) for _coconut_comp__ in range(r.randint(0, n))]))  #366 (line in Coconut source)

        if not _coconut_match_check_2:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #368 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #368 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_2 = True  #368 (line in Coconut source)
            if _coconut_match_check_2:  #368 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #368 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #368 (line in Coconut source)
                if origin is type(None) or tp is None:  #368 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #368 (line in Coconut source)
                else:  #368 (line in Coconut source)
                    _coconut_match_check_2 = False  #368 (line in Coconut source)

        if not _coconut_match_check_2:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #369 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #369 (line in Coconut source)
                    if not _coconut_match_kwargs:  #369 (line in Coconut source)
                        _coconut_match_check_2 = True  #369 (line in Coconut source)
            if _coconut_match_check_2:  #369 (line in Coconut source)
                args = _coconut_match_set_name_args  #369 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #369 (line in Coconut source)


        if not _coconut_match_check_2:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 3:  #371 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #371 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #371 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2) and (_coconut_match_temp_8[1] == Ellipsis):  #371 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_8[0]  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_2 = True  #371 (line in Coconut source)
            if _coconut_match_check_2:  #371 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #371 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #371 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #371 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #371 (line in Coconut source)

        if not _coconut_match_check_2:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #372 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #372 (line in Coconut source)
                        _coconut_match_check_2 = True  #372 (line in Coconut source)
            if _coconut_match_check_2:  #372 (line in Coconut source)
                args = _coconut_match_set_name_args  #372 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #372 (line in Coconut source)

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
                if origin in (list, _abc.Sequence, _abc.Iterable):  #373 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #373 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #374 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_2 = False  #373 (line in Coconut source)

        if not _coconut_match_check_2:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #376 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #376 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_2 = True  #376 (line in Coconut source)
            if _coconut_match_check_2:  #376 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #376 (line in Coconut source)
                args = _coconut_match_set_name_args  #376 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #380 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #381 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #382 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #381 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    _coconut_match_check_2 = False  #376 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #384 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #384 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #384 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #384 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #384 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #384 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #384 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  # type: ignore  #384 (line in Coconut source)
                else:  # type: ignore  #384 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #384 (line in Coconut source)

        if not _coconut_match_check_2:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #387 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_2 = True  #387 (line in Coconut source)
            if _coconut_match_check_2:  #387 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #387 (line in Coconut source)
                args = _coconut_match_set_name_args  #387 (line in Coconut source)
                if origin is Maybe or origin is Just:  #387 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)([  #387 (line in Coconut source)
                            (1, Gen.__pure__(nothing)),  #389 (line in Coconut source)
                            (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #390 (line in Coconut source)
                else:  #387 (line in Coconut source)
                    _coconut_match_check_2 = False  #387 (line in Coconut source)

        if not _coconut_match_check_2:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #393 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_2 = True  #393 (line in Coconut source)
            if _coconut_match_check_2:  #393 (line in Coconut source)
                args = _coconut_match_set_name_args  #393 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #393 (line in Coconut source)
                        [(fmap)(Left,  #395 (line in Coconut source)
                        arbitrary(args[  #396 (line in Coconut source)
                        0] if args else int)),  #395 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #396 (line in Coconut source)

        if not _coconut_match_check_2:  #399 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #399 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #399 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #399 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_2 = True  #399 (line in Coconut source)
            if _coconut_match_check_2:  #399 (line in Coconut source)
                args = _coconut_match_set_name_args  #399 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #399 (line in Coconut source)

        if not _coconut_match_check_2:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #400 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #400 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #400 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #400 (line in Coconut source)
                if not _coconut_match_kwargs:  #400 (line in Coconut source)
                    _coconut_match_check_2 = True  #400 (line in Coconut source)
            if _coconut_match_check_2:  #400 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #400 (line in Coconut source)
                args = _coconut_match_set_name_args  #400 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #404 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #405 (line in Coconut source)
                else:  #404 (line in Coconut source)
                    _coconut_match_check_2 = False  #400 (line in Coconut source)

        if not _coconut_match_check_2:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #406 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_2 = True  #406 (line in Coconut source)
            if _coconut_match_check_2:  #406 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #406 (line in Coconut source)
                args = _coconut_match_set_name_args  #406 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and _union_variants(origin):  #410 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #411 (line in Coconut source)
                else:  #410 (line in Coconut source)
                    _coconut_match_check_2 = False  #406 (line in Coconut source)

        if not _coconut_match_check_2:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #412 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #412 (line in Coconut source)
                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                    _coconut_match_check_2 = True  #412 (line in Coconut source)
            if _coconut_match_check_2:  #412 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #412 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #413 (line in Coconut source)



        if _coconut_match_check_2 is False:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)




_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def vector(tp: TypeForm[_coconut_typevar_A_18], k: int) -> Gen[T.List[_coconut_typevar_A_18]]:  #416 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #416 (line in Coconut source)


def _quot2(i: int) -> int:  #423 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #423 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #427 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #431 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #427 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #435 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #437 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #438 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #439 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #440 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #436 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #435 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #444 (line in Coconut source)
    if (_coconut.isinstance)(xs, str):  #445 (line in Coconut source)
        return y  #445 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #444 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #448 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #453 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #455 (line in Coconut source)
    _coconut_where_removals_0 = (  #456 (line in Coconut source)
        xs[:i] + xs[i + k:]  #457 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #458 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #459 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #461 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #462 (line in Coconut source)
        for i, x in enumerate(xs)  #463 (line in Coconut source)
        for y in shrink_elem(x))  #464 (line in Coconut source)


    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #454 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #448 (line in Coconut source)


def _shrink_tuple(  #468 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])],  #469 (line in Coconut source)
    xs: T.Tuple[T.Any, ...]  #470 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #471 (line in Coconut source)
    return (  #472 (line in Coconut source)
        xs[:i] + (y,) + xs[i + 1:]  #473 (line in Coconut source)
        for i, (x, shr) in enumerate(zip(xs, shrinkers))  #474 (line in Coconut source)
        for y in shr(x))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #468 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #479 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def shrink(tp: T.Any, x: _coconut_typevar_A_19) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #479 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #483 (line in Coconut source)
    _load_instances()  #485 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #486 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_1, _coconut_where_args_1, x)  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #479 (line in Coconut source)


if TYPE_CHECKING:  #489 (line in Coconut source)
    @_coconut_tco  #489 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #489 (line in Coconut source)
        """shrink, given tp's origin and args."""  #489 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #520 (line in Coconut source)
        _coconut_case_x_0 = x  #492 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__shrink__"):  #492 (line in Coconut source)
            return method(_coconut_case_x_0, "__shrink__")(*args)  #492 (line in Coconut source)
        _coconut_case_item_12 = origin  #493 (line in Coconut source)
        if _coconut.bool():  #493 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #493 (line in Coconut source)
            return [False,] if _coconut_case_x_1 else []  #493 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #494 (line in Coconut source)
        _coconut_case_origin_11 = origin  #494 (line in Coconut source)
        if _coconut_case_origin_11 is int or _coconut_case_origin_11 is T.Any and (_coconut.isinstance)(_coconut_case_x_2, int):  #494 (line in Coconut source)
            return ([] if (_coconut.isinstance)(_coconut_case_x_2, bool) else shrinkIntegral(_coconut_case_x_2))  #495 (line in Coconut source)
        _coconut_case_item_13 = origin  #497 (line in Coconut source)
        if _coconut.bool():  #497 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #497 (line in Coconut source)
            return _shrink_float(_coconut_case_x_3)  #497 (line in Coconut source)
        _coconut_case_item_14 = origin  #498 (line in Coconut source)
        if _coconut.bool():  #498 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #498 (line in Coconut source)
            return shrinkList(lambda c: ["a",] if c != "a" else [], _coconut_case_x_4)  #498 (line in Coconut source)
        if _coconut.bool():  #499 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #499 (line in Coconut source)
            return next((shrink(a, _coconut_case_x_5) for a in args if _matches(a, _coconut_case_x_5)), [])  #499 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_15 = origin  #501 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #501 (line in Coconut source)
        _coconut_case_item_16 = args  #501 (line in Coconut source)
        if _coconut.bool():  #501 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #501 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #501 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #501 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #501 (line in Coconut source)
            elem_tp = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #501 (line in Coconut source)
            return shrinkList(_coconut_partial(shrink, elem_tp), _coconut_case_x_6)  #501 (line in Coconut source)
        _coconut_case_item_18 = origin  #502 (line in Coconut source)
        if _coconut.bool():  #502 (line in Coconut source)
            _coconut_case_args_9 = _coconut_case_x_7 = _coconut_sentinel  #502 (line in Coconut source)
            return _shrink_tuple([_coconut_partial(shrink, a) for a in _coconut_case_args_9], _coconut_case_x_7)  #502 (line in Coconut source)
        _coconut_case_args_10 = _coconut_case_x_8 = _coconut_sentinel  #503 (line in Coconut source)
        _coconut_case_origin_12 = origin  #503 (line in Coconut source)
        if _coconut_case_origin_12 in (list, _abc.Sequence, _abc.Iterable):  #503 (line in Coconut source)
            return shrinkList(  #503 (line in Coconut source)
                _coconut_partial(shrink, _coconut_case_args_10[0] if _coconut_case_args_10 else int), _coconut_case_x_8)  #504 (line in Coconut source)
        _coconut_case_args_11 = _coconut_case_x_9 = _coconut_sentinel  #506 (line in Coconut source)
        _coconut_case_origin_13 = origin  #506 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #506 (line in Coconut source)
            return ((fmap)(type(_coconut_case_x_9),  #508 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, _coconut_case_args_11[0] if _coconut_case_args_11 else int), sorted(_coconut_case_x_9, key=repr))))  #507 (line in Coconut source)
        _coconut_case_args_12 = _coconut_case_x_10 = _coconut_sentinel  #510 (line in Coconut source)
        _coconut_case_origin_14 = origin  #510 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #510 (line in Coconut source)
            return ((fmap)(dict,  #512 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, tuple[_coconut_case_args_12] if _coconut_case_args_12 else tuple[int, int]), list(_coconut_case_x_10.items()))))  #511 (line in Coconut source)
        _coconut_case_item_19 = x  #514 (line in Coconut source)
        if _coconut.bool():  #514 (line in Coconut source)
            _coconut_case_args_13 = _coconut_case_y_0 = _coconut_sentinel  #514 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Just)  #514 (line in Coconut source)
            _coconut_case_origin_15 = origin  #514 (line in Coconut source)
            if _coconut_case_origin_15 is Maybe or _coconut_case_origin_15 is Just:  #514 (line in Coconut source)
                return [nothing,] + [  #514 (line in Coconut source)
                    Just(z) for z in shrink(_coconut_case_args_13[0] if _coconut_case_args_13 else int, _coconut_case_y_0)]  #515 (line in Coconut source)
        _coconut_case_item_20 = origin  #517 (line in Coconut source)
        _coconut_case_item_21 = x  #517 (line in Coconut source)
        if _coconut.bool():  #518 (line in Coconut source)
            _coconut_case_args_14 = l = _coconut_sentinel  #517 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, Left)  #518 (line in Coconut source)
            return [Left(z) for z in shrink(_coconut_case_args_14[0] if _coconut_case_args_14 else int, l)]  #518 (line in Coconut source)
        _coconut_case_item_22 = origin  #520 (line in Coconut source)
        _coconut_case_item_23 = x  #520 (line in Coconut source)
        if _coconut.bool():  #521 (line in Coconut source)
            _coconut_case_args_15 = r = _coconut_sentinel  #520 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Right)  #521 (line in Coconut source)
            return [Right(z) for z in shrink(_coconut_case_args_15[1] if len(_coconut_case_args_15) > 1 else int, r)]  #521 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_args_16 = _coconut_case_x_11 = _coconut_sentinel  #523 (line in Coconut source)
        if (hasattr)(_coconut_case_x_11, "_fields") and (isinstance)(_coconut_case_x_11, _coconut_case_origin_16):  #523 (line in Coconut source)
            _coconut_where_fields_0 = tuple((getattr(_coconut_case_x_11, name) for name in _coconut_case_x_11._fields))  #530 (line in Coconut source)
            _coconut_where_types_1 = (tuple)(field_types(type(_coconut_case_x_11), _coconut_case_args_16, _coconut_case_origin_16).values())  #531 (line in Coconut source)
            return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is _coconut_case_origin_16),  #524 (line in Coconut source)
                    lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(_coconut_case_x_11))(*ys),  #527 (line in Coconut source)
                    _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #526 (line in Coconut source)

        return []  #532 (line in Coconut source)


else:  #489 (line in Coconut source)
    @_coconut_tco  #489 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #489 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #489 (line in Coconut source)
        """shrink, given tp's origin and args."""  #489 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #489 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #489 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #489 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #489 (line in Coconut source)
        if not _coconut_match_check_3:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #492 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #492 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #492 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #492 (line in Coconut source)
                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                    _coconut_match_check_3 = True  #492 (line in Coconut source)
            if _coconut_match_check_3:  #492 (line in Coconut source)
                args = _coconut_match_set_name_args  #492 (line in Coconut source)
                x = _coconut_match_set_name_x  #492 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #492 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #492 (line in Coconut source)
                else:  #492 (line in Coconut source)
                    _coconut_match_check_3 = False  #492 (line in Coconut source)

        if not _coconut_match_check_3:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #493 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #493 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_3 = True  #493 (line in Coconut source)
            if _coconut_match_check_3:  #493 (line in Coconut source)
                x = _coconut_match_set_name_x  #493 (line in Coconut source)

                return [False,] if x else []  #493 (line in Coconut source)

        if not _coconut_match_check_3:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #494 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #494 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #494 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #494 (line in Coconut source)
                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                    _coconut_match_check_3 = True  #494 (line in Coconut source)
            if _coconut_match_check_3:  #494 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #494 (line in Coconut source)
                x = _coconut_match_set_name_x  #494 (line in Coconut source)
                if origin is int or origin is T.Any and (_coconut.isinstance)(x, int):  #494 (line in Coconut source)

                    if (_coconut.isinstance)(x, bool):  #495 (line in Coconut source)
                        return []  #495 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #495 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut_match_check_3 = False  #494 (line in Coconut source)

        if not _coconut_match_check_3:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                if _coconut_match_args[0] == float:  #497 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #497 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #497 (line in Coconut source)
                    if not _coconut_match_kwargs:  #497 (line in Coconut source)
                        _coconut_match_check_3 = True  #497 (line in Coconut source)
            if _coconut_match_check_3:  #497 (line in Coconut source)
                x = _coconut_match_set_name_x  #497 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #497 (line in Coconut source)

        if not _coconut_match_check_3:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                if _coconut_match_args[0] == str:  #498 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #498 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #498 (line in Coconut source)
                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                        _coconut_match_check_3 = True  #498 (line in Coconut source)
            if _coconut_match_check_3:  #498 (line in Coconut source)
                x = _coconut_match_set_name_x  #498 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #498 (line in Coconut source)

        if not _coconut_match_check_3:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #499 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #499 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #499 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_16  #499 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #499 (line in Coconut source)
                    if not _coconut_match_kwargs:  #499 (line in Coconut source)
                        _coconut_match_check_3 = True  #499 (line in Coconut source)
            if _coconut_match_check_3:  #499 (line in Coconut source)
                args = _coconut_match_set_name_args  #499 (line in Coconut source)
                x = _coconut_match_set_name_x  #499 (line in Coconut source)

                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #499 (line in Coconut source)


        if not _coconut_match_check_3:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #501 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #501 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #501 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut_match_temp_18[1] == Ellipsis):  #501 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_18[0]  #501 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_3 = True  #501 (line in Coconut source)
            if _coconut_match_check_3:  #501 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #501 (line in Coconut source)
                x = _coconut_match_set_name_x  #501 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #501 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #501 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #501 (line in Coconut source)

        if not _coconut_match_check_3:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #502 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #502 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #502 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_20  #502 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #502 (line in Coconut source)
                    if not _coconut_match_kwargs:  #502 (line in Coconut source)
                        _coconut_match_check_3 = True  #502 (line in Coconut source)
            if _coconut_match_check_3:  #502 (line in Coconut source)
                args = _coconut_match_set_name_args  #502 (line in Coconut source)
                x = _coconut_match_set_name_x  #502 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #502 (line in Coconut source)

        if not _coconut_match_check_3:  #503 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #503 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #503 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #503 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #503 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #503 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #503 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #503 (line in Coconut source)
                if not _coconut_match_kwargs:  #503 (line in Coconut source)
                    _coconut_match_check_3 = True  #503 (line in Coconut source)
            if _coconut_match_check_3:  #503 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #503 (line in Coconut source)
                args = _coconut_match_set_name_args  #503 (line in Coconut source)
                x = _coconut_match_set_name_x  #503 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #503 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #503 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #504 (line in Coconut source)
                else:  #503 (line in Coconut source)
                    _coconut_match_check_3 = False  #503 (line in Coconut source)

        if not _coconut_match_check_3:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #506 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #506 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #506 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #506 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #506 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                    _coconut_match_check_3 = True  #506 (line in Coconut source)
            if _coconut_match_check_3:  #506 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #506 (line in Coconut source)
                args = _coconut_match_set_name_args  #506 (line in Coconut source)
                x = _coconut_match_set_name_x  #506 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #506 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x),  #508 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #507 (line in Coconut source)
                else:  #506 (line in Coconut source)
                    _coconut_match_check_3 = False  #506 (line in Coconut source)

        if not _coconut_match_check_3:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #510 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #510 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #510 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_28  #510 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_29  #510 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_3 = True  #510 (line in Coconut source)
            if _coconut_match_check_3:  #510 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #510 (line in Coconut source)
                args = _coconut_match_set_name_args  #510 (line in Coconut source)
                x = _coconut_match_set_name_x  #510 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #510 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict,  #512 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #511 (line in Coconut source)
                else:  #510 (line in Coconut source)
                    _coconut_match_check_3 = False  #510 (line in Coconut source)

        if not _coconut_match_check_3:  #514 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #514 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #514 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #514 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #514 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #514 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else  #514 (line in Coconut source)
                    _coconut_checkable(Just)):  #515 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #514 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[0]  #514 (line in Coconut source)
                        if not _coconut_match_kwargs:  #514 (line in Coconut source)
                            _coconut_match_check_3 = True  #514 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #514 (line in Coconut source)
                        _coconut_match_check_3 = None  #514 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #514 (line in Coconut source)
            if _coconut_match_check_3:  #514 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #514 (line in Coconut source)
                args = _coconut_match_set_name_args  #514 (line in Coconut source)
                y = _coconut_match_set_name_y  #514 (line in Coconut source)
                if origin is Maybe or origin is Just:  #514 (line in Coconut source)

                    return [nothing,] + [  #514 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #515 (line in Coconut source)
                else:  #514 (line in Coconut source)
                    _coconut_match_check_3 = False  #514 (line in Coconut source)

        if not _coconut_match_check_3:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #517 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #517 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2]  #517 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #517 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #517 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_34[0]  #517 (line in Coconut source)
                            if not _coconut_match_kwargs:  #517 (line in Coconut source)
                                _coconut_match_check_3 = True  #517 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #517 (line in Coconut source)
                            _coconut_match_check_3 = None  #517 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_33, Left, 'Left', 1, ())  #517 (line in Coconut source)
            if _coconut_match_check_3:  #517 (line in Coconut source)
                args = _coconut_match_set_name_args  #517 (line in Coconut source)
                l = _coconut_match_set_name_l  #517 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #518 (line in Coconut source)

        if not _coconut_match_check_3:  #520 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #520 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #520 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #520 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #520 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2]  #520 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #520 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Right, 'Right', 1)  # type: _coconut_matched_fields  #520 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #520 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_36[0]  #520 (line in Coconut source)
                            if not _coconut_match_kwargs:  #520 (line in Coconut source)
                                _coconut_match_check_3 = True  #520 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #520 (line in Coconut source)
                            _coconut_match_check_3 = None  #520 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_35, Right, 'Right', 1, ())  #520 (line in Coconut source)
            if _coconut_match_check_3:  #520 (line in Coconut source)
                args = _coconut_match_set_name_args  #520 (line in Coconut source)
                r = _coconut_match_set_name_r  #520 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #521 (line in Coconut source)

        if not _coconut_match_check_3:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #523 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #523 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #523 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #523 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #523 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #523 (line in Coconut source)
                if not _coconut_match_kwargs:  #523 (line in Coconut source)
                    _coconut_match_check_3 = True  #523 (line in Coconut source)
            if _coconut_match_check_3:  #523 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #523 (line in Coconut source)
                args = _coconut_match_set_name_args  #523 (line in Coconut source)
                x = _coconut_match_set_name_x  #523 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #523 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #530 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #531 (line in Coconut source)
                    return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #524 (line in Coconut source)
                            lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys),  #527 (line in Coconut source)
                            _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #526 (line in Coconut source)

                else:  #523 (line in Coconut source)
                    _coconut_match_check_3 = False  #523 (line in Coconut source)

        if not _coconut_match_check_3:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #532 (line in Coconut source)
            if _coconut_match_args_len == 3:  #532 (line in Coconut source)
                if not _coconut_match_kwargs:  #532 (line in Coconut source)
                    _coconut_match_check_3 = True  #532 (line in Coconut source)
            if _coconut_match_check_3:  #532 (line in Coconut source)

                return []  #532 (line in Coconut source)



        if not _coconut_match_check_3:  #489 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #489 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #535 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #536 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #535 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #542 (line in Coconut source)
if TYPE_CHECKING:  #542 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_20'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #542 (line in Coconut source)
        __match_args__ = ('getPositive',)  #542 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_20'):  #542 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #542 (line in Coconut source)
        @_coconut.property  #542 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_20':  #542 (line in Coconut source)
            raise _coconut.NotImplementedError()  #542 (line in Coconut source)
else:  #542 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_20')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #542 (line in Coconut source)
        __slots__ = ()  #542 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #542 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #546 (line in Coconut source)

    __slots__ = ()  #542 (line in Coconut source)
    _coconut_is_data = True  #542 (line in Coconut source)
    __match_args__ = ('getPositive',)  #542 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
    def __eq__(self, other):  #542 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
    def __hash__(self):  #542 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        getPositive: _coconut_typevar_A_20  #542 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #542 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #542 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)

    @classmethod  #548 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #549 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #550 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #552 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, T.cast(T.Any, self.getPositive)) if y > 0)  #553 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #553 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #556 (line in Coconut source)
if TYPE_CHECKING:  #556 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_21'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #556 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #556 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_21'):  #556 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #556 (line in Coconut source)
        @_coconut.property  #556 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_21':  #556 (line in Coconut source)
            raise _coconut.NotImplementedError()  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_21')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #556 (line in Coconut source)
        __slots__ = ()  #556 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_21], _coconut.typing.Generic[_coconut_typevar_A_21]):  #556 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #559 (line in Coconut source)

    __slots__ = ()  #556 (line in Coconut source)
    _coconut_is_data = True  #556 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #556 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #556 (line in Coconut source)
    def __eq__(self, other):  #556 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #556 (line in Coconut source)
    def __hash__(self):  #556 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #556 (line in Coconut source)
    if not TYPE_CHECKING:  #556 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_21  #556 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #556 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #556 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #556 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #556 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #556 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #556 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #556 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #556 (line in Coconut source)

    @classmethod  #561 (line in Coconut source)
    @_coconut_tco  #562 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #562 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #563 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #565 (line in Coconut source)
        return (NonNegative(y)  #566 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonNegative))  #567 (line in Coconut source)
            if y >= 0)  #568 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #565 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #572 (line in Coconut source)
if TYPE_CHECKING:  #572 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_22'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #572 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #572 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_22'):  #572 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #572 (line in Coconut source)
        @_coconut.property  #572 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_22':  #572 (line in Coconut source)
            raise _coconut.NotImplementedError()  #572 (line in Coconut source)
else:  #572 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_22')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #572 (line in Coconut source)
        __slots__ = ()  #572 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_22], _coconut.typing.Generic[_coconut_typevar_A_22]):  #572 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #575 (line in Coconut source)

    __slots__ = ()  #572 (line in Coconut source)
    _coconut_is_data = True  #572 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #572 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #572 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #572 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #572 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #572 (line in Coconut source)
    def __eq__(self, other):  #572 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #572 (line in Coconut source)
    def __hash__(self):  #572 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #572 (line in Coconut source)
    if not TYPE_CHECKING:  #572 (line in Coconut source)
        getNonZero: _coconut_typevar_A_22  #572 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #572 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #572 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #572 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #572 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #572 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #572 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #572 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #572 (line in Coconut source)

    @classmethod  #577 (line in Coconut source)
    @_coconut_tco  #578 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #578 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #579 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #581 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #582 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #582 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #585 (line in Coconut source)
if TYPE_CHECKING:  #585 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #585 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #585 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_23]'):  #585 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #585 (line in Coconut source)
        @_coconut.property  #585 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_23]':  #585 (line in Coconut source)
            raise _coconut.NotImplementedError()  #585 (line in Coconut source)
else:  #585 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #585 (line in Coconut source)
        __slots__ = ()  #585 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #585 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #589 (line in Coconut source)

    __slots__ = ()  #585 (line in Coconut source)
    _coconut_is_data = True  #585 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #585 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #585 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #585 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #585 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #585 (line in Coconut source)
    def __eq__(self, other):  #585 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #585 (line in Coconut source)
    def __hash__(self):  #585 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #585 (line in Coconut source)
    if not TYPE_CHECKING:  #585 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_23]  #585 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #585 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #585 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #585 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #585 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #585 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #585 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #585 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #585 (line in Coconut source)

    @classmethod  #591 (line in Coconut source)
    @_coconut_tco  #592 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #592 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #593 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #595 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #596 (line in Coconut source)


    # Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #596 (line in Coconut source)

class _Outcome(_coconut.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[_coconut.Union[str, (_coconut.typing.Callable[[], str])], ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #602 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #616 (line in Coconut source)


    __slots__ = ()  #602 (line in Coconut source)
    _coconut_is_data = True  #602 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #602 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #602 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #602 (line in Coconut source)
    def __eq__(self, other):  #602 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #602 (line in Coconut source)
    def __hash__(self):  #602 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #602 (line in Coconut source)
    if not TYPE_CHECKING:  #602 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #602 (line in Coconut source)
        args: T.Tuple[_coconut.Union[str, (_coconut.typing.Callable[[], str])], ...]  #602 (line in Coconut source)
        labels: T.Tuple[str, ...]  #602 (line in Coconut source)
        messages: T.Tuple[str, ...]  #602 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #602 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #602 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #602 (line in Coconut source)
        options: T.Dict[str, T.Any]  #602 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #602 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #602 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #602 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #602 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #602 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #602 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #602 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #602 (line in Coconut source)
    def __new__(cls,  #602 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #603 (line in Coconut source)
        args: T.Tuple[_coconut.Union[str, (_coconut.typing.Callable[[], str])], ...]=(),  #604 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #605 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #606 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #607 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #608 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #609 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #610 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #611 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #602 (line in Coconut source)
    if not TYPE_CHECKING:  #602 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #602 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #602 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #602 (line in Coconut source)

class Discard(Exception):  #619 (line in Coconut source)
    """What discard raises."""  #620 (line in Coconut source)


class _Rose(_coconut.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #623 (line in Coconut source)
    __slots__ = ()  #623 (line in Coconut source)
    _coconut_is_data = True  #623 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #623 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #623 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #623 (line in Coconut source)
    def __eq__(self, other):  #623 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #623 (line in Coconut source)
    def __hash__(self):  #623 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #623 (line in Coconut source)
    if not TYPE_CHECKING:  #623 (line in Coconut source)
        outcome: _Outcome  #623 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #623 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #623 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #623 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #623 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #623 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #623 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #623 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #623 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #623 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #623 (line in Coconut source)
    if not TYPE_CHECKING:  #623 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #623 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #623 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #623 (line in Coconut source)


class Property(_coconut.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #626 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #630 (line in Coconut source)
    __slots__ = ()  #626 (line in Coconut source)
    _coconut_is_data = True  #626 (line in Coconut source)
    __match_args__ = ('rose',)  #626 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #626 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #626 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #626 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #626 (line in Coconut source)
    def __eq__(self, other):  #626 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #626 (line in Coconut source)
    def __hash__(self):  #626 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #626 (line in Coconut source)
    if not TYPE_CHECKING:  #626 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #626 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #626 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #626 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #626 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #626 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #626 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #626 (line in Coconut source)

    def __repr__(self) -> str:  #631 (line in Coconut source)
        return "<Property>"  #631 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #631 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #634 (line in Coconut source)
    return _Rose(_Outcome(ok))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #634 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #638 (line in Coconut source)
    try:  #639 (line in Coconut source)
        result = func()  #640 (line in Coconut source)
    except Discard:  #641 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #642 (line in Coconut source)
    except Exception as err:  #643 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #644 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #638 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #648 (line in Coconut source)
    import inspect  #649 (line in Coconut source)
    hints = T.get_type_hints(func)  #650 (line in Coconut source)
    return [  #651 (line in Coconut source)
        hints.get(p.name, T.Any)  #652 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #653 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (  #654 (line in Coconut source)
            p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #648 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def _function_property(  #660 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #661 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #662 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=()  #663 (line in Coconut source)
    ) -> Property:  #664 (line in Coconut source)
    if not types:  #665 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #665 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #665 (line in Coconut source)
        arbitrary(types[0]),  #666 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #667 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #660 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def property(prop: T.Any) -> Property:  #672 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #679 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #680 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #681 (line in Coconut source)
    if TYPE_CHECKING:  #681 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #681 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #681 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #681 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #681 (line in Coconut source)
            _coconut_case_match_check_0 = True  #681 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #681 (line in Coconut source)
        if TYPE_CHECKING:  #681 (line in Coconut source)
            assert _coconut.isinstance(prop, Property)  #681 (line in Coconut source)
        return prop  #682 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #683 (line in Coconut source)
        if TYPE_CHECKING:  #683 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #683 (line in Coconut source)
            assert not _coconut.isinstance(prop, Property)  #683 (line in Coconut source)
        _coconut_case_match_check_0 = True  #683 (line in Coconut source)
        if _coconut_case_match_check_0:  #683 (line in Coconut source)
            _coconut_case_match_check_0 = False  #683 (line in Coconut source)
            if not _coconut_case_match_check_0:  #683 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #683 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #683 (line in Coconut source)

            if not _coconut_case_match_check_0:  #683 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #683 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #683 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #683 (line in Coconut source)
            if TYPE_CHECKING:  #683 (line in Coconut source)
                assert _coconut.isinstance(prop, bool) or prop is None  #683 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #684 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #685 (line in Coconut source)
        if TYPE_CHECKING:  #685 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #685 (line in Coconut source)
            assert not _coconut.isinstance(prop, bool) and prop is not None  #685 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO if TYPE_CHECKING or _coconut_type(IO) is _coconut_type else _coconut_checkable(IO)):  #685 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut_matched_fields  #685 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #685 (line in Coconut source)
                _coconut_case_match_check_0 = True  #685 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #685 (line in Coconut source)
            if TYPE_CHECKING:  #685 (line in Coconut source)
                assert _coconut.isinstance(prop, IO)  #685 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #686 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #687 (line in Coconut source)
        if TYPE_CHECKING:  #687 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #687 (line in Coconut source)
            assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #687 (line in Coconut source)
        _coconut_case_match_check_0 = True  #687 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #687 (line in Coconut source)
            _coconut_case_match_check_0 = False  #687 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #687 (line in Coconut source)
            if TYPE_CHECKING:  #687 (line in Coconut source)
                assert type(prop) is tuple and not prop  #687 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #688 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #689 (line in Coconut source)
        if TYPE_CHECKING:  #689 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #689 (line in Coconut source)
        _coconut_case_match_check_0 = True  #689 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #689 (line in Coconut source)
            _coconut_case_match_check_0 = False  #689 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #689 (line in Coconut source)
            if TYPE_CHECKING:  #689 (line in Coconut source)
                assert callable(prop)  #689 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #690 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #680 (line in Coconut source)
        if TYPE_CHECKING:  #680 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #680 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #680 (line in Coconut source)
                _coconut.match_already_handled()  #680 (line in Coconut source)
            else:  #680 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #680 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #680 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #672 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def _with_arg(show_arg: _coconut.typing.Callable[[], str], rose: _Rose) -> _Rose:  #694 (line in Coconut source)
    """An argument for a test, which is only shown now if the test failed (most of them don't)."""  #695 (line in Coconut source)
    _coconut_where_arg_0 = show_arg() if rose.outcome.ok is False else show_arg  #697 (line in Coconut source)


    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(_coconut_where_arg_0,) + rose.outcome.args))  #696 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #694 (line in Coconut source)


def _shown_args(outcome: _Outcome) -> T.List[str]:  #700 (line in Coconut source)
    return [arg if (_coconut.isinstance)(arg, str) else arg() for arg in outcome.args]  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_args)  #700 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def _rose_for(  #704 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #705 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #706 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #707 (line in Coconut source)
    n: int,  #708 (line in Coconut source)
    seed: int,  #709 (line in Coconut source)
    x: T.Any  #710 (line in Coconut source)
    ) -> _Rose:  #711 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #712 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #718 (line in Coconut source)
    # (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(_coconut_partial(show_arg, x), rose), _coconut_where_rose_0)  #720 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(  #713 (line in Coconut source)
        children=lambda: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (  #714 (line in Coconut source)
            _rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)),  #715 (line in Coconut source)
        lambda: _coconut_where_tagged_0.children()))))  #716 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #704 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def _for_all_rose(  #723 (line in Coconut source)
    gen: Gen,  #724 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #725 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #726 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #727 (line in Coconut source)
    n: int,  #728 (line in Coconut source)
    r: _random.Random  #729 (line in Coconut source)
    ) -> _Rose:  #730 (line in Coconut source)
    _coconut_where_x_0 = asGen(gen).run(n, r)  #732 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #731 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #723 (line in Coconut source)


def forAllShrinkShow(  #735 (line in Coconut source)
    gen: Gen,  #736 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #737 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #738 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #739 (line in Coconut source)
    ) -> Property:  #740 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #743 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #735 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def forAllShrink(  #747 (line in Coconut source)
    gen: Gen,  #748 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #749 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #750 (line in Coconut source)
    ) -> Property:  #751 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #747 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #758 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #762 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #758 (line in Coconut source)


@_coconut_tco  #766 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #766 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #766 (line in Coconut source)


@_coconut_tco  #770 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #770 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #770 (line in Coconut source)


@_coconut_tco  #774 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #774 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #774 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #778 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #778 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #782 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #786 (line in Coconut source)
    if cond:  #787 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #787 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #787 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #782 (line in Coconut source)


@_coconut_tco  #793 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #793 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #797 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #798 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #793 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #804 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #808 (line in Coconut source)
    if x == y:  #809 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #809 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " /= " + show(y), False)  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #804 (line in Coconut source)


@_coconut_tco  #812 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #812 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #816 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #812 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #820 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #820 (line in Coconut source)


@_coconut_tco  #828 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #828 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #831 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #828 (line in Coconut source)


@_coconut_tco  #835 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #835 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #838 (line in Coconut source)
    if cond:  #839 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #839 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #835 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #842 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #845 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #842 (line in Coconut source)


@_coconut_tco  #849 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #849 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #852 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #849 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def once(prop: T.Any) -> Property:  #856 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #859 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #856 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #863 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #870 (line in Coconut source)


    return (_Rose(_Outcome(  #864 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #865 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #866 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #867 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #868 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #864 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #863 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #873 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #877 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #873 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #881 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #887 (line in Coconut source)


    return (_Rose(  #882 (line in Coconut source)
        _Outcome(  #883 (line in Coconut source)
            False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if  #884 (line in Coconut source)
        (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #882 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #881 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #890 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #894 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #895 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #890 (line in Coconut source)


class Args(_coconut.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #901 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #914 (line in Coconut source)


    __slots__ = ()  #901 (line in Coconut source)
    _coconut_is_data = True  #901 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #901 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #901 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #901 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #901 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #901 (line in Coconut source)
    def __eq__(self, other):  #901 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #901 (line in Coconut source)
    def __hash__(self):  #901 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #901 (line in Coconut source)
    if not TYPE_CHECKING:  #901 (line in Coconut source)
        maxSuccess: int  #901 (line in Coconut source)
        maxDiscardRatio: int  #901 (line in Coconut source)
        maxSize: int  #901 (line in Coconut source)
        maxShrinks: int  #901 (line in Coconut source)
        chatty: bool  #901 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #901 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #901 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #901 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #901 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #901 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #901 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #901 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #901 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #901 (line in Coconut source)
    def __new__(cls,  #901 (line in Coconut source)
        maxSuccess: int=100,  #902 (line in Coconut source)
        maxDiscardRatio: int=10,  #903 (line in Coconut source)
        maxSize: int=100,  #904 (line in Coconut source)
        maxShrinks: int=1000,  #905 (line in Coconut source)
        chatty: bool=True,  #906 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #907 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #908 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #901 (line in Coconut source)
    if not TYPE_CHECKING:  #901 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #901 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #901 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #901 (line in Coconut source)

stdArgs = Args()  #917 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #920 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #923 (line in Coconut source)

    __slots__ = ()  #920 (line in Coconut source)
    if TYPE_CHECKING:  #920 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #920 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #920 (line in Coconut source)
    else:  #920 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #920 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #920 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #925 (line in Coconut source)
    __slots__ = ()  #925 (line in Coconut source)
    _coconut_is_data = True  #925 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #925 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #925 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #925 (line in Coconut source)
    def __eq__(self, other):  #925 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #925 (line in Coconut source)
    def __hash__(self):  #925 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #925 (line in Coconut source)
    if not TYPE_CHECKING:  #925 (line in Coconut source)
        numTests: int  #925 (line in Coconut source)
        labels: T.Dict[str, int]  #925 (line in Coconut source)
        output: str  #925 (line in Coconut source)
        numDiscarded: int  #925 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #925 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #925 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #925 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #925 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #925 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #925 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #925 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #925 (line in Coconut source)
    def __new__(cls,  #925 (line in Coconut source)
        numTests: int,  #926 (line in Coconut source)
        labels: T.Dict[str, int],  #927 (line in Coconut source)
        output: str,  #928 (line in Coconut source)
        numDiscarded: int=0,  #929 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #930 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #925 (line in Coconut source)
    if not TYPE_CHECKING:  #925 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #925 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #925 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #925 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #933 (line in Coconut source)
    __slots__ = ()  #933 (line in Coconut source)
    _coconut_is_data = True  #933 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #933 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #933 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #933 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #933 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #933 (line in Coconut source)
    def __eq__(self, other):  #933 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #933 (line in Coconut source)
    def __hash__(self):  #933 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #933 (line in Coconut source)
    if not TYPE_CHECKING:  #933 (line in Coconut source)
        numTests: int  #933 (line in Coconut source)
        numDiscarded: int  #933 (line in Coconut source)
        output: str  #933 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #933 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #933 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #933 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #933 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #933 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #933 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #933 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #933 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #935 (line in Coconut source)
    __slots__ = ()  #935 (line in Coconut source)
    _coconut_is_data = True  #935 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #935 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #935 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #935 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #935 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #935 (line in Coconut source)
    def __eq__(self, other):  #935 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #935 (line in Coconut source)
    def __hash__(self):  #935 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #935 (line in Coconut source)
    if not TYPE_CHECKING:  #935 (line in Coconut source)
        numTests: int  #935 (line in Coconut source)
        numShrinks: int  #935 (line in Coconut source)
        failingTestCase: T.List[str]  #935 (line in Coconut source)
        reason: str  #935 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #935 (line in Coconut source)
        output: str  #935 (line in Coconut source)
        usedSeed: int  #935 (line in Coconut source)
        usedSize: int  #935 (line in Coconut source)
        numDiscarded: int  #935 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #935 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #935 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #935 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #935 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #935 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #935 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #935 (line in Coconut source)
    def __new__(cls,  #935 (line in Coconut source)
        numTests: int,  #936 (line in Coconut source)
        numShrinks: int,  #937 (line in Coconut source)
        failingTestCase: T.List[str],  #938 (line in Coconut source)
        reason: str,  #939 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #940 (line in Coconut source)
        output: str,  #941 (line in Coconut source)
        usedSeed: int=0,  #942 (line in Coconut source)
        usedSize: int=0,  #943 (line in Coconut source)
        numDiscarded: int=0):  #944 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #935 (line in Coconut source)
    if not TYPE_CHECKING:  #935 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #935 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #935 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #935 (line in Coconut source)

class NoExpectedFailure(_coconut_union_Result, _coconut.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #947 (line in Coconut source)
    __slots__ = ()  #947 (line in Coconut source)
    _coconut_is_data = True  #947 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #947 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #947 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #947 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #947 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #947 (line in Coconut source)
    def __eq__(self, other):  #947 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #947 (line in Coconut source)
    def __hash__(self):  #947 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #947 (line in Coconut source)
    if not TYPE_CHECKING:  #947 (line in Coconut source)
        numTests: int  #947 (line in Coconut source)
        output: str  #947 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #947 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #947 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #947 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #947 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #947 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #947 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #947 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #947 (line in Coconut source)


if TYPE_CHECKING:  #920 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = Success | GaveUp | Failure | NoExpectedFailure  #920 (line in Coconut source)
else:  #920 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #920 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #920 (line in Coconut source)
    Result = _coconut_union_Result  #920 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #950 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #953 (line in Coconut source)
    return (_coconut.isinstance)(result, Success)  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #950 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #957 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #957 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #961 (line in Coconut source)
    _coconut_where_steps_0 = (  #963 (line in Coconut source)
        (list)(  #967 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()), iterate(_first_failing_child, rose))), _coconut.slice(None,  #964 (line in Coconut source)
            max_shrinks + 1))))  #965 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #962 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #961 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #971 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #971 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #975 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #975 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #978 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #978 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #982 (line in Coconut source)
    return "".join(  #983 (line in Coconut source)
        ["\n" + str(round(100 * k / passed)) + "% " + name  #984 (line in Coconut source)
        for name, k in _by_frequency(labels)])  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #982 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #989 (line in Coconut source)
    return "".join(  #990 (line in Coconut source)
        [f"\n\n{name} ({total} in total):" + "".join(  #991 (line in Coconut source)
            [f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)])  #992 (line in Coconut source)
        for name, counts in tables.items()  #994 (line in Coconut source)
        for total in [sum(counts.values()),]])  #995 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #989 (line in Coconut source)


class _Run(_coconut.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #999 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #1007 (line in Coconut source)

    __slots__ = ()  #999 (line in Coconut source)
    _coconut_is_data = True  #999 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #999 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #999 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #999 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #999 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #999 (line in Coconut source)
    def __eq__(self, other):  #999 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #999 (line in Coconut source)
    def __hash__(self):  #999 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #999 (line in Coconut source)
    if not TYPE_CHECKING:  #999 (line in Coconut source)
        passed: int  #999 (line in Coconut source)
        discarded: int  #999 (line in Coconut source)
        labels: T.Dict[str, int]  #999 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #999 (line in Coconut source)
        options: T.Dict[str, T.Any]  #999 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #999 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #999 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #999 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #999 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #999 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #999 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #999 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #999 (line in Coconut source)
    def __new__(cls,  #999 (line in Coconut source)
        passed: int=0,  #1000 (line in Coconut source)
        discarded: int=0,  #1001 (line in Coconut source)
        labels: T.Dict[str, int]={},  #1002 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #1003 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #1004 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #1005 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #999 (line in Coconut source)
    if not TYPE_CHECKING:  #999 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #999 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #999 (line in Coconut source)

    @_coconut_tco  #1009 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #1009 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #1009 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #1009 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #1012 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #1013 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #1012 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #1016 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #1020 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #1021 (line in Coconut source)
    _coconut_where_failed_0 = ident(  #1022 (line in Coconut source)
        _coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #1023 (line in Coconut source)
    _coconut_where_shown_0 = _shown_args(_coconut_where_failed_0)  #1025 (line in Coconut source)
    _coconut_where_reason_0 = ((  #1026 (line in Coconut source)
        "Falsified"  #1027 (line in Coconut source)
        if _coconut_where_failed_0.error is None  #1028 (line in Coconut source)
        else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if  #1029 (line in Coconut source)
        (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #1026 (line in Coconut source)
    _coconut_where_output_0 = (  #1031 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #1032 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #1033 (line in Coconut source)
        + "".join(["\n" + line for line in _coconut_where_shown_0 + list(_coconut_where_failed_0.messages)]))  #1034 (line in Coconut source)


    # Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #1017 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, _coconut_where_shown_0, _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #1018 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #1016 (line in Coconut source)


class Confidence(_coconut.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #1041 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #1046 (line in Coconut source)


    __slots__ = ()  #1041 (line in Coconut source)
    _coconut_is_data = True  #1041 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #1041 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1041 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1041 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1041 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1041 (line in Coconut source)
    def __eq__(self, other):  #1041 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1041 (line in Coconut source)
    def __hash__(self):  #1041 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1041 (line in Coconut source)
    if not TYPE_CHECKING:  #1041 (line in Coconut source)
        certainty: int  #1041 (line in Coconut source)
        tolerance: float  #1041 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1041 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1041 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1041 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1041 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1041 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #1041 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1041 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #1041 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #1049 (line in Coconut source)


class _Coverage(_coconut.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #1052 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #1053 (line in Coconut source)

    __slots__ = ()  #1052 (line in Coconut source)
    _coconut_is_data = True  #1052 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #1052 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1052 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1052 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1052 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1052 (line in Coconut source)
    def __eq__(self, other):  #1052 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1052 (line in Coconut source)
    def __hash__(self):  #1052 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1052 (line in Coconut source)
    if not TYPE_CHECKING:  #1052 (line in Coconut source)
        what: str  #1052 (line in Coconut source)
        count: int  #1052 (line in Coconut source)
        total: int  #1052 (line in Coconut source)
        wanted: float  #1052 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1052 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1052 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1052 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1052 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1052 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #1052 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1052 (line in Coconut source)

    def bound(self, p: float) -> float:  #1055 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #1056 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #1060 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #1061 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #1062 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (  #1057 (line in Coconut source)
            1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #1058 (line in Coconut source)


    def warning(  #1064 (line in Coconut source)
        self  #1065 (line in Coconut source)
        ) -> str:  #1066 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #1066 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #1064 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #1069 (line in Coconut source)
    return [  #1070 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #1071 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #1072 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #1073 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #1074 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #1069 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #1078 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #1079 (line in Coconut source)
    return "".join(  #1080 (line in Coconut source)
        ["\n" + c.warning()  #1081 (line in Coconut source)
        for c in _coverage(run)  #1082 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100])  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #1078 (line in Coconut source)


@_coconut_tco  #1087 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #1087 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #1091 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #1087 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100  #1088 (line in Coconut source)
        for c in _coverage(run)))  #1089 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #1087 (line in Coconut source)


def _passed(run: _Run) -> Result:  #1094 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #1095 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(  #1105 (line in Coconut source)
        ["\n" + c.warning()  #1106 (line in Coconut source)
        for c in _coverage(run)  #1107 (line in Coconut source)
        if c.count < c.total * c.wanted / 100])  #1108 (line in Coconut source)


    return Success(  #1096 (line in Coconut source)
        run.passed,  #1097 (line in Coconut source)
        dict(run.labels),  #1098 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #1099 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #1100 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #1101 (line in Coconut source)
        run.discarded,  #1102 (line in Coconut source)
        run.tables)  #1103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #1094 (line in Coconut source)


if TYPE_CHECKING:  #1112 (line in Coconut source)
    @_coconut_tco  #1112 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #1112 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1112 (line in Coconut source)

        if not run.options.get("expect", True):  #1115 (line in Coconut source)
            return run.finish(  #1115 (line in Coconut source)
                NoExpectedFailure(  #1116 (line in Coconut source)
                    run.passed,  #1117 (line in Coconut source)
                    f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1118 (line in Coconut source)
        if "checkCoverage" not in run.options:  #1121 (line in Coconut source)
            return run.finish(_passed(run))  #1121 (line in Coconut source)
        if _not_covered(run):  #1122 (line in Coconut source)
            return run.finish(  #1122 (line in Coconut source)
                Failure(  #1123 (line in Coconut source)
                    run.passed,  #1124 (line in Coconut source)
                    0, [],  #1125 (line in Coconut source)
                    "Insufficient coverage",  #1127 (line in Coconut source)
                    None,  #1128 (line in Coconut source)
                    f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1129 (line in Coconut source)
                        run)))  #1130 (line in Coconut source)
        _coconut_case_run_0 = _coconut_sentinel  #1134 (line in Coconut source)
        if _surely_covered(_coconut_case_run_0):  #1134 (line in Coconut source)
            return _coconut_case_run_0.finish(_passed(_coconut_case_run_0))  #1134 (line in Coconut source)
        # until it's sure either way, keep doubling the number of tests
        _coconut_case_run_1 = _coconut_sentinel  #1136 (line in Coconut source)
        return _coconut_case_run_1._replace(options=_coconut_case_run_1.options | {"maxSuccess": 2 * _coconut_case_run_1.passed})  #1136 (line in Coconut source)


else:  #1112 (line in Coconut source)
    @_coconut_tco  #1112 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #1112 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1112 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1112 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1112 (line in Coconut source)
        if not _coconut_match_check_4:  #1115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1115 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1115 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_42  #1115 (line in Coconut source)
                if not _coconut_match_kwargs:  #1115 (line in Coconut source)
                    _coconut_match_check_4 = True  #1115 (line in Coconut source)
            if _coconut_match_check_4:  #1115 (line in Coconut source)
                run = _coconut_match_set_name_run  #1115 (line in Coconut source)
                if not run.options.get("expect", True):  #1115 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1115 (line in Coconut source)
                        NoExpectedFailure(  #1116 (line in Coconut source)
                            run.passed,  #1117 (line in Coconut source)
                            f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1118 (line in Coconut source)
                else:  #1115 (line in Coconut source)
                    _coconut_match_check_4 = False  #1115 (line in Coconut source)

        if not _coconut_match_check_4:  #1121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1121 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1121 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_43  #1121 (line in Coconut source)
                if not _coconut_match_kwargs:  #1121 (line in Coconut source)
                    _coconut_match_check_4 = True  #1121 (line in Coconut source)
            if _coconut_match_check_4:  #1121 (line in Coconut source)
                run = _coconut_match_set_name_run  #1121 (line in Coconut source)
                if "checkCoverage" not in run.options:  #1121 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1121 (line in Coconut source)
                else:  #1121 (line in Coconut source)
                    _coconut_match_check_4 = False  #1121 (line in Coconut source)

        if not _coconut_match_check_4:  #1122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1122 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1122 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_44  #1122 (line in Coconut source)
                if not _coconut_match_kwargs:  #1122 (line in Coconut source)
                    _coconut_match_check_4 = True  #1122 (line in Coconut source)
            if _coconut_match_check_4:  #1122 (line in Coconut source)
                run = _coconut_match_set_name_run  #1122 (line in Coconut source)
                if _not_covered(run):  #1122 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1122 (line in Coconut source)
                        Failure(  #1123 (line in Coconut source)
                            run.passed,  #1124 (line in Coconut source)
                            0, [],  #1125 (line in Coconut source)
                            "Insufficient coverage",  #1127 (line in Coconut source)
                            None,  #1128 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1129 (line in Coconut source)
                                run)))  #1130 (line in Coconut source)
                else:  #1122 (line in Coconut source)
                    _coconut_match_check_4 = False  #1122 (line in Coconut source)

        if not _coconut_match_check_4:  #1134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1134 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1134 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_45  #1134 (line in Coconut source)
                if not _coconut_match_kwargs:  #1134 (line in Coconut source)
                    _coconut_match_check_4 = True  #1134 (line in Coconut source)
            if _coconut_match_check_4:  #1134 (line in Coconut source)
                run = _coconut_match_set_name_run  #1134 (line in Coconut source)
                if _surely_covered(run):  #1134 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1134 (line in Coconut source)

                else:  #1134 (line in Coconut source)
                    _coconut_match_check_4 = False  #1134 (line in Coconut source)

        if not _coconut_match_check_4:  #1136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1136 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1136 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_46  #1136 (line in Coconut source)
                if not _coconut_match_kwargs:  #1136 (line in Coconut source)
                    _coconut_match_check_4 = True  #1136 (line in Coconut source)
            if _coconut_match_check_4:  #1136 (line in Coconut source)
                run = _coconut_match_set_name_run  #1136 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #1136 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed', _coconut_match_args, _coconut_match_kwargs)  #1112 (line in Coconut source)




if TYPE_CHECKING:  #1139 (line in Coconut source)
    @_coconut_tco  #1139 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #1139 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1139 (line in Coconut source)

        if run.passed >= run.options["maxSuccess"]:  #1142 (line in Coconut source)
            return _enough_passed(run)  #1142 (line in Coconut source)
        if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1147 (line in Coconut source)
            return run.finish(  #1148 (line in Coconut source)
                GaveUp(  #1149 (line in Coconut source)
                    run.passed,  #1150 (line in Coconut source)
                    run.discarded,  #1151 (line in Coconut source)
                    "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1152 (line in Coconut source)
                        run.discarded  #1153 (line in Coconut source)
                    ) + " discarded tests."))  #1154 (line in Coconut source)
        max_size = run.options["maxSize"]  #1158 (line in Coconut source)
        size = min(  #1159 (line in Coconut source)
            max_size,  #1160 (line in Coconut source)
            (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1161 (line in Coconut source)
        first = run.passed == run.discarded == 0  #1163 (line in Coconut source)
        used_seed, used_size = (  #1164 (line in Coconut source)
            run.options["replay"]  #1165 (line in Coconut source)
            if first and run.options["replay"]  #1166 (line in Coconut source)
            else (rng.getrandbits(64), size))  #1167 (line in Coconut source)
        rose = p.rose(used_size, _random.Random(used_seed))  #1169 (line in Coconut source)
        return _after_test(  #1170 (line in Coconut source)
            rose,  #1171 (line in Coconut source)
            used_seed,  #1172 (line in Coconut source)
            used_size,  #1173 (line in Coconut source)
            run._replace(options=run.options | rose.outcome.options))  #1174 (line in Coconut source)


else:  #1139 (line in Coconut source)
    @_coconut_tco  #1139 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #1139 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1139 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1139 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1139 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1139 (line in Coconut source)
        if not _coconut_match_check_5:  #1142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1142 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1142 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_47  #1142 (line in Coconut source)
                if not _coconut_match_kwargs:  #1142 (line in Coconut source)
                    _coconut_match_check_5 = True  #1142 (line in Coconut source)
            if _coconut_match_check_5:  #1142 (line in Coconut source)
                run = _coconut_match_set_name_run  #1142 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #1142 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #1142 (line in Coconut source)
                else:  #1142 (line in Coconut source)
                    _coconut_match_check_5 = False  #1142 (line in Coconut source)

        if not _coconut_match_check_5:  #1143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1143 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1143 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_48  #1143 (line in Coconut source)
                if not _coconut_match_kwargs:  #1143 (line in Coconut source)
                    _coconut_match_check_5 = True  #1143 (line in Coconut source)
            if _coconut_match_check_5:  #1143 (line in Coconut source)
                run = _coconut_match_set_name_run  #1143 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1147 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1148 (line in Coconut source)
                        GaveUp(  #1149 (line in Coconut source)
                            run.passed,  #1150 (line in Coconut source)
                            run.discarded,  #1151 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1152 (line in Coconut source)
                                run.discarded  #1153 (line in Coconut source)
                            ) + " discarded tests."))  #1154 (line in Coconut source)
                else:  #1147 (line in Coconut source)
                    _coconut_match_check_5 = False  #1143 (line in Coconut source)

        if not _coconut_match_check_5:  #1157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1157 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #1157 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1157 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1157 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_49  #1157 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_50  #1157 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_51  #1157 (line in Coconut source)
                if not _coconut_match_kwargs:  #1157 (line in Coconut source)
                    _coconut_match_check_5 = True  #1157 (line in Coconut source)
            if _coconut_match_check_5:  #1157 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #1157 (line in Coconut source)
                p = _coconut_match_set_name_p  #1157 (line in Coconut source)
                run = _coconut_match_set_name_run  #1157 (line in Coconut source)

                max_size = run.options["maxSize"]  #1158 (line in Coconut source)
                size = min(  #1159 (line in Coconut source)
                    max_size,  #1160 (line in Coconut source)
                    (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1161 (line in Coconut source)
                first = run.passed == run.discarded == 0  #1163 (line in Coconut source)
                used_seed, used_size = (  #1164 (line in Coconut source)
                    run.options["replay"]  #1165 (line in Coconut source)
                    if first and run.options["replay"]  #1166 (line in Coconut source)
                    else (rng.getrandbits(64), size))  #1167 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #1169 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(  #1170 (line in Coconut source)
                    rose,  #1171 (line in Coconut source)
                    used_seed,  #1172 (line in Coconut source)
                    used_size,  #1173 (line in Coconut source)
                    run._replace(options=run.options | rose.outcome.options))  #1174 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once', _coconut_match_args, _coconut_match_kwargs)  #1139 (line in Coconut source)




@_coconut_tco  #1178 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #1178 (line in Coconut source)
    outcome = rose.outcome  #1179 (line in Coconut source)
    if run.options.get("verbose"):  #1180 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[  #1181 (line in Coconut source)
            outcome.ok]  #1182 (line in Coconut source)
        write_report(  #1184 (line in Coconut source)
            shown + ":" + "".join(["\n" + line for line in _shown_args(outcome)]) + "\n\n")  #1185 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #1187 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1188 (line in Coconut source)
    if TYPE_CHECKING:  #1188 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1188 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #1188 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1188 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1188 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #1188 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1189 (line in Coconut source)
        if TYPE_CHECKING:  #1189 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1189 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #1189 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1189 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1189 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #1189 (line in Coconut source)
                passed=run.passed + 1,  #1190 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #1191 (line in Coconut source)
                tables=reduce(  #1192 (line in Coconut source)
                    lambda tables, table: tables | {  #1193 (line in Coconut source)
                        table[0]: _tally(tables.get(table[0], {}), table[1])},  #1194 (line in Coconut source)
                    outcome.tables,  #1196 (line in Coconut source)
                    run.tables))  #1197 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1200 (line in Coconut source)
        if TYPE_CHECKING:  #1200 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1200 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1200 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1200 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1200 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #1200 (line in Coconut source)
            if TYPE_CHECKING:  #1200 (line in Coconut source)
                assert not run.options.get("expect", True)  #1200 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1200 (line in Coconut source)
                Success(  #1201 (line in Coconut source)
                    run.passed + 1, {},  #1202 (line in Coconut source)
                    f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).",  #1204 (line in Coconut source)
                    run.discarded))  #1205 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #1178 (line in Coconut source)


def _check(args: Args, prop: T.Any) -> Result:  #1211 (line in Coconut source)
    return ((T.cast)(Result,  #1219 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1216 (line in Coconut source)
        iterate(  #1212 (line in Coconut source)
            _coconut_partial(_test_once, _random.Random(args.seed), property(prop)),  #1213 (line in Coconut source)
            _Run(options=args._asdict())))), (0)))  #1214 (line in Coconut source)
        .result))  #1218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1211 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1223 (line in Coconut source)
    return ident(  #1224 (line in Coconut source)
        result,  #1225 (line in Coconut source)
        side_effect=lambda _: write_report(result.output + "\n") if args.chatty else None)  #1226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1223 (line in Coconut source)


@_coconut_tco  #1230 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1230 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1233 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1230 (line in Coconut source)


@_coconut_tco  #1237 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1237 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1240 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1237 (line in Coconut source)


@_coconut_tco  #1244 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1244 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1247 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1244 (line in Coconut source)


@_coconut_tco  #1251 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1251 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1256 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1251 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1260 (line in Coconut source)
    result = _check(args, prop)  #1261 (line in Coconut source)
    if not isSuccess(result):  #1262 (line in Coconut source)
        raise AssertionError(result.output)  #1263 (line in Coconut source)
    return ()  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1260 (line in Coconut source)


@_coconut_tco  #1267 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1267 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1272 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1273 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1267 (line in Coconut source)


chooseInt = choose  #1280 (line in Coconut source)
chooseInteger = choose  #1281 (line in Coconut source)
chooseBoundedIntegral = choose  #1282 (line in Coconut source)


@_coconut_tco  #1285 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1285 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1288 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1289 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1285 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1293 (line in Coconut source)

def chooseAny(tp: TypeForm[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #1293 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1297 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #1298 (line in Coconut source)
    from prelude.System.Random import random  #1298 (line in Coconut source)
    return Gen(lambda _, r: random(tp, mkStdGen(r.getrandbits(64)))[0])  #1299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1293 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1302 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_A_25]:  #1302 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1307 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1302 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1311 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1311 (line in Coconut source)

@_coconut_tco  #1315 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_26], func: _coconut.typing.Callable[[_coconut_typevar_A_26], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1311 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1315 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1316 (line in Coconut source)
        return bool(m)  #1316 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1316 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(  #1316 (line in Coconut source)
        lambda m: T.cast(T.Any, m).x,  #1317 (line in Coconut source)
        suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1311 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1321 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1321 (line in Coconut source)


@_coconut_tco  #1325 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1325 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1329 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1325 (line in Coconut source)


@_coconut_tco  #1333 (line in Coconut source)
def applyArbitrary3(  #1333 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1334 (line in Coconut source)
    a: T.Any,  #1335 (line in Coconut source)
    b: T.Any,  #1336 (line in Coconut source)
    c: T.Any  #1337 (line in Coconut source)
    ) -> Gen[T.Any]:  #1338 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1341 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1333 (line in Coconut source)


@_coconut_tco  #1345 (line in Coconut source)
def applyArbitrary4(  #1345 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #1346 (line in Coconut source)
    a: T.Any,  #1347 (line in Coconut source)
    b: T.Any,  #1348 (line in Coconut source)
    c: T.Any,  #1349 (line in Coconut source)
    d: T.Any  #1350 (line in Coconut source)
    ) -> Gen[T.Any]:  #1351 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1354 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1345 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1358 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_27]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_27]]:  #1358 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1362 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1358 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1366 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_28], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #1366 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1368 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1366 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1371 (line in Coconut source)

@_coconut_tco  #1374 (line in Coconut source)
def infiniteList(tp: TypeForm[_coconut_typevar_A_29]=int) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_29]]:  #1371 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1374 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1371 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1378 (line in Coconut source)

@_coconut_tco  #1381 (line in Coconut source)
def orderedList(tp: TypeForm[_coconut_typevar_A_30]=int) -> Gen[T.List[_coconut_typevar_A_30]]:  #1378 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1381 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1382 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1378 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1386 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1389 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1389 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1392 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1395 (line in Coconut source)

@_coconut_tco  #1398 (line in Coconut source)
def arbitraryBoundedEnum(tp: TypeForm[_coconut_typevar_A_31]) -> Gen[_coconut_typevar_A_31]:  #1395 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1398 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1395 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", bound='int', infer_variance=True)  #1402 (line in Coconut source)

@_coconut_tco  #1406 (line in Coconut source)
def arbitraryBoundedIntegral(tp: type[_coconut_typevar_A_32]) -> Gen[_coconut_typevar_A_32]:  #1402 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1406 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1402 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1410 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1410 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1410 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat(  #1414 (line in Coconut source)
    (fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1415 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1414 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1419 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1419 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1422 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1428 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1431 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1434 (line in Coconut source)
    return []  #1435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1431 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1438 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1438 (line in Coconut source)

@_coconut_tco  #1442 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_33], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut.typing.Iterable[_coconut_typevar_A_33]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1438 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1442 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1438 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1446 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1446 (line in Coconut source)

@_coconut_tco  #1450 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[_coconut_typevar_A_34], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_34], tp: TypeForm[_coconut_typevar_A_34], x: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #1446 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1450 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1446 (line in Coconut source)


@_coconut_tco  #1454 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1454 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1457 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1454 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1461 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1465 (line in Coconut source)
    return (  #1466 (line in Coconut source)
        (list)(  #1469 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1468 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1467 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1461 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1476 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1476 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_35, _coconut_typevar_B_4]):  #1476 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1483 (line in Coconut source)

    def __init__(  #1485 (line in Coconut source)
        self,  #1486 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1487 (line in Coconut source)
        default: T.Any,  #1488 (line in Coconut source)
        result_type: T.Any,  #1489 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None  #1490 (line in Coconut source)
        ) -> None:  #1491 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1492 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1493 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1494 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1495 (line in Coconut source)


    @classmethod  #1497 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1498 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1507 (line in Coconut source)

        return Gen(  #1499 (line in Coconut source)
            lambda n, r: Fun({},  #1500 (line in Coconut source)
                _coconut_where_results_0.run(0, r),  #1502 (line in Coconut source)
                result_type,  #1503 (line in Coconut source)
                _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1504 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1509 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1510 (line in Coconut source)
        if key not in self._known:  #1511 (line in Coconut source)
            if self._choose is None:  #1512 (line in Coconut source)
                return self._default  #1513 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1514 (line in Coconut source)
        return self._known[key][1]  #1515 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]]:  #1517 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1518 (line in Coconut source)
        return iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #1519 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1520 (line in Coconut source)
            lambda: (  #1521 (line in Coconut source)
                self._with(dict(entries), self._default)  #1522 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1523 (line in Coconut source)
            lambda: (  #1525 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1526 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1527 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1528 (line in Coconut source)
            lambda: (  #1530 (line in Coconut source)
                self._with(self._known, z)  #1531 (line in Coconut source)
                for z in shrink(self._result_type, self._default))))))  #1532 (line in Coconut source)


    def _with(  #1536 (line in Coconut source)
        self,  #1537 (line in Coconut source)
        known: T.Mapping[str, T.Any],  #1538 (line in Coconut source)
        default: T.Any) -> Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]:  #1539 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1540 (line in Coconut source)


    def __show__(self) -> str:  #1542 (line in Coconut source)
        return "{" + "".join([key + "->" + show(y) + ", " for key, (_, y) in self._known.items()]) + "_->" + show(  #1543 (line in Coconut source)
            self._default  #1544 (line in Coconut source)
            ) + "}"  #1545 (line in Coconut source)


    @_coconut_tco  #1547 (line in Coconut source)
    def __repr__(self) -> str:  #1547 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1547 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1547 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1550 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1550 (line in Coconut source)


@_coconut_tco  #1554 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1554 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1558 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1554 (line in Coconut source)


@_coconut_tco  #1562 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1562 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1565 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1562 (line in Coconut source)


@_coconut_tco  #1569 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1569 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1572 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1573 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1569 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1579 (line in Coconut source)
if TYPE_CHECKING:  #1579 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_36'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #1579 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1579 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_36'):  #1579 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1579 (line in Coconut source)
        @_coconut.property  #1579 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_36':  #1579 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1579 (line in Coconut source)
else:  #1579 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_36')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #1579 (line in Coconut source)
        __slots__ = ()  #1579 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #1579 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1582 (line in Coconut source)

    __slots__ = ()  #1579 (line in Coconut source)
    _coconut_is_data = True  #1579 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1579 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1579 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1579 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1579 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1579 (line in Coconut source)
    def __eq__(self, other):  #1579 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1579 (line in Coconut source)
    def __hash__(self):  #1579 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1579 (line in Coconut source)
    if not TYPE_CHECKING:  #1579 (line in Coconut source)
        getNegative: _coconut_typevar_A_36  #1579 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1579 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1579 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1579 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1579 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1579 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1579 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1579 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1579 (line in Coconut source)

    @classmethod  #1584 (line in Coconut source)
    @_coconut_tco  #1585 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1585 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1586 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1588 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, T.cast(T.Any, self.getNegative)) if y < 0)  #1589 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1589 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #1592 (line in Coconut source)
if TYPE_CHECKING:  #1592 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_37'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_37]):  #1592 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1592 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_37'):  #1592 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1592 (line in Coconut source)
        @_coconut.property  #1592 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_37':  #1592 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1592 (line in Coconut source)
else:  #1592 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_37')]), _coconut.typing.Generic[_coconut_typevar_A_37]):  #1592 (line in Coconut source)
        __slots__ = ()  #1592 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_37], _coconut.typing.Generic[_coconut_typevar_A_37]):  #1592 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1595 (line in Coconut source)

    __slots__ = ()  #1592 (line in Coconut source)
    _coconut_is_data = True  #1592 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1592 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1592 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1592 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1592 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1592 (line in Coconut source)
    def __eq__(self, other):  #1592 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1592 (line in Coconut source)
    def __hash__(self):  #1592 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1592 (line in Coconut source)
    if not TYPE_CHECKING:  #1592 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_37  #1592 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1592 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1592 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1592 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1592 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1592 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1592 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1592 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1592 (line in Coconut source)

    @classmethod  #1597 (line in Coconut source)
    @_coconut_tco  #1598 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1598 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1599 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1601 (line in Coconut source)
        return (NonPositive(y)  #1602 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonPositive))  #1603 (line in Coconut source)
            if y <= 0)  #1604 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1601 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #1608 (line in Coconut source)
if TYPE_CHECKING:  #1608 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_38'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_38]):  #1608 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1608 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_38'):  #1608 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1608 (line in Coconut source)
        @_coconut.property  #1608 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_38':  #1608 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1608 (line in Coconut source)
else:  #1608 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_38')]), _coconut.typing.Generic[_coconut_typevar_A_38]):  #1608 (line in Coconut source)
        __slots__ = ()  #1608 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_38], _coconut.typing.Generic[_coconut_typevar_A_38]):  #1608 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1612 (line in Coconut source)

    __slots__ = ()  #1608 (line in Coconut source)
    _coconut_is_data = True  #1608 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1608 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1608 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1608 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1608 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1608 (line in Coconut source)
    def __eq__(self, other):  #1608 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1608 (line in Coconut source)
    def __hash__(self):  #1608 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1608 (line in Coconut source)
    if not TYPE_CHECKING:  #1608 (line in Coconut source)
        getBlind: _coconut_typevar_A_38  #1608 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1608 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1608 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1608 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1608 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1608 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1608 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1608 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1608 (line in Coconut source)

    @classmethod  #1614 (line in Coconut source)
    @_coconut_tco  #1615 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1615 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1615 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1617 (line in Coconut source)
        return []  #1617 (line in Coconut source)


    def __show__(self) -> str:  #1619 (line in Coconut source)
        return "(*)"  #1619 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1619 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #1622 (line in Coconut source)
if TYPE_CHECKING:  #1622 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_39'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_39]):  #1622 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1622 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_39'):  #1622 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1622 (line in Coconut source)
        @_coconut.property  #1622 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_39':  #1622 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1622 (line in Coconut source)
else:  #1622 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_39')]), _coconut.typing.Generic[_coconut_typevar_A_39]):  #1622 (line in Coconut source)
        __slots__ = ()  #1622 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_39], _coconut.typing.Generic[_coconut_typevar_A_39]):  #1622 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1626 (line in Coconut source)

    __slots__ = ()  #1622 (line in Coconut source)
    _coconut_is_data = True  #1622 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1622 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1622 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1622 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1622 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1622 (line in Coconut source)
    def __eq__(self, other):  #1622 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1622 (line in Coconut source)
    def __hash__(self):  #1622 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1622 (line in Coconut source)
    if not TYPE_CHECKING:  #1622 (line in Coconut source)
        getFixed: _coconut_typevar_A_39  #1622 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1622 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1622 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1622 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1622 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1622 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1622 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1622 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1622 (line in Coconut source)

    @classmethod  #1628 (line in Coconut source)
    @_coconut_tco  #1629 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1629 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1629 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1631 (line in Coconut source)
        return []  #1631 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1631 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #1634 (line in Coconut source)
if TYPE_CHECKING:  #1634 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_40]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_40]):  #1634 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1634 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_40]'):  #1634 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1634 (line in Coconut source)
        @_coconut.property  #1634 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_40]':  #1634 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1634 (line in Coconut source)
else:  #1634 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_40]')]), _coconut.typing.Generic[_coconut_typevar_A_40]):  #1634 (line in Coconut source)
        __slots__ = ()  #1634 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_40], _coconut.typing.Generic[_coconut_typevar_A_40]):  #1634 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1637 (line in Coconut source)

    __slots__ = ()  #1634 (line in Coconut source)
    _coconut_is_data = True  #1634 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1634 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1634 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1634 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1634 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1634 (line in Coconut source)
    def __eq__(self, other):  #1634 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1634 (line in Coconut source)
    def __hash__(self):  #1634 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1634 (line in Coconut source)
    if not TYPE_CHECKING:  #1634 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_40]  #1634 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1634 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1634 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1634 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1634 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1634 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1634 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1634 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1634 (line in Coconut source)

    @classmethod  #1639 (line in Coconut source)
    @_coconut_tco  #1640 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1640 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1640 (line in Coconut source)
            OrderedList,  #1641 (line in Coconut source)
            orderedList(tp))  #1640 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1644 (line in Coconut source)
        return (OrderedList(ys)  #1645 (line in Coconut source)
            for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered)  #1646 (line in Coconut source)
            if ys == sorted(ys))  #1647 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1644 (line in Coconut source)

SortedList = OrderedList  #1651 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #1654 (line in Coconut source)
if TYPE_CHECKING:  #1654 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_41'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_41]):  #1654 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1654 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_41'):  #1654 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1654 (line in Coconut source)
        @_coconut.property  #1654 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_41':  #1654 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1654 (line in Coconut source)
else:  #1654 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_41')]), _coconut.typing.Generic[_coconut_typevar_A_41]):  #1654 (line in Coconut source)
        __slots__ = ()  #1654 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_41], _coconut.typing.Generic[_coconut_typevar_A_41]):  #1654 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1658 (line in Coconut source)

    __slots__ = ()  #1654 (line in Coconut source)
    _coconut_is_data = True  #1654 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1654 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1654 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1654 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1654 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1654 (line in Coconut source)
    def __eq__(self, other):  #1654 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1654 (line in Coconut source)
    def __hash__(self):  #1654 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1654 (line in Coconut source)
    if not TYPE_CHECKING:  #1654 (line in Coconut source)
        getLarge: _coconut_typevar_A_41  #1654 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1654 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1654 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1654 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1654 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1654 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1654 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1654 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1654 (line in Coconut source)

    @classmethod  #1660 (line in Coconut source)
    @_coconut_tco  #1661 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1661 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1661 (line in Coconut source)
            Large,  #1662 (line in Coconut source)
            choose((-(2**63), 2**63 - 1)))  #1661 (line in Coconut source)


    @_coconut_tco  #1665 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1665 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1666 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1665 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #1670 (line in Coconut source)
if TYPE_CHECKING:  #1670 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_42'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_42]):  #1670 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1670 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_42'):  #1670 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1670 (line in Coconut source)
        @_coconut.property  #1670 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_42':  #1670 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1670 (line in Coconut source)
else:  #1670 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_42')]), _coconut.typing.Generic[_coconut_typevar_A_42]):  #1670 (line in Coconut source)
        __slots__ = ()  #1670 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_42], _coconut.typing.Generic[_coconut_typevar_A_42]):  #1670 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1674 (line in Coconut source)

    __slots__ = ()  #1670 (line in Coconut source)
    _coconut_is_data = True  #1670 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1670 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1670 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1670 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1670 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1670 (line in Coconut source)
    def __eq__(self, other):  #1670 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1670 (line in Coconut source)
    def __hash__(self):  #1670 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1670 (line in Coconut source)
    if not TYPE_CHECKING:  #1670 (line in Coconut source)
        getSmall: _coconut_typevar_A_42  #1670 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1670 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1670 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1670 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1670 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1670 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1670 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1670 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1670 (line in Coconut source)

    @classmethod  #1676 (line in Coconut source)
    @_coconut_tco  #1677 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1677 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1677 (line in Coconut source)


    @_coconut_tco  #1679 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1679 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1680 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1679 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #1684 (line in Coconut source)
if TYPE_CHECKING:  #1684 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_43'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_43]):  #1684 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1684 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_43'):  #1684 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1684 (line in Coconut source)
        @_coconut.property  #1684 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_43':  #1684 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1684 (line in Coconut source)
else:  #1684 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_43')]), _coconut.typing.Generic[_coconut_typevar_A_43]):  #1684 (line in Coconut source)
        __slots__ = ()  #1684 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_43], _coconut.typing.Generic[_coconut_typevar_A_43]):  #1684 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1688 (line in Coconut source)

    __slots__ = ()  #1684 (line in Coconut source)
    _coconut_is_data = True  #1684 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1684 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1684 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1684 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1684 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1684 (line in Coconut source)
    def __eq__(self, other):  #1684 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1684 (line in Coconut source)
    def __hash__(self):  #1684 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1684 (line in Coconut source)
    if not TYPE_CHECKING:  #1684 (line in Coconut source)
        getShrink2: _coconut_typevar_A_43  #1684 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1684 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1684 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1684 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1684 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1684 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1684 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1684 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1684 (line in Coconut source)

    @classmethod  #1690 (line in Coconut source)
    @_coconut_tco  #1691 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1691 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1691 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1693 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1694 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1694 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #1697 (line in Coconut source)
if TYPE_CHECKING:  #1697 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_44]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #1697 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1697 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_44]', shown: 'int'):  #1697 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1697 (line in Coconut source)
        @_coconut.property  #1697 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_44]':  #1697 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1697 (line in Coconut source)
        @_coconut.property  #1697 (line in Coconut source)
        def shown(self) -> 'int':  #1697 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1697 (line in Coconut source)
else:  #1697 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_44]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #1697 (line in Coconut source)
        __slots__ = ()  #1697 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #1697 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1701 (line in Coconut source)

    __slots__ = ()  #1697 (line in Coconut source)
    _coconut_is_data = True  #1697 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1697 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1697 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1697 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1697 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1697 (line in Coconut source)
    def __eq__(self, other):  #1697 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1697 (line in Coconut source)
    def __hash__(self):  #1697 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1697 (line in Coconut source)
    if not TYPE_CHECKING:  #1697 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44]  #1697 (line in Coconut source)
        shown: int  #1697 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1697 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1697 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1697 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1697 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1697 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1697 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1697 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1697 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44], shown: int=10):  #1697 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1697 (line in Coconut source)
    if not TYPE_CHECKING:  #1697 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1697 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1697 (line in Coconut source)

    @classmethod  #1703 (line in Coconut source)
    @_coconut_tco  #1704 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1704 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1704 (line in Coconut source)
            InfiniteList,  #1705 (line in Coconut source)
            infiniteList(tp))  #1704 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1708 (line in Coconut source)
        return []  #1708 (line in Coconut source)


    def __show__(self) -> str:  #1710 (line in Coconut source)
        return (show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ...")  #1711 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1710 (line in Coconut source)

class ASCIIString(_coconut.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1715 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1718 (line in Coconut source)

    __slots__ = ()  #1715 (line in Coconut source)
    _coconut_is_data = True  #1715 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1715 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1715 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1715 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1715 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1715 (line in Coconut source)
    def __eq__(self, other):  #1715 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1715 (line in Coconut source)
    def __hash__(self):  #1715 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1715 (line in Coconut source)
    if not TYPE_CHECKING:  #1715 (line in Coconut source)
        getASCIIString: str  #1715 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1715 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1715 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1715 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1715 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1715 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1715 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1715 (line in Coconut source)

    @classmethod  #1720 (line in Coconut source)
    @_coconut_tco  #1721 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1721 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1721 (line in Coconut source)
            _coconut_base_compose("".join, (ASCIIString, 0, False)),  #1722 (line in Coconut source)
            listOf(arbitraryASCIIChar))  #1721 (line in Coconut source)


    @_coconut_tco  #1725 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1725 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1726 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1725 (line in Coconut source)

class UnicodeString(_coconut.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1730 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1733 (line in Coconut source)

    __slots__ = ()  #1730 (line in Coconut source)
    _coconut_is_data = True  #1730 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1730 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1730 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1730 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1730 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1730 (line in Coconut source)
    def __eq__(self, other):  #1730 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1730 (line in Coconut source)
    def __hash__(self):  #1730 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1730 (line in Coconut source)
    if not TYPE_CHECKING:  #1730 (line in Coconut source)
        getUnicodeString: str  #1730 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1730 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1730 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1730 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1730 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1730 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1730 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1730 (line in Coconut source)

    @classmethod  #1735 (line in Coconut source)
    @_coconut_tco  #1736 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1736 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1736 (line in Coconut source)
            _coconut_base_compose("".join, (UnicodeString, 0, False)),  #1737 (line in Coconut source)
            listOf(arbitraryUnicodeChar))  #1736 (line in Coconut source)


    @_coconut_tco  #1740 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1740 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1741 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1740 (line in Coconut source)

class PrintableString(_coconut.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1745 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1748 (line in Coconut source)

    __slots__ = ()  #1745 (line in Coconut source)
    _coconut_is_data = True  #1745 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1745 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1745 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1745 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1745 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1745 (line in Coconut source)
    def __eq__(self, other):  #1745 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1745 (line in Coconut source)
    def __hash__(self):  #1745 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1745 (line in Coconut source)
    if not TYPE_CHECKING:  #1745 (line in Coconut source)
        getPrintableString: str  #1745 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1745 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1745 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1745 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1745 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1745 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1745 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1745 (line in Coconut source)

    @classmethod  #1750 (line in Coconut source)
    @_coconut_tco  #1751 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1751 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1751 (line in Coconut source)
            _coconut_base_compose("".join, (PrintableString, 0, False)),  #1752 (line in Coconut source)
            listOf(arbitraryPrintableChar))  #1751 (line in Coconut source)


    @_coconut_tco  #1755 (line in Coconut source)
    def __shrink__(  #1755 (line in Coconut source)
        self) -> _coconut.typing.Iterable[PrintableString]:  #1756 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1757 (line in Coconut source)
            PrintableString,  #1758 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1757 (line in Coconut source)


    # More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1755 (line in Coconut source)

def discard() -> T.NoReturn:  #1765 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1769 (line in Coconut source)
    raise Discard()  #1770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1765 (line in Coconut source)


@_coconut_tco  #1773 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1773 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1776 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1773 (line in Coconut source)


@_coconut_tco  #1780 (line in Coconut source)
def forAllShrinkBlind(  #1780 (line in Coconut source)
    gen: Gen,  #1781 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #1782 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #1783 (line in Coconut source)
    ) -> Property:  #1784 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1788 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1789 (line in Coconut source)
        lambda o: o._replace(args=o.args[1:]),  #1790 (line in Coconut source)
        forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1780 (line in Coconut source)


@_coconut_tco  #1795 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1795 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1798 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1795 (line in Coconut source)


@_coconut_tco  #1802 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1802 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1806 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1802 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1810 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1815 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1816 (line in Coconut source)
    return Property(  #1817 (line in Coconut source)
        lambda n, r: _call_rose(  #1818 (line in Coconut source)
            lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1810 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1824 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1828 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1824 (line in Coconut source)


idempotentIOProperty = ioProperty  #1832 (line in Coconut source)


@_coconut_tco  #1835 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1835 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1839 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1835 (line in Coconut source)


withNumTests = withMaxSuccess  #1843 (line in Coconut source)


@_coconut_tco  #1846 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1846 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1849 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1846 (line in Coconut source)


@_coconut_tco  #1853 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1853 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1856 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1853 (line in Coconut source)


@_coconut_tco  #1860 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1860 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1863 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1860 (line in Coconut source)


@_coconut_tco  #1867 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1867 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1871 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1867 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1875 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1878 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1875 (line in Coconut source)


@_coconut_tco  #1882 (line in Coconut source)
def _within(  #1882 (line in Coconut source)
    microseconds: int,  #1883 (line in Coconut source)
    prop: T.Any,  #1884 (line in Coconut source)
    late: _Rose,  #1885 (line in Coconut source)
    n: int,  #1886 (line in Coconut source)
    r: _random.Random  #1887 (line in Coconut source)
    ) -> _Rose:  #1888 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(  #1889 (line in Coconut source)
        late, ident,  #1890 (line in Coconut source)
        unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1882 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1894 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1899 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1900 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1894 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1905 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1909 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1905 (line in Coconut source)


@_coconut_tco  #1913 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1913 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1917 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1913 (line in Coconut source)


@_coconut_tco  #1921 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1921 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1925 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1921 (line in Coconut source)


@_coconut_tco  #1929 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1929 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1933 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1929 (line in Coconut source)


@_coconut_tco  #1937 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1937 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1938 (line in Coconut source)
        lambda o: o._replace(  #1939 (line in Coconut source)
            options=o.options | {"cover": o.options.get("cover", {}) | wanted}),  #1940 (line in Coconut source)
        prop)  #1942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1937 (line in Coconut source)


@_coconut_tco  #1946 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1946 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1951 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1952 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1946 (line in Coconut source)


@_coconut_tco  #1955 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1955 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1959 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1955 (line in Coconut source)


@_coconut_tco  #1963 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1963 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1966 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1967 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1963 (line in Coconut source)


@_coconut_tco  #1970 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1970 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1975 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1970 (line in Coconut source)


@_coconut_tco  #1979 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1979 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1983 (line in Coconut source)
    if x != y:  #1984 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #1984 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " == " + show(y), False)  #1984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1979 (line in Coconut source)


@_coconut_tco  #1987 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1987 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1990 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1987 (line in Coconut source)


@_coconut_tco  #1994 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #1994 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1997 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #1998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #1994 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #2001 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #2005 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #2006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #2001 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #2013 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #2014 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #2015 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #2016 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #2022 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #2022 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #2025 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #2026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #2022 (line in Coconut source)


@_coconut_tco  #2029 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #2029 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #2032 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #2033 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #2029 (line in Coconut source)


@_coconut_tco  #2036 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #2036 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #2039 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #2040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #2036 (line in Coconut source)


@_coconut_tco  #2043 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #2043 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #2047 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #2048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #2043 (line in Coconut source)


if TYPE_CHECKING:  #2051 (line in Coconut source)
    @_coconut_tco  #2051 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #2051 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #2051 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #2057 (line in Coconut source)
            _coconut_case_result_0 = result  #2057 (line in Coconut source)
            return quickCheckWith(  #2057 (line in Coconut source)
                stdArgs._replace(replay=(_coconut_case_result_0.usedSeed, _coconut_case_result_0.usedSize)), once(prop))  #2058 (line in Coconut source)
        return quickCheck(prop)  #2060 (line in Coconut source)


else:  #2051 (line in Coconut source)
    @_coconut_tco  #2051 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #2051 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #2051 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #2051 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #2051 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #2051 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #2051 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #2051 (line in Coconut source)
        if not _coconut_match_check_6:  #2057 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #2057 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2057 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #2057 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2057 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_52, Failure):  #2057 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_52  #2057 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_53  #2057 (line in Coconut source)
                    if not _coconut_match_kwargs:  #2057 (line in Coconut source)
                        _coconut_match_check_6 = True  #2057 (line in Coconut source)
            if _coconut_match_check_6:  #2057 (line in Coconut source)
                result = _coconut_match_set_name_result  #2057 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2057 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #2057 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #2058 (line in Coconut source)

        if not _coconut_match_check_6:  #2060 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #2060 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2060 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2060 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_54  #2060 (line in Coconut source)
                if not _coconut_match_kwargs:  #2060 (line in Coconut source)
                    _coconut_match_check_6 = True  #2060 (line in Coconut source)
            if _coconut_match_check_6:  #2060 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2060 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #2060 (line in Coconut source)



        if _coconut_match_check_6 is False:  #2051 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck', _coconut_match_args, _coconut_match_kwargs)  #2051 (line in Coconut source)




@_coconut_tco  #2063 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #2063 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #2066 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2067 (line in Coconut source)
        lambda: ident((),  #2068 (line in Coconut source)
            side_effect=lambda _: [  #2070 (line in Coconut source)
                _builtins.print(line)  #2071 (line in Coconut source)
                for line in _labelled_examples(args, property(prop))]))  #2072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #2063 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #2078 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #2086 (line in Coconut source)
    _coconut_where_roses_2 = [  #2087 (line in Coconut source)
        prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1)  #2088 (line in Coconut source)
        for i in range(args.maxSuccess)]  #2089 (line in Coconut source)
    _coconut_where_examples_0 = {  #2091 (line in Coconut source)
        name: rose  #2092 (line in Coconut source)
        for rose in reversed(_coconut_where_roses_2)  #2093 (line in Coconut source)
        if rose.outcome.ok  #2094 (line in Coconut source)
        for name in rose.outcome.labels}  #2095 (line in Coconut source)


    return [  #2079 (line in Coconut source)
        f"*** Found example of {name}" + "".join(  #2080 (line in Coconut source)
            ["\n" + line for line in _shown_args(smallest.outcome)]  #2081 (line in Coconut source)
        ) + "\n"  #2082 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #2083 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #2084 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #2078 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #2099 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #2100 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #2101 (line in Coconut source)
        return next(  #2106 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #2107 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #2106 (line in Coconut source)


    return (  #2101 (line in Coconut source)
        ((list)(  #2103 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()), iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1])  #2102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #2099 (line in Coconut source)


@_coconut_tco  #2111 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #2111 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #2115 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #2116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #2111 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #2119 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #2124 (line in Coconut source)
    return [  #2125 (line in Coconut source)
        (name, property(x)) for name,  #2126 (line in Coconut source)
        x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #2127 (line in Coconut source)
        if name.startswith("prop_")]  #2128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #2119 (line in Coconut source)


@_coconut_tco  #2132 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2132 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #2137 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2138 (line in Coconut source)
        lambda: _builtins.all(  #2139 (line in Coconut source)
            [_check_named(args, name, prop) for name, prop in allProperties(module)]))  #2140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #2132 (line in Coconut source)


@_coconut_tco  #2145 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #2145 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #2146 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #2147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #2145 (line in Coconut source)


@_coconut_tco  #2150 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2150 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #2153 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2154 (line in Coconut source)
        lambda: _builtins.all([  #2155 (line in Coconut source)
                _check_named(args, name, verbose(prop))  #2157 (line in Coconut source)
                for name, prop in allProperties(module)]))  #2158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #2150 (line in Coconut source)


__all__ = [  #2164 (line in Coconut source)
    "Gen",  #2165 (line in Coconut source)
    "asGen",  #2166 (line in Coconut source)
    "choose",  #2167 (line in Coconut source)
    "elements",  #2168 (line in Coconut source)
    "oneof",  #2169 (line in Coconut source)
    "frequency",  #2170 (line in Coconut source)
    "sized",  #2171 (line in Coconut source)
    "getSize",  #2172 (line in Coconut source)
    "resize",  #2173 (line in Coconut source)
    "scale",  #2174 (line in Coconut source)
    "vectorOf",  #2175 (line in Coconut source)
    "listOf",  #2176 (line in Coconut source)
    "listOf1",  #2177 (line in Coconut source)
    "suchThat",  #2178 (line in Coconut source)
    "suchThatMaybe",  #2179 (line in Coconut source)
    "sublistOf",  #2180 (line in Coconut source)
    "shuffle",  #2181 (line in Coconut source)
    "generate",  #2182 (line in Coconut source)
    "sample_",  #2183 (line in Coconut source)
    "sample",  #2184 (line in Coconut source)
    "arbitrary",  #2185 (line in Coconut source)
    "vector",  #2186 (line in Coconut source)
    "shrinkIntegral",  #2187 (line in Coconut source)
    "shrinkList",  #2188 (line in Coconut source)
    "shrink",  #2189 (line in Coconut source)
    "Positive",  #2190 (line in Coconut source)
    "NonNegative",  #2191 (line in Coconut source)
    "NonZero",  #2192 (line in Coconut source)
    "NonEmptyList",  #2193 (line in Coconut source)
    "Property",  #2194 (line in Coconut source)
    "property",  #2195 (line in Coconut source)
    "forAllShrinkShow",  #2196 (line in Coconut source)
    "forAllShrink",  #2197 (line in Coconut source)
    "forAll",  #2198 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #2199 (line in Coconut source)
    "counterexample",  #2202 (line in Coconut source)
    "label",  #2203 (line in Coconut source)
    "collect",  #2204 (line in Coconut source)
    "classify",  #2205 (line in Coconut source)
    "noShrinking",  #2206 (line in Coconut source)
    "withMaxSuccess",  #2207 (line in Coconut source)
    "once",  #2208 (line in Coconut source)
    "conjoin",  #2209 (line in Coconut source)
    "disjoin",  #2210 (line in Coconut source)
    "Args",  #2211 (line in Coconut source)
    "stdArgs",  #2212 (line in Coconut source)
    "Result",  #2213 (line in Coconut source)
    "Success",  #2214 (line in Coconut source)
    "GaveUp",  #2215 (line in Coconut source)
    "Failure",  #2216 (line in Coconut source)
    "isSuccess",  #2217 (line in Coconut source)
    "quickCheckWithResult",  #2218 (line in Coconut source)
    "quickCheckResult",  #2219 (line in Coconut source)
    "quickCheckWith",  #2220 (line in Coconut source)
    "quickCheck",  #2221 (line in Coconut source)
    "assertProperty",  #2222 (line in Coconut source)
    "chooseInt",  #2223 (line in Coconut source)
    "chooseInteger",  #2224 (line in Coconut source)
    "chooseEnum",  #2225 (line in Coconut source)
    "chooseBoundedIntegral",  #2226 (line in Coconut source)
    "chooseAny",  #2227 (line in Coconut source)
    "growingElements",  #2228 (line in Coconut source)
    "suchThatMap",  #2229 (line in Coconut source)
    "applyArbitrary2",  #2230 (line in Coconut source)
    "applyArbitrary3",  #2231 (line in Coconut source)
    "applyArbitrary4",  #2232 (line in Coconut source)
    "infiniteListOf",  #2233 (line in Coconut source)
    "infiniteList",  #2234 (line in Coconut source)
    "orderedList",  #2235 (line in Coconut source)
    "arbitrarySizedIntegral",  #2236 (line in Coconut source)
    "arbitrarySizedNatural",  #2237 (line in Coconut source)
    "arbitrarySizedFractional",  #2238 (line in Coconut source)
    "arbitraryBoundedEnum",  #2239 (line in Coconut source)
    "arbitraryBoundedIntegral",  #2240 (line in Coconut source)
    "arbitraryUnicodeChar",  #2241 (line in Coconut source)
    "arbitraryASCIIChar",  #2242 (line in Coconut source)
    "arbitraryPrintableChar",  #2243 (line in Coconut source)
    "genericShrink",  #2244 (line in Coconut source)
    "shrinkNothing",  #2245 (line in Coconut source)
    "shrinkMap",  #2246 (line in Coconut source)
    "shrinkMapBy",  #2247 (line in Coconut source)
    "shrinkRealFrac",  #2248 (line in Coconut source)
    "shrinkBoundedEnum",  #2249 (line in Coconut source)
    "Fun",  #2250 (line in Coconut source)
    "applyFun",  #2251 (line in Coconut source)
    "applyFun2",  #2252 (line in Coconut source)
    "applyFun3",  #2253 (line in Coconut source)
    "Negative",  #2254 (line in Coconut source)
    "NonPositive",  #2255 (line in Coconut source)
    "Blind",  #2256 (line in Coconut source)
    "Fixed",  #2257 (line in Coconut source)
    "OrderedList",  #2258 (line in Coconut source)
    "SortedList",  #2259 (line in Coconut source)
    "Large",  #2260 (line in Coconut source)
    "Small",  #2261 (line in Coconut source)
    "Shrink2",  #2262 (line in Coconut source)
    "InfiniteList",  #2263 (line in Coconut source)
    "ASCIIString",  #2264 (line in Coconut source)
    "UnicodeString",  #2265 (line in Coconut source)
    "PrintableString",  #2266 (line in Coconut source)
    "Discard",  #2267 (line in Coconut source)
    "discard",  #2268 (line in Coconut source)
    "forAllShow",  #2269 (line in Coconut source)
    "forAllBlind",  #2270 (line in Coconut source)
    "forAllShrinkBlind",  #2271 (line in Coconut source)
    "shrinking",  #2272 (line in Coconut source)
    "total",  #2273 (line in Coconut source)
    "ioProperty",  #2274 (line in Coconut source)
    "idempotentIOProperty",  #2275 (line in Coconut source)
    "verbose",  #2276 (line in Coconut source)
    "withNumTests",  #2277 (line in Coconut source)
    "withDiscardRatio",  #2278 (line in Coconut source)
    "withMaxSize",  #2279 (line in Coconut source)
    "withMaxShrinks",  #2280 (line in Coconut source)
    "within",  #2281 (line in Coconut source)
    "discardAfter",  #2282 (line in Coconut source)
    "again",  #2283 (line in Coconut source)
    "mapSize",  #2284 (line in Coconut source)
    "whenFail",  #2285 (line in Coconut source)
    "expectFailure",  #2286 (line in Coconut source)
    "tabulate",  #2287 (line in Coconut source)
    "cover",  #2288 (line in Coconut source)
    "coverTable",  #2289 (line in Coconut source)
    "Confidence",  #2290 (line in Coconut source)
    "stdConfidence",  #2291 (line in Coconut source)
    "checkCoverage",  #2292 (line in Coconut source)
    "checkCoverageWith",  #2293 (line in Coconut source)
    "notEqual",  #2294 (line in Coconut source)
    "bothProperties",  #2295 (line in Coconut source)
    "eitherProperty",  #2296 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #2297 (line in Coconut source)
    "NoExpectedFailure",  #2302 (line in Coconut source)
    "recheck",  #2303 (line in Coconut source)
    "verboseCheck",  #2304 (line in Coconut source)
    "verboseCheckWith",  #2305 (line in Coconut source)
    "verboseCheckResult",  #2306 (line in Coconut source)
    "verboseCheckWithResult",  #2307 (line in Coconut source)
    "labelledExamples",  #2308 (line in Coconut source)
    "labelledExamplesWith",  #2309 (line in Coconut source)
    "quickCheckAll",  #2310 (line in Coconut source)
    "verboseCheckAll",  #2311 (line in Coconut source)
    "allProperties"]  #2312 (line in Coconut source)
