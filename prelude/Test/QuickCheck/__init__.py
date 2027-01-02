#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c11ccd4

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #76 (line in Coconut source)
        """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range
    """  #76 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #82 (line in Coconut source)
        _coconut_case_item_0 = bounds  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #82 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #82 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #82 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, int)  #82 (line in Coconut source)
            _coconut_case_lo_0 = _coconut_case_item_1  #82 (line in Coconut source)
            _coconut_case_hi_0 = _coconut_case_item_2  #82 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_lo_0, bool):  #82 (line in Coconut source)
                return Gen(lambda _, r: r.randint(_coconut_case_lo_0, _coconut_case_hi_0))  #83 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #84 (line in Coconut source)
        _coconut_case_item_3 = bounds  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_lo_1 = _coconut_case_hi_1 = _coconut_sentinel  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #84 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #84 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_lo_1, bool):  #85 (line in Coconut source)
                return Gen(lambda _, r: r.uniform(_coconut_case_lo_1, _coconut_case_hi_1))  #85 (line in Coconut source)
        _coconut_case_bounds_0 = _coconut_sentinel  #86 (line in Coconut source)
        from prelude.System.Random import randomR  #87 (line in Coconut source)
        return _from_generator(_coconut_partial(randomR, _coconut_case_bounds_0))  #88 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 bounds', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'Gen[T.Any]'})  #76 (line in Coconut source)
    def choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range
    """  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #82 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance)(_coconut_match_temp_0[0], int)):  #82 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0[1], int):  #82 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_0[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #82 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #82 (line in Coconut source)
                if not (_coconut.isinstance)(lo, bool):  #82 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #82 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `isinstance` int, hi `isinstance` int) if not lo `isinstance` bool)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)

                    return Gen(lambda _, r: r.randint(lo, hi))  #83 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_0 = False  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #84 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((_coconut.isinstance)(_coconut_match_temp_1[0], (int, float))):  #84 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1[1], (int, float)):  #84 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_1[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #84 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #84 (line in Coconut source)
                if not (_coconut.isinstance)(lo, bool):  #85 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #84 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `isinstance` (int, float), hi `isinstance` (int, float)) if not lo `isinstance` bool)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                    return Gen(lambda _, r: r.uniform(lo, hi))  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("bounds" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bounds")  #86 (line in Coconut source)
                _coconut_match_set_name_bounds = _coconut_match_temp_2  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #86 (line in Coconut source)

                from prelude.System.Random import randomR  #87 (line in Coconut source)
                return _coconut_tail_call_of(_from_generator)(_coconut_partial(randomR, bounds))  #88 (line in Coconut source)



        if _coconut_match_check_0 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choose', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




def _from_generator(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> Gen[T.Any]:  #91 (line in Coconut source)
    """What one of System.Random's functions makes."""  #92 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #93 (line in Coconut source)
    return Gen(lambda _, r: func(mkStdGen(r.getrandbits(64)))[0])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_generator)  #91 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #97 (line in Coconut source)

def elements(xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #97 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #100 (line in Coconut source)
    return Gen(lambda _, r: r.choice(xs))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #97 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #104 (line in Coconut source)

def oneof(gens: _coconut.typing.Sequence[Gen[_coconut_typevar_A_3]]) -> Gen[_coconut_typevar_A_3]:  #104 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #107 (line in Coconut source)
    return Gen(lambda n, r: asGen(r.choice(gens)).run(n, r))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #104 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #111 (line in Coconut source)

def frequency(weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Gen[_coconut_typevar_A_4]])]) -> Gen[_coconut_typevar_A_4]:  #111 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #115 (line in Coconut source)
    return Gen(  #116 (line in Coconut source)
        lambda n, r: asGen(  #117 (line in Coconut source)
            r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]  #118 (line in Coconut source)
        ).run(n, r))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #111 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)

def sized(func: _coconut.typing.Callable[[int], Gen[_coconut_typevar_A_5]]) -> Gen[_coconut_typevar_A_5]:  #123 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #126 (line in Coconut source)
    return Gen(lambda n, r: asGen(func(n)).run(n, r))  #127 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #123 (line in Coconut source)


getSize: Gen[int] = Gen(lambda n, _: n)  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #134 (line in Coconut source)

def resize(n: int, g: Gen[_coconut_typevar_A_6]) -> Gen[_coconut_typevar_A_6]:  #134 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #137 (line in Coconut source)
    return Gen(lambda _, r: asGen(g).run(n, r))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #134 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #141 (line in Coconut source)

def scale(func: _coconut.typing.Callable[[int], int], g: Gen[_coconut_typevar_A_7]) -> Gen[_coconut_typevar_A_7]:  #141 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #144 (line in Coconut source)
    return Gen(lambda n, r: asGen(g).run(func(n), r))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #141 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #148 (line in Coconut source)

def vectorOf(k: int, g: Gen[_coconut_typevar_A_8]) -> Gen[T.List[_coconut_typevar_A_8]]:  #148 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #151 (line in Coconut source)
    return Gen(lambda n, r: [asGen(g).run(n, r) for _ in range(k)])  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #148 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #155 (line in Coconut source)

def listOf(g: Gen[_coconut_typevar_A_9]) -> Gen[T.List[_coconut_typevar_A_9]]:  #155 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #159 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #155 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #163 (line in Coconut source)

def listOf1(g: Gen[_coconut_typevar_A_10]) -> Gen[T.List[_coconut_typevar_A_10]]:  #163 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #167 (line in Coconut source)
    return Gen(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #163 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #171 (line in Coconut source)
    return ((next)(  #175 (line in Coconut source)
        (filter)(pred,  #174 (line in Coconut source)
        (fmap)(lambda k: asGen(g).run(k, r),  #173 (line in Coconut source)
        iterate(lambda k: k + 1, n)))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #171 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #179 (line in Coconut source)

def suchThat(g: Gen[_coconut_typevar_A_11], pred: _coconut.typing.Callable[[_coconut_typevar_A_11], bool]) -> Gen[_coconut_typevar_A_11]:  #179 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #183 (line in Coconut source)
    return Gen(_coconut_partial(_such_that, g, pred))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #179 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #187 (line in Coconut source)

def suchThatMaybe(g: Gen[_coconut_typevar_A_12], pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> Gen[Maybe[_coconut_typevar_A_12]]:  #187 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #191 (line in Coconut source)
    return Gen(lambda n, r: find(pred, map(lambda k: asGen(g).run(k, r), range(n, 2 * n + 20))))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #187 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #195 (line in Coconut source)

def sublistOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Gen[T.List[_coconut_typevar_A_13]]:  #195 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #198 (line in Coconut source)
    return Gen(lambda _, r: [x for x in xs if r.random() < 0.5])  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #195 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #202 (line in Coconut source)

def shuffle(xs: _coconut.typing.Sequence[_coconut_typevar_A_14]) -> Gen[T.List[_coconut_typevar_A_14]]:  #202 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #205 (line in Coconut source)
    return Gen(lambda _, r: r.sample(list(xs), len(xs)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #202 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def generate(g: Gen[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #209 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #209 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def sample_(g: Gen[_coconut_typevar_A_16]) -> IO[T.List[_coconut_typevar_A_16]]:  #217 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #217 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #225 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #225 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def sample(g: Gen[T.Any]) -> IO[Unit]:  #229 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #234 (line in Coconut source)
        lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]),  #235 (line in Coconut source)
        sample_(g))  #234 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #229 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #245 (line in Coconut source)
    if r.random() < 0.9:  #246 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #246 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #245 (line in Coconut source)


def _mentions(tp: T.Any, owner: T.Any) -> bool:  #249 (line in Coconut source)
    """Whether a field of type tp can hold an owner, however far inside."""  #250 (line in Coconut source)
    return owner in _types_inside(tp)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #249 (line in Coconut source)


@memoize(1024)  #254 (line in Coconut source)
@_coconut_tco  #255 (line in Coconut source)
@_coconut_lazy_annotated  #255 (line in Coconut source)
def _types_inside(tp: T.Any) -> frozenset[T.Any]:  #255 (line in Coconut source)
    return _coconut_tail_call_of(_types_within)([tp,], frozenset())  #255 (line in Coconut source)



if TYPE_CHECKING:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def _types_within(tps: _coconut.typing.Sequence[T.Any], known: frozenset[T.Any]) -> frozenset[T.Any]:  #258 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #258 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((tps,)))  #261 (line in Coconut source)
        if _coconut.isinstance(tps, _coconut.abc.Sequence) and not _coconut.isinstance(tps, (_coconut.str, _coconut.bytes)) and _coconut.len(tps) == 0:  #261 (line in Coconut source)
            return known  #261 (line in Coconut source)
        parts = [type_parts(tp) for tp in tps if not (_coconut.isinstance)(tp, list)]  #263 (line in Coconut source)
        new = frozenset((origin for origin, _ in parts)) - known  #264 (line in Coconut source)
        return _types_within([  #265 (line in Coconut source)
                *(arg for _, args in parts for arg in args), *(  #267 (line in Coconut source)
                    field  #269 (line in Coconut source)
                    for origin, args in dict(parts).items()  #270 (line in Coconut source)
                    # (one that makes its own values has to see to their size too)
                    if origin in new  #272 (line in Coconut source)
                    and (_coconut.isinstance)(origin, type) and  #273 (line in Coconut source)
                    not (defines)(origin, "__arbitrary__")  #274 (line in Coconut source)
                    for con in (  #275 (line in Coconut source)
                        (origin,)  #276 (line in Coconut source)
                        if (hasattr)(origin, "_fields")  #277 (line in Coconut source)
                        else _union_variants(origin))  #278 (line in Coconut source)
                    for field in field_types(con, args, origin).values())],  #280 (line in Coconut source)
            known | new)  #283 (line in Coconut source)


else:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    @_coconut_match_params('0 tps, known', {"tps": '_coconut.typing.Sequence[T.Any]', "known": 'frozenset[T.Any]', "return": 'frozenset[T.Any]'})  #258 (line in Coconut source)
    def _types_within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)
        """The types that are parts of some, or in the fields of their parts, and those that are known already."""  #258 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #258 (line in Coconut source)
        if not _coconut_match_check_1:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #261 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #261 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_4  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                known = _coconut_match_set_name_known  #261 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #261 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], known)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #261 (line in Coconut source)

                return known  #261 (line in Coconut source)

        if not _coconut_match_check_1:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tps")  #262 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #262 (line in Coconut source)
                _coconut_match_set_name_tps = _coconut_match_temp_5  #262 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_6  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_1 = True  #262 (line in Coconut source)
            if _coconut_match_check_1:  #262 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #262 (line in Coconut source)
                known = _coconut_match_set_name_known  #262 (line in Coconut source)

                parts = [type_parts(tp) for tp in tps if not (_coconut.isinstance)(tp, list)]  #263 (line in Coconut source)
                new = frozenset((origin for origin, _ in parts)) - known  #264 (line in Coconut source)
                return _coconut_tail_call_of(_types_within)([  #265 (line in Coconut source)
                        *(arg for _, args in parts for arg in args), *(  #267 (line in Coconut source)
                            field  #269 (line in Coconut source)
                            for origin, args in dict(parts).items()  #270 (line in Coconut source)
                            if origin in new  #272 (line in Coconut source)
                            and (_coconut.isinstance)(origin, type) and  #273 (line in Coconut source)
                            not (defines)(origin, "__arbitrary__")  #274 (line in Coconut source)
                            for con in (  #275 (line in Coconut source)
                                (origin,)  #276 (line in Coconut source)
                                if (hasattr)(origin, "_fields")  #277 (line in Coconut source)
                                else _union_variants(origin))  #278 (line in Coconut source)
                            for field in field_types(con, args, origin).values())],  #280 (line in Coconut source)
                    known | new)  #283 (line in Coconut source)



        if _coconut_match_check_1 is False:  #258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _types_within', _coconut_match_args, _coconut_match_kwargs)  #258 (line in Coconut source)




def _arbitrary_data(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Gen:  #287 (line in Coconut source)
    """A cls, which is owner or a variant of it, with smaller sizes for the fields that are (or contain) owners."""  #288 (line in Coconut source)
    _coconut_where_types_0 = (tuple)(field_types(cls, args, owner).values())  #290 (line in Coconut source)
    _coconut_where_field_0 = lambda tp: _arbitrary_inside(  #291 (line in Coconut source)
        *type_parts(tp), tp  #292 (line in Coconut source)
        ) if (_mentions)(tp, owner) else arbitrary(tp)  #293 (line in Coconut source)


    return Gen(lambda n, r: cls(*(_coconut_where_field_0(tp).run(n, r) for tp in _coconut_where_types_0)))  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #287 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _arbitrary_inside(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #296 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #296 (line in Coconut source)

        _coconut_case_item_6 = origin  #302 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #302 (line in Coconut source)
        _coconut_case_item_7 = args  #302 (line in Coconut source)
        if _coconut.bool():  #302 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #302 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #302 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            _coconut_case_elem_tp_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            return _sharing(_coconut_case_elem_tp_0, tuple)  #302 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #303 (line in Coconut source)
        _coconut_case_item_9 = args  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #303 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) >= 1  #303 (line in Coconut source)
            _coconut_case_origin_0 = origin  #303 (line in Coconut source)
            _coconut_case_elem_tp_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #303 (line in Coconut source)
            if _coconut_case_origin_0 in (list, _abc.Sequence, _abc.Iterable):  #307 (line in Coconut source)
                return _sharing(_coconut_case_elem_tp_1, list)  #308 (line in Coconut source)
        _coconut_case_origin_1 = origin  # type: ignore  #309 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping) and args:  # type: ignore  #309 (line in Coconut source)
            return _sharing(tuple[args], dict)  # type: ignore  #309 (line in Coconut source)
        return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #310 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #296 (line in Coconut source)
    def _arbitrary_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """
    A field with values of the type that it's in. The elements of a collection
    share its size, so that a tree has about as many nodes as its size.
    """  #296 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #296 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if _coconut_match_args_len == 3:  #302 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #302 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  #302 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #302 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #302 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #302 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                return _coconut_tail_call_of(_sharing)(elem_tp, tuple)  #302 (line in Coconut source)

        if not _coconut_match_check_2:  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #303 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #303 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #303 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_8) >= 1:  #303 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_8[0]  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_match_check_2:  #303 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #303 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #303 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #307 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #303 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #303 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #303 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem_tp, *_), _, if origin in (list, _abc.Sequence, _abc.Iterable))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(elem_tp, list)  #308 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_2 = False  #303 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #309 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #309 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #309 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #309 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #309 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #309 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #309 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #309 (line in Coconut source)
                if not TYPE_CHECKING:  # type: ignore  #309 (line in Coconut source)
                    args, = _coconut_match_iterators_0.give_all(args)  # type: ignore  #309 (line in Coconut source)
                if origin in (dict, _abc.Mapping) and args:  # type: ignore  #309 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  # type: ignore  #309 (line in Coconut source)
                        args, = _coconut_match_iterators_0.finish((0,), args)  # type: ignore  #309 (line in Coconut source)

                    return _coconut_tail_call_of(_sharing)(tuple[args], dict)  # type: ignore  #309 (line in Coconut source)
                else:  # type: ignore  #309 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #309 (line in Coconut source)

        if not _coconut_match_check_2:  #310 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #310 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #310 (line in Coconut source)
                if not _coconut_match_kwargs:  #310 (line in Coconut source)
                    _coconut_match_check_2 = True  #310 (line in Coconut source)
            if _coconut_match_check_2:  #310 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #310 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #310 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #310 (line in Coconut source)

                return Gen(lambda n, r: arbitrary(tp).run(n // 2, r))  #310 (line in Coconut source)



        if _coconut_match_check_2 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_inside', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




def _sharing(elem_tp: T.Any, build: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Gen:  #313 (line in Coconut source)
    return Gen(  #314 (line in Coconut source)
        lambda n, r:  #315 (line in Coconut source)
            (lambda k: build([arbitrary(elem_tp).run((n - 1) // k, r) for _ in range(k)])  #316 (line in Coconut source)
        )(r.randint(0, n)))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sharing)  #313 (line in Coconut source)


def _arbitrary_union(union: T.Any, args: T.Tuple[T.Any, ...]) -> Gen:  #321 (line in Coconut source)
    """One of a union's variants (at size 0, one that isn't recursive, if there are any)."""  #322 (line in Coconut source)
    _coconut_where_classes_0 = _union_variants(union)  #324 (line in Coconut source)
    _coconut_where_variants_0 = [_arbitrary_data(cls, args, union) for cls in _coconut_where_classes_0]  #325 (line in Coconut source)
    _coconut_where_simple_0 = [  #326 (line in Coconut source)
        gen for cls, gen in zip(_coconut_where_classes_0, _coconut_where_variants_0)  #327 (line in Coconut source)
        if not _builtins.any(  #328 (line in Coconut source)
            ((_mentions)(tp, union) for tp in field_types(cls, args, union).values()))]  #329 (line in Coconut source)


    return Gen(lambda n, r: r.choice(_coconut_where_variants_0 if n > 0 else _coconut_where_simple_0 or _coconut_where_variants_0).run(n, r))  #323 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_union)  #321 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def arbitrary(tp: TypeForm[_coconut_typevar_A_17]=int) -> Gen[_coconut_typevar_A_17]:  #334 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, a data
    --  type with annotated fields (T.Any generates ints), or one of the
    --  types in Test.QuickCheck.Instances (Word8, UTCTime, Seq[a], ...)
    """  #342 (line in Coconut source)
    _load_instances()  #344 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #345 (line in Coconut source)


    return _coconut_tail_call_of(_arbitrary_as)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #334 (line in Coconut source)


@memoize()  #348 (line in Coconut source)
@_coconut_lazy_annotated  #349 (line in Coconut source)
def _load_instances() -> None:  #349 (line in Coconut source)
    """Import the instances of other modules' types the first time that they might be needed."""  #350 (line in Coconut source)
    import prelude.Test.QuickCheck.Instances  # NOQA (for its instances)  #351 (line in Coconut source)



if TYPE_CHECKING:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #354 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #354 (line in Coconut source)

        _coconut_case_origin_2 = origin  #357 (line in Coconut source)
        if (defines)(_coconut_case_origin_2, "__arbitrary__"):  #361 (line in Coconut source)
            return method(_coconut_case_origin_2, "__arbitrary__")(*args)  #362 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #363 (line in Coconut source)
        if _coconut_case_origin_3 is T.Any or _coconut_case_origin_3 is int:  #367 (line in Coconut source)
            return Gen(lambda n, r: r.randint(-n, n))  #368 (line in Coconut source)
        _coconut_case_item_10 = origin  #369 (line in Coconut source)
        if _coconut.bool():  #369 (line in Coconut source)
            return Gen(  #369 (line in Coconut source)
                lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #370 (line in Coconut source)
        _coconut_case_item_11 = origin  #372 (line in Coconut source)
        if _coconut.bool():  #372 (line in Coconut source)
            return Gen(lambda _, r: r.random() < 0.5)  #372 (line in Coconut source)
        _coconut_case_item_12 = origin  #373 (line in Coconut source)
        if _coconut.bool():  #373 (line in Coconut source)
            return Gen(  #373 (line in Coconut source)
                lambda n, r: "".join([_arbitrary_char(n, r) for _coconut_comp__ in range(r.randint(0, n))]))  #374 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #376 (line in Coconut source)
        _coconut_case_tp_0 = tp  #376 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_0 is None:  #376 (line in Coconut source)
            return Gen.__pure__(None)  #376 (line in Coconut source)
        if _coconut.bool():  #377 (line in Coconut source)
            return oneof([arbitrary(a) for a in args])  #377 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_13 = origin  #379 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #379 (line in Coconut source)
        _coconut_case_item_14 = args  #379 (line in Coconut source)
        if _coconut.bool():  #379 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence)  #379 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 2  #379 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_14[1]  # pyright: ignore[reportGeneralTypeIssues]  #379 (line in Coconut source)
            elem_tp = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #379 (line in Coconut source)
            return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #379 (line in Coconut source)
        _coconut_case_item_16 = origin  #380 (line in Coconut source)
        if _coconut.bool():  #380 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #380 (line in Coconut source)
            return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in _coconut_case_args_0)))  #380 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_1 = _coconut_sentinel  #381 (line in Coconut source)
        if _coconut_case_origin_5 in (list, _abc.Sequence, _abc.Iterable):  #381 (line in Coconut source)
            return listOf(  #381 (line in Coconut source)
                arbitrary(_coconut_case_args_1[0] if _coconut_case_args_1 else int))  #382 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_2 = _coconut_sentinel  #384 (line in Coconut source)
        if _coconut_case_origin_6 in (frozenset, set, _abc.Set):  #388 (line in Coconut source)
            return (fmap)(_coconut_case_origin_6 if  #389 (line in Coconut source)
                _coconut_case_origin_6 in (frozenset, set) else frozenset,  #390 (line in Coconut source)
                listOf(arbitrary(_coconut_case_args_2[0] if _coconut_case_args_2 else int)))  #389 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_3 = _coconut_sentinel  # type: ignore  #392 (line in Coconut source)
        if _coconut_case_origin_7 in (dict, _abc.Mapping):  # type: ignore  #392 (line in Coconut source)
            return ((fmap)(dict, listOf(arbitrary(tuple[_coconut_case_args_3] if _coconut_case_args_3 else tuple[int, int]))))  # type: ignore  #392 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_4 = _coconut_sentinel  #395 (line in Coconut source)
        if _coconut_case_origin_8 is Maybe or _coconut_case_origin_8 is Just:  #395 (line in Coconut source)
            return frequency([  #395 (line in Coconut source)
                    (1, Gen.__pure__(nothing)),  #397 (line in Coconut source)
                    (3, (fmap)(Just, arbitrary(_coconut_case_args_4[0] if _coconut_case_args_4 else int)))])  #398 (line in Coconut source)
        _coconut_case_item_17 = origin  #401 (line in Coconut source)
        if _coconut.bool():  #401 (line in Coconut source)
            _coconut_case_args_5 = _coconut_sentinel  #401 (line in Coconut source)
            return oneof([  #401 (line in Coconut source)
                    (fmap)(Left,  #403 (line in Coconut source)
                    arbitrary(  #404 (line in Coconut source)
                    _coconut_case_args_5[0] if  #403 (line in Coconut source)
                    _coconut_case_args_5 else int)), (fmap)(Right,  #404 (line in Coconut source)
                    arbitrary(  #403 (line in Coconut source)
                    _coconut_case_args_5[1] if len(_coconut_case_args_5) > 1 else int))])  #404 (line in Coconut source)
        if _coconut.bool():  #407 (line in Coconut source)
            _coconut_case_args_6 = _coconut_sentinel  #407 (line in Coconut source)
            return Fun.__arbitrary__(*(_coconut_case_args_6 or (int, int)))  #407 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_7 = _coconut_sentinel  #408 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_9, "_fields"):  #412 (line in Coconut source)
            return _arbitrary_data(_coconut_case_origin_9, _coconut_case_args_7, _coconut_case_origin_9)  #413 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_8 = _coconut_sentinel  #414 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_10, type) and _union_variants(_coconut_case_origin_10):  #418 (line in Coconut source)
            return _arbitrary_union(_coconut_case_origin_10, _coconut_case_args_8)  #419 (line in Coconut source)
        raise TypeError("no Arbitrary instance for " + repr(tp))  #421 (line in Coconut source)


else:  #354 (line in Coconut source)
    @_coconut_tco  #354 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen'})  #354 (line in Coconut source)
    def _arbitrary_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #354 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #354 (line in Coconut source)
        if not _coconut_match_check_3:  #357 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #357 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #357 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_match_check_3:  #357 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #357 (line in Coconut source)
                args = _coconut_match_set_name_args  #357 (line in Coconut source)
                if (defines)(origin, "__arbitrary__"):  #361 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__arbitrary__"))(*args)  #362 (line in Coconut source)
                else:  #361 (line in Coconut source)
                    _coconut_match_check_3 = False  #357 (line in Coconut source)

        if not _coconut_match_check_3:  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_3 = True  #363 (line in Coconut source)
            if _coconut_match_check_3:  #363 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #363 (line in Coconut source)
                if origin is T.Any or origin is int:  #367 (line in Coconut source)

                    return Gen(lambda n, r: r.randint(-n, n))  #368 (line in Coconut source)
                else:  #367 (line in Coconut source)
                    _coconut_match_check_3 = False  #363 (line in Coconut source)

        if not _coconut_match_check_3:  #369 (line in Coconut source)
            if _coconut_match_args_len == 3:  #369 (line in Coconut source)
                if _coconut_match_args[0] == float:  #369 (line in Coconut source)
                    if not _coconut_match_kwargs:  #369 (line in Coconut source)
                        _coconut_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_match_check_3:  #369 (line in Coconut source)

                return Gen(  #369 (line in Coconut source)
                    lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #370 (line in Coconut source)

        if not _coconut_match_check_3:  #372 (line in Coconut source)
            if _coconut_match_args_len == 3:  #372 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #372 (line in Coconut source)
                        _coconut_match_check_3 = True  #372 (line in Coconut source)
            if _coconut_match_check_3:  #372 (line in Coconut source)

                return Gen(lambda _, r: r.random() < 0.5)  #372 (line in Coconut source)

        if not _coconut_match_check_3:  #373 (line in Coconut source)
            if _coconut_match_args_len == 3:  #373 (line in Coconut source)
                if _coconut_match_args[0] == str:  #373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #373 (line in Coconut source)
                        _coconut_match_check_3 = True  #373 (line in Coconut source)
            if _coconut_match_check_3:  #373 (line in Coconut source)

                return Gen(  #373 (line in Coconut source)
                    lambda n, r: "".join([_arbitrary_char(n, r) for _coconut_comp__ in range(r.randint(0, n))]))  #374 (line in Coconut source)

        if not _coconut_match_check_3:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #376 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #376 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #376 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_3 = True  #376 (line in Coconut source)
            if _coconut_match_check_3:  #376 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #376 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #376 (line in Coconut source)
                if origin is type(None) or tp is None:  #376 (line in Coconut source)

                    return _coconut_tail_call_of(Gen.__pure__)(None)  #376 (line in Coconut source)
                else:  #376 (line in Coconut source)
                    _coconut_match_check_3 = False  #376 (line in Coconut source)

        if not _coconut_match_check_3:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #377 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_3 = True  #377 (line in Coconut source)
            if _coconut_match_check_3:  #377 (line in Coconut source)
                args = _coconut_match_set_name_args  #377 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #377 (line in Coconut source)


        if not _coconut_match_check_3:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #379 (line in Coconut source)
            if _coconut_match_args_len == 3:  #379 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #379 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #379 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut_match_temp_11[1] == Ellipsis):  #379 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_11[0]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_3 = True  #379 (line in Coconut source)
            if _coconut_match_check_3:  #379 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #379 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #379 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #379 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, listOf(arbitrary(elem_tp)))  #379 (line in Coconut source)

        if not _coconut_match_check_3:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #380 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #380 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #380 (line in Coconut source)
                    if not _coconut_match_kwargs:  #380 (line in Coconut source)
                        _coconut_match_check_3 = True  #380 (line in Coconut source)
            if _coconut_match_check_3:  #380 (line in Coconut source)
                args = _coconut_match_set_name_args  #380 (line in Coconut source)

                return Gen(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #380 (line in Coconut source)

        if not _coconut_match_check_3:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_3 = True  #381 (line in Coconut source)
            if _coconut_match_check_3:  #381 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #381 (line in Coconut source)
                args = _coconut_match_set_name_args  #381 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #381 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(  #381 (line in Coconut source)
                        arbitrary(args[0] if args else int))  #382 (line in Coconut source)
                else:  #381 (line in Coconut source)
                    _coconut_match_check_3 = False  #381 (line in Coconut source)

        if not _coconut_match_check_3:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_3 = True  #384 (line in Coconut source)
            if _coconut_match_check_3:  #384 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                args = _coconut_match_set_name_args  #384 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #388 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #389 (line in Coconut source)
                        origin if origin in (frozenset, set) else frozenset,  #390 (line in Coconut source)
                        listOf(arbitrary(args[0] if args else int)))  #389 (line in Coconut source)
                else:  #388 (line in Coconut source)
                    _coconut_match_check_3 = False  #384 (line in Coconut source)

        if not _coconut_match_check_3:  # type: ignore  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  # type: ignore  #392 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  # type: ignore  #392 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  # type: ignore  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #392 (line in Coconut source)
                    _coconut_match_check_3 = True  # type: ignore  #392 (line in Coconut source)
            if _coconut_match_check_3:  # type: ignore  #392 (line in Coconut source)
                origin = _coconut_match_set_name_origin  # type: ignore  #392 (line in Coconut source)
                args = _coconut_match_set_name_args  # type: ignore  #392 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  # type: ignore  #392 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int])))  # type: ignore  #392 (line in Coconut source)
                else:  # type: ignore  #392 (line in Coconut source)
                    _coconut_match_check_3 = False  # type: ignore  #392 (line in Coconut source)

        if not _coconut_match_check_3:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_3 = True  #395 (line in Coconut source)
            if _coconut_match_check_3:  #395 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #395 (line in Coconut source)
                args = _coconut_match_set_name_args  #395 (line in Coconut source)
                if origin is Maybe or origin is Just:  #395 (line in Coconut source)

                    return _coconut_tail_call_of(frequency)([  #395 (line in Coconut source)
                            (1, Gen.__pure__(nothing)),  #397 (line in Coconut source)
                            (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #398 (line in Coconut source)
                else:  #395 (line in Coconut source)
                    _coconut_match_check_3 = False  #395 (line in Coconut source)

        if not _coconut_match_check_3:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #401 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)
                args = _coconut_match_set_name_args  #401 (line in Coconut source)

                return _coconut_tail_call_of(oneof)(  #401 (line in Coconut source)
                        [(fmap)(Left,  #403 (line in Coconut source)
                        arbitrary(args[  #404 (line in Coconut source)
                        0] if args else int)),  #403 (line in Coconut source)
                        (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #407 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #407 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_3 = True  #407 (line in Coconut source)
            if _coconut_match_check_3:  #407 (line in Coconut source)
                args = _coconut_match_set_name_args  #407 (line in Coconut source)

                return _coconut_tail_call_of(Fun.__arbitrary__)(*(args or (int, int)))  #407 (line in Coconut source)

        if not _coconut_match_check_3:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #408 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_3 = True  #408 (line in Coconut source)
            if _coconut_match_check_3:  #408 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #408 (line in Coconut source)
                args = _coconut_match_set_name_args  #408 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #412 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_data)(origin, args, origin)  #413 (line in Coconut source)
                else:  #412 (line in Coconut source)
                    _coconut_match_check_3 = False  #408 (line in Coconut source)

        if not _coconut_match_check_3:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #414 (line in Coconut source)
                if not _coconut_match_kwargs:  #414 (line in Coconut source)
                    _coconut_match_check_3 = True  #414 (line in Coconut source)
            if _coconut_match_check_3:  #414 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #414 (line in Coconut source)
                args = _coconut_match_set_name_args  #414 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and _union_variants(origin):  #418 (line in Coconut source)

                    return _coconut_tail_call_of(_arbitrary_union)(origin, args)  #419 (line in Coconut source)
                else:  #418 (line in Coconut source)
                    _coconut_match_check_3 = False  #414 (line in Coconut source)

        if not _coconut_match_check_3:  #420 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #420 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #420 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #420 (line in Coconut source)
                if not _coconut_match_kwargs:  #420 (line in Coconut source)
                    _coconut_match_check_3 = True  #420 (line in Coconut source)
            if _coconut_match_check_3:  #420 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #420 (line in Coconut source)

                raise TypeError("no Arbitrary instance for " + repr(tp))  #421 (line in Coconut source)



        if _coconut_match_check_3 is False:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)




_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def vector(tp: TypeForm[_coconut_typevar_A_18], k: int) -> Gen[T.List[_coconut_typevar_A_18]]:  #424 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #424 (line in Coconut source)


def _quot2(i: int) -> int:  #431 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #431 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #435 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #439 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #435 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #443 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #445 (line in Coconut source)
        (lambda: ((-x,) if x < 0 else ()),  #446 (line in Coconut source)
        lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)),  #447 (line in Coconut source)
        lambda: (x / 2**k for k in range(1, 8))))))  #448 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #444 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #443 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #452 (line in Coconut source)
    if (_coconut.isinstance)(xs, str):  #453 (line in Coconut source)
        return y  #453 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #452 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #456 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #461 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #463 (line in Coconut source)
    _coconut_where_removals_0 = (  #464 (line in Coconut source)
        xs[:i] + xs[i + k:]  #465 (line in Coconut source)
        for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0))  #466 (line in Coconut source)
        for i in range(0, _coconut_where_n_0 - k + 1, k))  #467 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (  #469 (line in Coconut source)
        xs[:i] + _single(xs, y) + xs[i + 1:]  #470 (line in Coconut source)
        for i, x in enumerate(xs)  #471 (line in Coconut source)
        for y in shrink_elem(x))  #472 (line in Coconut source)


    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #456 (line in Coconut source)


def _shrink_tuple(  #476 (line in Coconut source)
    shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])],  #477 (line in Coconut source)
    xs: T.Tuple[T.Any, ...]  #478 (line in Coconut source)
    ) -> T.Iterator[T.Any]:  #479 (line in Coconut source)
    return (  #480 (line in Coconut source)
        xs[:i] + (y,) + xs[i + 1:]  #481 (line in Coconut source)
        for i, (x, shr) in enumerate(zip(xs, shrinkers))  #482 (line in Coconut source)
        for y in shr(x))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #476 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #487 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def shrink(tp: T.Any, x: _coconut_typevar_A_19) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #487 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #491 (line in Coconut source)
    _load_instances()  #493 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #494 (line in Coconut source)


    return _coconut_tail_call_of(_shrink_as)(_coconut_where_origin_1, _coconut_where_args_1, x)  #492 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #487 (line in Coconut source)


if TYPE_CHECKING:  #497 (line in Coconut source)
    @_coconut_tco  #497 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #497 (line in Coconut source)
        """shrink, given tp's origin and args."""  #497 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #522 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #528 (line in Coconut source)
        _coconut_case_x_0 = x  #500 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__shrink__"):  #500 (line in Coconut source)
            return method(_coconut_case_x_0, "__shrink__")(*args)  #500 (line in Coconut source)
        _coconut_case_item_18 = origin  #501 (line in Coconut source)
        if _coconut.bool():  #501 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #501 (line in Coconut source)
            return [False,] if _coconut_case_x_1 else []  #501 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #502 (line in Coconut source)
        _coconut_case_origin_11 = origin  #502 (line in Coconut source)
        if _coconut_case_origin_11 is int or _coconut_case_origin_11 is T.Any and (_coconut.isinstance)(_coconut_case_x_2, int):  #502 (line in Coconut source)
            return ([] if (_coconut.isinstance)(_coconut_case_x_2, bool) else shrinkIntegral(_coconut_case_x_2))  #503 (line in Coconut source)
        _coconut_case_item_19 = origin  #505 (line in Coconut source)
        if _coconut.bool():  #505 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #505 (line in Coconut source)
            return _shrink_float(_coconut_case_x_3)  #505 (line in Coconut source)
        _coconut_case_item_20 = origin  #506 (line in Coconut source)
        if _coconut.bool():  #506 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #506 (line in Coconut source)
            return shrinkList(lambda c: ["a",] if c != "a" else [], _coconut_case_x_4)  #506 (line in Coconut source)
        if _coconut.bool():  #507 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #507 (line in Coconut source)
            return next((shrink(a, _coconut_case_x_5) for a in args if _matches(a, _coconut_case_x_5)), [])  #507 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        _coconut_case_item_21 = origin  #509 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #509 (line in Coconut source)
        _coconut_case_item_22 = args  #509 (line in Coconut source)
        if _coconut.bool():  #509 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #509 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence)  #509 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 2  #509 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_22[1]  # pyright: ignore[reportGeneralTypeIssues]  #509 (line in Coconut source)
            elem_tp = _coconut_case_item_22[0]  # pyright: ignore[reportGeneralTypeIssues]  #509 (line in Coconut source)
            return shrinkList(_coconut_partial(shrink, elem_tp), _coconut_case_x_6)  #509 (line in Coconut source)
        _coconut_case_item_24 = origin  #510 (line in Coconut source)
        if _coconut.bool():  #510 (line in Coconut source)
            _coconut_case_args_9 = _coconut_case_x_7 = _coconut_sentinel  #510 (line in Coconut source)
            return _shrink_tuple([_coconut_partial(shrink, a) for a in _coconut_case_args_9], _coconut_case_x_7)  #510 (line in Coconut source)
        _coconut_case_args_10 = _coconut_case_x_8 = _coconut_sentinel  #511 (line in Coconut source)
        _coconut_case_origin_12 = origin  #511 (line in Coconut source)
        if _coconut_case_origin_12 in (list, _abc.Sequence, _abc.Iterable):  #511 (line in Coconut source)
            return shrinkList(  #511 (line in Coconut source)
                _coconut_partial(shrink, _coconut_case_args_10[0] if _coconut_case_args_10 else int), _coconut_case_x_8)  #512 (line in Coconut source)
        _coconut_case_args_11 = _coconut_case_x_9 = _coconut_sentinel  #514 (line in Coconut source)
        _coconut_case_origin_13 = origin  #514 (line in Coconut source)
        if _coconut_case_origin_13 in (frozenset, set, _abc.Set):  #514 (line in Coconut source)
            return ((fmap)(type(_coconut_case_x_9),  #516 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, _coconut_case_args_11[0] if _coconut_case_args_11 else int), sorted(_coconut_case_x_9, key=repr))))  #515 (line in Coconut source)
        _coconut_case_args_12 = _coconut_case_x_10 = _coconut_sentinel  #518 (line in Coconut source)
        _coconut_case_origin_14 = origin  #518 (line in Coconut source)
        if _coconut_case_origin_14 in (dict, _abc.Mapping):  #518 (line in Coconut source)
            return ((fmap)(dict,  #520 (line in Coconut source)
                shrinkList(_coconut_partial(shrink, tuple[_coconut_case_args_12] if _coconut_case_args_12 else tuple[int, int]), list(_coconut_case_x_10.items()))))  #519 (line in Coconut source)
        _coconut_case_item_25 = x  #522 (line in Coconut source)
        if _coconut.bool():  #522 (line in Coconut source)
            _coconut_case_args_13 = _coconut_case_y_0 = _coconut_sentinel  #522 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, Just)  #522 (line in Coconut source)
            _coconut_case_origin_15 = origin  #522 (line in Coconut source)
            if _coconut_case_origin_15 is Maybe or _coconut_case_origin_15 is Just:  #522 (line in Coconut source)
                return [nothing,] + [  #522 (line in Coconut source)
                    Just(z) for z in shrink(_coconut_case_args_13[0] if _coconut_case_args_13 else int, _coconut_case_y_0)]  #523 (line in Coconut source)
        _coconut_case_item_26 = origin  #525 (line in Coconut source)
        _coconut_case_item_27 = x  #525 (line in Coconut source)
        if _coconut.bool():  #526 (line in Coconut source)
            _coconut_case_args_14 = l = _coconut_sentinel  #525 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, Left)  #526 (line in Coconut source)
            return [Left(z) for z in shrink(_coconut_case_args_14[0] if _coconut_case_args_14 else int, l)]  #526 (line in Coconut source)
        _coconut_case_item_28 = origin  #528 (line in Coconut source)
        _coconut_case_item_29 = x  #528 (line in Coconut source)
        if _coconut.bool():  #529 (line in Coconut source)
            _coconut_case_args_15 = r = _coconut_sentinel  #528 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, Right)  #529 (line in Coconut source)
            return [Right(z) for z in shrink(_coconut_case_args_15[1] if len(_coconut_case_args_15) > 1 else int, r)]  #529 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_args_16 = _coconut_case_x_11 = _coconut_sentinel  #531 (line in Coconut source)
        if (hasattr)(_coconut_case_x_11, "_fields") and (isinstance)(_coconut_case_x_11, _coconut_case_origin_16):  #531 (line in Coconut source)
            _coconut_where_fields_0 = tuple((getattr(_coconut_case_x_11, name) for name in _coconut_case_x_11._fields))  #538 (line in Coconut source)
            _coconut_where_types_1 = (tuple)(field_types(type(_coconut_case_x_11), _coconut_case_args_16, _coconut_case_origin_16).values())  #539 (line in Coconut source)
            return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is _coconut_case_origin_16),  #532 (line in Coconut source)
                    lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(_coconut_case_x_11))(*ys),  #535 (line in Coconut source)
                    _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #534 (line in Coconut source)

        return []  #540 (line in Coconut source)


else:  #497 (line in Coconut source)
    @_coconut_tco  #497 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #497 (line in Coconut source)
    def _shrink_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #497 (line in Coconut source)
        """shrink, given tp's origin and args."""  #497 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #497 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #497 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #497 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #497 (line in Coconut source)
        if not _coconut_match_check_4:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #500 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #500 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #500 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #500 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #500 (line in Coconut source)
                if not _coconut_match_kwargs:  #500 (line in Coconut source)
                    _coconut_match_check_4 = True  #500 (line in Coconut source)
            if _coconut_match_check_4:  #500 (line in Coconut source)
                args = _coconut_match_set_name_args  #500 (line in Coconut source)
                x = _coconut_match_set_name_x  #500 (line in Coconut source)
                if (defines)(x, "__shrink__"):  #500 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__shrink__"))(*args)  #500 (line in Coconut source)
                else:  #500 (line in Coconut source)
                    _coconut_match_check_4 = False  #500 (line in Coconut source)

        if not _coconut_match_check_4:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #501 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #501 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #501 (line in Coconut source)
                    if not _coconut_match_kwargs:  #501 (line in Coconut source)
                        _coconut_match_check_4 = True  #501 (line in Coconut source)
            if _coconut_match_check_4:  #501 (line in Coconut source)
                x = _coconut_match_set_name_x  #501 (line in Coconut source)

                return [False,] if x else []  #501 (line in Coconut source)

        if not _coconut_match_check_4:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #502 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #502 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #502 (line in Coconut source)
                if not _coconut_match_kwargs:  #502 (line in Coconut source)
                    _coconut_match_check_4 = True  #502 (line in Coconut source)
            if _coconut_match_check_4:  #502 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #502 (line in Coconut source)
                x = _coconut_match_set_name_x  #502 (line in Coconut source)
                if origin is int or origin is T.Any and (_coconut.isinstance)(x, int):  #502 (line in Coconut source)

                    if (_coconut.isinstance)(x, bool):  #503 (line in Coconut source)
                        return []  #503 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #503 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut_match_check_4 = False  #502 (line in Coconut source)

        if not _coconut_match_check_4:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                if _coconut_match_args[0] == float:  #505 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #505 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #505 (line in Coconut source)
                    if not _coconut_match_kwargs:  #505 (line in Coconut source)
                        _coconut_match_check_4 = True  #505 (line in Coconut source)
            if _coconut_match_check_4:  #505 (line in Coconut source)
                x = _coconut_match_set_name_x  #505 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_float)(x)  #505 (line in Coconut source)

        if not _coconut_match_check_4:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                if _coconut_match_args[0] == str:  #506 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #506 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #506 (line in Coconut source)
                    if not _coconut_match_kwargs:  #506 (line in Coconut source)
                        _coconut_match_check_4 = True  #506 (line in Coconut source)
            if _coconut_match_check_4:  #506 (line in Coconut source)
                x = _coconut_match_set_name_x  #506 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #506 (line in Coconut source)

        if not _coconut_match_check_4:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #507 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #507 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #507 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_19  #507 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #507 (line in Coconut source)
                    if not _coconut_match_kwargs:  #507 (line in Coconut source)
                        _coconut_match_check_4 = True  #507 (line in Coconut source)
            if _coconut_match_check_4:  #507 (line in Coconut source)
                args = _coconut_match_set_name_args  #507 (line in Coconut source)
                x = _coconut_match_set_name_x  #507 (line in Coconut source)

                return next((shrink(a, x) for a in args if _matches(a, x)), [])  #507 (line in Coconut source)


        if not _coconut_match_check_4:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #509 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #509 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #509 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #509 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #509 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_21[1] == Ellipsis):  #509 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_21[0]  #509 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_4 = True  #509 (line in Coconut source)
            if _coconut_match_check_4:  #509 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #509 (line in Coconut source)
                x = _coconut_match_set_name_x  #509 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #509 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #509 (line in Coconut source)

                return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #509 (line in Coconut source)

        if not _coconut_match_check_4:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #510 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #510 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #510 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_23  #510 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #510 (line in Coconut source)
                    if not _coconut_match_kwargs:  #510 (line in Coconut source)
                        _coconut_match_check_4 = True  #510 (line in Coconut source)
            if _coconut_match_check_4:  #510 (line in Coconut source)
                args = _coconut_match_set_name_args  #510 (line in Coconut source)
                x = _coconut_match_set_name_x  #510 (line in Coconut source)

                return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #510 (line in Coconut source)

        if not _coconut_match_check_4:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #511 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #511 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #511 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #511 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #511 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_27  #511 (line in Coconut source)
                if not _coconut_match_kwargs:  #511 (line in Coconut source)
                    _coconut_match_check_4 = True  #511 (line in Coconut source)
            if _coconut_match_check_4:  #511 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #511 (line in Coconut source)
                args = _coconut_match_set_name_args  #511 (line in Coconut source)
                x = _coconut_match_set_name_x  #511 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #511 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(  #511 (line in Coconut source)
                        shrink, args[0] if args else int), x)  #512 (line in Coconut source)
                else:  #511 (line in Coconut source)
                    _coconut_match_check_4 = False  #511 (line in Coconut source)

        if not _coconut_match_check_4:  #514 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #514 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #514 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #514 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #514 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #514 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_28  #514 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_29  #514 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #514 (line in Coconut source)
                if not _coconut_match_kwargs:  #514 (line in Coconut source)
                    _coconut_match_check_4 = True  #514 (line in Coconut source)
            if _coconut_match_check_4:  #514 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #514 (line in Coconut source)
                args = _coconut_match_set_name_args  #514 (line in Coconut source)
                x = _coconut_match_set_name_x  #514 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #514 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type(x),  #516 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr)))  #515 (line in Coconut source)
                else:  #514 (line in Coconut source)
                    _coconut_match_check_4 = False  #514 (line in Coconut source)

        if not _coconut_match_check_4:  #518 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #518 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #518 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #518 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_31  #518 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_32  #518 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #518 (line in Coconut source)
                if not _coconut_match_kwargs:  #518 (line in Coconut source)
                    _coconut_match_check_4 = True  #518 (line in Coconut source)
            if _coconut_match_check_4:  #518 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #518 (line in Coconut source)
                args = _coconut_match_set_name_args  #518 (line in Coconut source)
                x = _coconut_match_set_name_x  #518 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #518 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict,  #520 (line in Coconut source)
                        shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items())))  #519 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    _coconut_match_check_4 = False  #518 (line in Coconut source)

        if not _coconut_match_check_4:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #522 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #522 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #522 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #522 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #522 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else  #522 (line in Coconut source)
                    _coconut_checkable(Just)):  #523 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #522 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #522 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_35[0]  #522 (line in Coconut source)
                        if not _coconut_match_kwargs:  #522 (line in Coconut source)
                            _coconut_match_check_4 = True  #522 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #522 (line in Coconut source)
                        _coconut_match_check_4 = None  #522 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #522 (line in Coconut source)
            if _coconut_match_check_4:  #522 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #522 (line in Coconut source)
                args = _coconut_match_set_name_args  #522 (line in Coconut source)
                y = _coconut_match_set_name_y  #522 (line in Coconut source)
                if origin is Maybe or origin is Just:  #522 (line in Coconut source)

                    return [nothing,] + [  #522 (line in Coconut source)
                        Just(z) for z in shrink(args[0] if args else int, y)]  #523 (line in Coconut source)
                else:  #522 (line in Coconut source)
                    _coconut_match_check_4 = False  #522 (line in Coconut source)

        if not _coconut_match_check_4:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #525 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #525 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #525 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #525 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #525 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #525 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Left, 'Left', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #525 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_37[0]  #525 (line in Coconut source)
                            if not _coconut_match_kwargs:  #525 (line in Coconut source)
                                _coconut_match_check_4 = True  #525 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #525 (line in Coconut source)
                            _coconut_match_check_4 = None  #525 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_36, Left, 'Left', 1, ())  #525 (line in Coconut source)
            if _coconut_match_check_4:  #525 (line in Coconut source)
                args = _coconut_match_set_name_args  #525 (line in Coconut source)
                l = _coconut_match_set_name_l  #525 (line in Coconut source)

                return [Left(z) for z in shrink(args[0] if args else int, l)]  #526 (line in Coconut source)

        if not _coconut_match_check_4:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #528 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #528 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #528 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #528 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2]  #528 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #528 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Right, 'Right', 1)  # type: _coconut_matched_fields  #528 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #528 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_39[0]  #528 (line in Coconut source)
                            if not _coconut_match_kwargs:  #528 (line in Coconut source)
                                _coconut_match_check_4 = True  #528 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #528 (line in Coconut source)
                            _coconut_match_check_4 = None  #528 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_38, Right, 'Right', 1, ())  #528 (line in Coconut source)
            if _coconut_match_check_4:  #528 (line in Coconut source)
                args = _coconut_match_set_name_args  #528 (line in Coconut source)
                r = _coconut_match_set_name_r  #528 (line in Coconut source)

                return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #529 (line in Coconut source)

        if not _coconut_match_check_4:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #531 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #531 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #531 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #531 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #531 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #531 (line in Coconut source)
                if not _coconut_match_kwargs:  #531 (line in Coconut source)
                    _coconut_match_check_4 = True  #531 (line in Coconut source)
            if _coconut_match_check_4:  #531 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #531 (line in Coconut source)
                args = _coconut_match_set_name_args  #531 (line in Coconut source)
                x = _coconut_match_set_name_x  #531 (line in Coconut source)
                if (hasattr)(x, "_fields") and (isinstance)(x, origin):  #531 (line in Coconut source)

                    _coconut_where_fields_0 = tuple((getattr(x, name) for name in x._fields))  #538 (line in Coconut source)
                    _coconut_where_types_1 = (tuple)(field_types(type(x), args, origin).values())  #539 (line in Coconut source)
                    return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (y for y, tp in zip(_coconut_where_fields_0, _coconut_where_types_1) if type_parts(tp)[0] is origin),  #532 (line in Coconut source)
                            lambda: ((_builtins.map)(lambda ys: T.cast(T.Any, type(x))(*ys),  #535 (line in Coconut source)
                            _shrink_tuple([_coconut_partial(shrink, tp) for tp in _coconut_where_types_1], _coconut_where_fields_0)))))))  #534 (line in Coconut source)

                else:  #531 (line in Coconut source)
                    _coconut_match_check_4 = False  #531 (line in Coconut source)

        if not _coconut_match_check_4:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #540 (line in Coconut source)
            if _coconut_match_args_len == 3:  #540 (line in Coconut source)
                if not _coconut_match_kwargs:  #540 (line in Coconut source)
                    _coconut_match_check_4 = True  #540 (line in Coconut source)
            if _coconut_match_check_4:  #540 (line in Coconut source)

                return []  #540 (line in Coconut source)



        if not _coconut_match_check_4:  #497 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #497 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #543 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #544 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #543 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #550 (line in Coconut source)
if TYPE_CHECKING:  #550 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_20'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #550 (line in Coconut source)
        __match_args__ = ('getPositive',)  #550 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_20'):  #550 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #550 (line in Coconut source)
        @_coconut.property  #550 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_20':  #550 (line in Coconut source)
            raise _coconut.NotImplementedError()  #550 (line in Coconut source)
else:  #550 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_20')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #550 (line in Coconut source)
        __slots__ = ()  #550 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_A_20]):  #550 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #554 (line in Coconut source)

    __slots__ = ()  #550 (line in Coconut source)
    _coconut_is_data = True  #550 (line in Coconut source)
    __match_args__ = ('getPositive',)  #550 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #550 (line in Coconut source)
    def __eq__(self, other):  #550 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #550 (line in Coconut source)
    def __hash__(self):  #550 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #550 (line in Coconut source)
    if not TYPE_CHECKING:  #550 (line in Coconut source)
        getPositive: _coconut_typevar_A_20  #550 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #550 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #550 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #550 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #550 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #550 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #550 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #550 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #550 (line in Coconut source)

    @classmethod  #556 (line in Coconut source)
    @_coconut_tco  #557 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #557 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #558 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #560 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, T.cast(T.Any, self.getPositive)) if y > 0)  #561 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPositive',))  #561 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #564 (line in Coconut source)
if TYPE_CHECKING:  #564 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_21'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #564 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #564 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_21'):  #564 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #564 (line in Coconut source)
        @_coconut.property  #564 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_21':  #564 (line in Coconut source)
            raise _coconut.NotImplementedError()  #564 (line in Coconut source)
else:  #564 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_21')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #564 (line in Coconut source)
        __slots__ = ()  #564 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_21], _coconut.typing.Generic[_coconut_typevar_A_21]):  #564 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #567 (line in Coconut source)

    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        getNonNegative: _coconut_typevar_A_21  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #564 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)

    @classmethod  #569 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #570 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #571 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #573 (line in Coconut source)
        return (NonNegative(y)  #574 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonNegative))  #575 (line in Coconut source)
            if y >= 0)  #576 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonNegative',))  #573 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #580 (line in Coconut source)
if TYPE_CHECKING:  #580 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_22'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #580 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #580 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_22'):  #580 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #580 (line in Coconut source)
        @_coconut.property  #580 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_22':  #580 (line in Coconut source)
            raise _coconut.NotImplementedError()  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_22')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #580 (line in Coconut source)
        __slots__ = ()  #580 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_22], _coconut.typing.Generic[_coconut_typevar_A_22]):  #580 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #583 (line in Coconut source)

    __slots__ = ()  #580 (line in Coconut source)
    _coconut_is_data = True  #580 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #580 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #580 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #580 (line in Coconut source)
    def __eq__(self, other):  #580 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #580 (line in Coconut source)
    def __hash__(self):  #580 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #580 (line in Coconut source)
    if not TYPE_CHECKING:  #580 (line in Coconut source)
        getNonZero: _coconut_typevar_A_22  #580 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #580 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #580 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #580 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #580 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #580 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #580 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #580 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #580 (line in Coconut source)

    @classmethod  #585 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #586 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #587 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #589 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #590 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonZero',))  #590 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #593 (line in Coconut source)
if TYPE_CHECKING:  #593 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #593 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #593 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_23]'):  #593 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #593 (line in Coconut source)
        @_coconut.property  #593 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_23]':  #593 (line in Coconut source)
            raise _coconut.NotImplementedError()  #593 (line in Coconut source)
else:  #593 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #593 (line in Coconut source)
        __slots__ = ()  #593 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #593 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #597 (line in Coconut source)

    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #593 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        getNonEmpty: T.List[_coconut_typevar_A_23]  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #593 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)

    @classmethod  #599 (line in Coconut source)
    @_coconut_tco  #600 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #600 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonEmptyList, listOf1(arbitrary(tp)))  #601 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #603 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #604 (line in Coconut source)


    # Properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonEmpty',))  #604 (line in Coconut source)

class _Outcome(_coconut.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[_coconut.Union[str, (_coconut.typing.Callable[[], str])], ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]'), ("reason", '_coconut.typing.Optional[str]'), ("tables", 'T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]'), ("options", 'T.Dict[str, T.Any]'), ("on_failure", 'T.Tuple[IO[T.Any], ...]')])):  #610 (line in Coconut source)
    """
    What a test case did: whether it passed (None if it was discarded),
    what to report about it, and the options that its property set.
    """  #624 (line in Coconut source)


    __slots__ = ()  #610 (line in Coconut source)
    _coconut_is_data = True  #610 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure')  #610 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #610 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #610 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #610 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #610 (line in Coconut source)
    def __eq__(self, other):  #610 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #610 (line in Coconut source)
    def __hash__(self):  #610 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #610 (line in Coconut source)
    if not TYPE_CHECKING:  #610 (line in Coconut source)
        ok: _coconut.typing.Optional[bool]  #610 (line in Coconut source)
        args: T.Tuple[_coconut.Union[str, (_coconut.typing.Callable[[], str])], ...]  #610 (line in Coconut source)
        labels: T.Tuple[str, ...]  #610 (line in Coconut source)
        messages: T.Tuple[str, ...]  #610 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]  #610 (line in Coconut source)
        reason: _coconut.typing.Optional[str]  #610 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]  #610 (line in Coconut source)
        options: T.Dict[str, T.Any]  #610 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]  #610 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #610 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #610 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #610 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #610 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #610 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error, reason, tables, options, on_failure,) = _coconut.data_field_getters(9)  #610 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #610 (line in Coconut source)
    def __new__(cls,  #610 (line in Coconut source)
        ok: _coconut.typing.Optional[bool],  #611 (line in Coconut source)
        args: T.Tuple[_coconut.Union[str, (_coconut.typing.Callable[[], str])], ...]=(),  #612 (line in Coconut source)
        labels: T.Tuple[str, ...]=(),  #613 (line in Coconut source)
        messages: T.Tuple[str, ...]=(),  #614 (line in Coconut source)
        error: _coconut.typing.Optional[BaseException]=None,  #615 (line in Coconut source)
        reason: _coconut.typing.Optional[str]=None,  #616 (line in Coconut source)
        tables: T.Tuple[(_coconut.typing.Tuple[str, T.Tuple[str, ...]]), ...]=(),  #617 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #618 (line in Coconut source)
        on_failure: T.Tuple[IO[T.Any], ...]=()):  #619 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error, reason, tables, options, on_failure))  #610 (line in Coconut source)
    if not TYPE_CHECKING:  #610 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7]}  #610 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "messages": __new__.__defaults__[2], "error": __new__.__defaults__[3], "reason": __new__.__defaults__[4], "tables": __new__.__defaults__[5], "options": __new__.__defaults__[6], "on_failure": __new__.__defaults__[7]}  #610 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ok', 'args', 'labels', 'messages', 'error', 'reason', 'tables', 'options', 'on_failure'))  #610 (line in Coconut source)

class Discard(Exception):  #627 (line in Coconut source)
    """What discard raises."""  #628 (line in Coconut source)


class _Rose(_coconut.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #631 (line in Coconut source)
    __slots__ = ()  #631 (line in Coconut source)
    _coconut_is_data = True  #631 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #631 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #631 (line in Coconut source)
    def __eq__(self, other):  #631 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #631 (line in Coconut source)
    def __hash__(self):  #631 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #631 (line in Coconut source)
    if not TYPE_CHECKING:  #631 (line in Coconut source)
        outcome: _Outcome  #631 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]  #631 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #631 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #631 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #631 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #631 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #631 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #631 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #631 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #631 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #631 (line in Coconut source)
    if not TYPE_CHECKING:  #631 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #631 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0]}  #631 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outcome', 'children'))  #631 (line in Coconut source)


class Property(_coconut.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]')])):  #634 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #638 (line in Coconut source)
    __slots__ = ()  #634 (line in Coconut source)
    _coconut_is_data = True  #634 (line in Coconut source)
    __match_args__ = ('rose',)  #634 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #634 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #634 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #634 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #634 (line in Coconut source)
    def __eq__(self, other):  #634 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #634 (line in Coconut source)
    def __hash__(self):  #634 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #634 (line in Coconut source)
    if not TYPE_CHECKING:  #634 (line in Coconut source)
        rose: _coconut.typing.Callable[[int, _random.Random], _Rose]  #634 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #634 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #634 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #634 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #634 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose,) = _coconut.data_field_getters(1)  #634 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #634 (line in Coconut source)

    def __repr__(self) -> str:  #639 (line in Coconut source)
        return "<Property>"  #639 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rose',))  #639 (line in Coconut source)

def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #642 (line in Coconut source)
    return _Rose(_Outcome(ok))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #642 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #646 (line in Coconut source)
    try:  #647 (line in Coconut source)
        result = func()  #648 (line in Coconut source)
    except Discard:  #649 (line in Coconut source)
        return _coconut_tail_call_of(_bool_rose)(None)  #650 (line in Coconut source)
    except Exception as err:  #651 (line in Coconut source)
        return _Rose(_Outcome(False, error=err))  #652 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #646 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #656 (line in Coconut source)
    import inspect  #657 (line in Coconut source)
    hints = T.get_type_hints(func)  #658 (line in Coconut source)
    return [  #659 (line in Coconut source)
        hints.get(p.name, T.Any)  #660 (line in Coconut source)
        for p in inspect.signature(func).parameters.values()  #661 (line in Coconut source)
        if p.default is inspect.Parameter.empty and p.kind in (  #662 (line in Coconut source)
            p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #656 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def _function_property(  #668 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #669 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #670 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=()  #671 (line in Coconut source)
    ) -> Property:  #672 (line in Coconut source)
    if not types:  #673 (line in Coconut source)
        return Property(lambda n, r: _call_rose(lambda: func(*args), n, r))  #673 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(  #673 (line in Coconut source)
        arbitrary(types[0]),  #674 (line in Coconut source)
        _coconut_partial(shrink, types[0]),  #675 (line in Coconut source)
        lambda x: _function_property(func, types[1:], args + (x,)))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #668 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def property(prop: T.Any) -> Property:  #680 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None or () (success), an
    --  assertion (an IO action, as with the quickcheck-io package), or a
    --  function whose parameters are annotated with the types to generate;
    --  an action or function that raises (e.g. on a failed assert) fails
    """  #687 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #688 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #689 (line in Coconut source)
    if TYPE_CHECKING:  #689 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #689 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Property):  #689 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_0, Property, 'Property', 0, star=True)  #689 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #689 (line in Coconut source)
            _coconut_case_match_check_0 = True  #689 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #689 (line in Coconut source)
        if TYPE_CHECKING:  #689 (line in Coconut source)
            assert _coconut.isinstance(prop, Property)  #689 (line in Coconut source)
        return prop  #690 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #691 (line in Coconut source)
        if TYPE_CHECKING:  #691 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #691 (line in Coconut source)
            assert not _coconut.isinstance(prop, Property)  #691 (line in Coconut source)
        _coconut_case_match_check_0 = True  #691 (line in Coconut source)
        if _coconut_case_match_check_0:  #691 (line in Coconut source)
            _coconut_case_match_check_0 = False  #691 (line in Coconut source)
            if not _coconut_case_match_check_0:  #691 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_0, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_0, bool, 'bool', 0) is not None)):  #691 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #691 (line in Coconut source)

            if not _coconut_case_match_check_0:  #691 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #691 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #691 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #691 (line in Coconut source)
            if TYPE_CHECKING:  #691 (line in Coconut source)
                assert _coconut.isinstance(prop, bool) or prop is None  #691 (line in Coconut source)
            return Property(const(_bool_rose(prop is not False)))  #692 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #693 (line in Coconut source)
        if TYPE_CHECKING:  #693 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #693 (line in Coconut source)
            assert not _coconut.isinstance(prop, bool) and prop is not None  #693 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IO if TYPE_CHECKING or _coconut_type(IO) is _coconut_type else _coconut_checkable(IO)):  #693 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_0, IO, 'IO', 1)  # type: _coconut_matched_fields  #693 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #693 (line in Coconut source)
                _coconut_case_match_check_0 = True  #693 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #693 (line in Coconut source)
            if TYPE_CHECKING:  #693 (line in Coconut source)
                assert _coconut.isinstance(prop, IO)  #693 (line in Coconut source)
            return Property(lambda n, r: _call_rose(lambda: unIO(prop), n, r))  #694 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #695 (line in Coconut source)
        if TYPE_CHECKING:  #695 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #695 (line in Coconut source)
            assert not _coconut.isinstance(prop, _coconut.unhandled_data_type(IO, 1)[0] or IO)  #695 (line in Coconut source)
        _coconut_case_match_check_0 = True  #695 (line in Coconut source)
        if _coconut_case_match_check_0 and not (type(prop) is tuple and not prop):  #695 (line in Coconut source)
            _coconut_case_match_check_0 = False  #695 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                assert type(prop) is tuple and not prop  #695 (line in Coconut source)
            return Property(const(_bool_rose(True)))  #696 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #697 (line in Coconut source)
        if TYPE_CHECKING:  #697 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #697 (line in Coconut source)
        _coconut_case_match_check_0 = True  #697 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #697 (line in Coconut source)
            _coconut_case_match_check_0 = False  #697 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #697 (line in Coconut source)
            if TYPE_CHECKING:  #697 (line in Coconut source)
                assert callable(prop)  #697 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #698 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #688 (line in Coconut source)
        if TYPE_CHECKING:  #688 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #688 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property) or _coconut.isinstance(_coconut_case_match_to_0, bool) or _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IO, 1)[0] or IO):  #688 (line in Coconut source)
                _coconut.match_already_handled()  #688 (line in Coconut source)
            else:  #688 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #688 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #688 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #680 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _with_arg(show_arg: _coconut.typing.Callable[[], str], rose: _Rose) -> _Rose:  #702 (line in Coconut source)
    """An argument for a test, which is only shown now if the test failed (most of them don't)."""  #703 (line in Coconut source)
    _coconut_where_arg_0 = show_arg() if rose.outcome.ok is False else show_arg  #705 (line in Coconut source)


    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(_coconut_where_arg_0,) + rose.outcome.args))  #704 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #702 (line in Coconut source)


def _shown_args(outcome: _Outcome) -> T.List[str]:  #708 (line in Coconut source)
    return [arg if (_coconut.isinstance)(arg, str) else arg() for arg in outcome.args]  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_args)  #708 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _rose_for(  #712 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #713 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #714 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #715 (line in Coconut source)
    n: int,  #716 (line in Coconut source)
    seed: int,  #717 (line in Coconut source)
    x: T.Any  #718 (line in Coconut source)
    ) -> _Rose:  #719 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #720 (line in Coconut source)
    _coconut_where_rose_0 = _call_rose(lambda: func(x), n, _random.Random(seed))  #726 (line in Coconut source)
    # (x is shown after it's used, since a Fun shows how it was used)
    _coconut_where_tagged_0 = _map_rose(lambda rose: _with_arg(_coconut_partial(show_arg, x), rose), _coconut_where_rose_0)  #728 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_tagged_0._replace)(  #721 (line in Coconut source)
        children=lambda: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (  #722 (line in Coconut source)
            _rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)),  #723 (line in Coconut source)
        lambda: _coconut_where_tagged_0.children()))))  #724 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #712 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def _for_all_rose(  #731 (line in Coconut source)
    gen: Gen,  #732 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #733 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #734 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #735 (line in Coconut source)
    n: int,  #736 (line in Coconut source)
    r: _random.Random  #737 (line in Coconut source)
    ) -> _Rose:  #738 (line in Coconut source)
    _coconut_where_x_0 = asGen(gen).run(n, r)  #740 (line in Coconut source)


    return _coconut_tail_call_of(_rose_for)(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #739 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #731 (line in Coconut source)


def forAllShrinkShow(  #743 (line in Coconut source)
    gen: Gen,  #744 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #745 (line in Coconut source)
    show_arg: _coconut.typing.Callable[[T.Any], str],  #746 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #747 (line in Coconut source)
    ) -> Property:  #748 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #751 (line in Coconut source)
    return Property(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #743 (line in Coconut source)


@_coconut_tco  #755 (line in Coconut source)
def forAllShrink(  #755 (line in Coconut source)
    gen: Gen,  #756 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #757 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #758 (line in Coconut source)
    ) -> Property:  #759 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #762 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #755 (line in Coconut source)


@_coconut_tco  #766 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #766 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #770 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #766 (line in Coconut source)


@_coconut_tco  #774 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #774 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #774 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def _map_outcome(func: _coconut.typing.Callable[[_Outcome], _Outcome], prop: T.Any) -> Property:  #778 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=func(rose.outcome)), prop)  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_outcome)  #778 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def _with_option(name: str, value: T.Any, prop: T.Any) -> Property:  #782 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(options=o.options | {name: value}), prop)  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_option)  #782 (line in Coconut source)


@_coconut_tco  #786 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #786 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #786 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #790 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #794 (line in Coconut source)
    if cond:  #795 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #795 (line in Coconut source)
    return Property(const(_bool_rose(None)))  #795 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #790 (line in Coconut source)


@_coconut_tco  #801 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #801 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #805 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #806 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #801 (line in Coconut source)


@_coconut_tco  #812 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #812 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #816 (line in Coconut source)
    if x == y:  #817 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #817 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " /= " + show(y), False)  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #812 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #820 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(messages=o.messages + (msg,)), prop)  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #820 (line in Coconut source)


@_coconut_tco  #828 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #828 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(labels=o.labels + (name,)), prop)  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #828 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #836 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #839 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #836 (line in Coconut source)


@_coconut_tco  #843 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #843 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #846 (line in Coconut source)
    if cond:  #847 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #847 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #843 (line in Coconut source)


@_coconut_tco  #850 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #850 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #853 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #850 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #857 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", n, prop)  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #857 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def once(prop: T.Any) -> Property:  #864 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #867 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #864 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #871 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #878 (line in Coconut source)


    return (_Rose(_Outcome(  #872 (line in Coconut source)
        None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True,  #873 (line in Coconut source)
        labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)),  #874 (line in Coconut source)
        tables=tuple((table for rose in _coconut_where_roses_0 for table in rose.outcome.tables)),  #875 (line in Coconut source)
        options=reduce((_coconut.operator.or_), [rose.outcome.options for rose in _coconut_where_roses_0], {}))) if  #876 (line in Coconut source)
        (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #872 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #871 (line in Coconut source)


def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #881 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #885 (line in Coconut source)
    return Property(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #881 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #889 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #895 (line in Coconut source)


    return (_Rose(  #890 (line in Coconut source)
        _Outcome(  #891 (line in Coconut source)
            False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if  #892 (line in Coconut source)
        (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #890 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #889 (line in Coconut source)


def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #898 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #902 (line in Coconut source)
    return Property(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #903 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #898 (line in Coconut source)


class Args(_coconut.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]'), ("replay", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')])):  #909 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000);
    --  replay is a Failure's (usedSeed, usedSize), to run that test first
    """  #922 (line in Coconut source)


    __slots__ = ()  #909 (line in Coconut source)
    _coconut_is_data = True  #909 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay')  #909 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #909 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #909 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #909 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #909 (line in Coconut source)
    def __eq__(self, other):  #909 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #909 (line in Coconut source)
    def __hash__(self):  #909 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #909 (line in Coconut source)
    if not TYPE_CHECKING:  #909 (line in Coconut source)
        maxSuccess: int  #909 (line in Coconut source)
        maxDiscardRatio: int  #909 (line in Coconut source)
        maxSize: int  #909 (line in Coconut source)
        maxShrinks: int  #909 (line in Coconut source)
        chatty: bool  #909 (line in Coconut source)
        seed: _coconut.typing.Optional[int]  #909 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]  #909 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #909 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #909 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #909 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #909 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #909 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay,) = _coconut.data_field_getters(7)  #909 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #909 (line in Coconut source)
    def __new__(cls,  #909 (line in Coconut source)
        maxSuccess: int=100,  #910 (line in Coconut source)
        maxDiscardRatio: int=10,  #911 (line in Coconut source)
        maxSize: int=100,  #912 (line in Coconut source)
        maxShrinks: int=1000,  #913 (line in Coconut source)
        chatty: bool=True,  #914 (line in Coconut source)
        seed: _coconut.typing.Optional[int]=None,  #915 (line in Coconut source)
        replay: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]=None):  #916 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed, replay))  #909 (line in Coconut source)
    if not TYPE_CHECKING:  #909 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #909 (line in Coconut source)
        _field_defaults = {"maxSuccess": __new__.__defaults__[0], "maxDiscardRatio": __new__.__defaults__[1], "maxSize": __new__.__defaults__[2], "maxShrinks": __new__.__defaults__[3], "chatty": __new__.__defaults__[4], "seed": __new__.__defaults__[5], "replay": __new__.__defaults__[6]}  #909 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed', 'replay'))  #909 (line in Coconut source)

stdArgs = Args()  #925 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #928 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #931 (line in Coconut source)

    __slots__ = ()  #928 (line in Coconut source)
    if TYPE_CHECKING:  #928 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure], _coconut.typing.Type[NoExpectedFailure]], ...]]'  #928 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #928 (line in Coconut source)
    else:  #928 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure', 'NoExpectedFailure')  #928 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #928 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str'), ("numDiscarded", 'int'), ("tables", 'T.Dict[str, T.Dict[str, int]]')]), _coconut.union_variant):  #933 (line in Coconut source)
    __slots__ = ()  #933 (line in Coconut source)
    _coconut_is_data = True  #933 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output', 'numDiscarded', 'tables')  #933 (line in Coconut source)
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
        labels: T.Dict[str, int]  #933 (line in Coconut source)
        output: str  #933 (line in Coconut source)
        numDiscarded: int  #933 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #933 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #933 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #933 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #933 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #933 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #933 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output, numDiscarded, tables,) = _coconut.data_field_getters(5)  #933 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #933 (line in Coconut source)
    def __new__(cls,  #933 (line in Coconut source)
        numTests: int,  #934 (line in Coconut source)
        labels: T.Dict[str, int],  #935 (line in Coconut source)
        output: str,  #936 (line in Coconut source)
        numDiscarded: int=0,  #937 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={}):  #938 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, labels, output, numDiscarded, tables))  #933 (line in Coconut source)
    if not TYPE_CHECKING:  #933 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #933 (line in Coconut source)
        _field_defaults = {"numDiscarded": __new__.__defaults__[0], "tables": __new__.__defaults__[1]}  #933 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'labels', 'output', 'numDiscarded', 'tables'))  #933 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #941 (line in Coconut source)
    __slots__ = ()  #941 (line in Coconut source)
    _coconut_is_data = True  #941 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #941 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #941 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #941 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #941 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #941 (line in Coconut source)
    def __eq__(self, other):  #941 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #941 (line in Coconut source)
    def __hash__(self):  #941 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #941 (line in Coconut source)
    if not TYPE_CHECKING:  #941 (line in Coconut source)
        numTests: int  #941 (line in Coconut source)
        numDiscarded: int  #941 (line in Coconut source)
        output: str  #941 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #941 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #941 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #941 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #941 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #941 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #941 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #941 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numDiscarded', 'output'))  #941 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str'), ("usedSeed", 'int'), ("usedSize", 'int'), ("numDiscarded", 'int')]), _coconut.union_variant):  #943 (line in Coconut source)
    __slots__ = ()  #943 (line in Coconut source)
    _coconut_is_data = True  #943 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded')  #943 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #943 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #943 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #943 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #943 (line in Coconut source)
    def __eq__(self, other):  #943 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #943 (line in Coconut source)
    def __hash__(self):  #943 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #943 (line in Coconut source)
    if not TYPE_CHECKING:  #943 (line in Coconut source)
        numTests: int  #943 (line in Coconut source)
        numShrinks: int  #943 (line in Coconut source)
        failingTestCase: T.List[str]  #943 (line in Coconut source)
        reason: str  #943 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException]  #943 (line in Coconut source)
        output: str  #943 (line in Coconut source)
        usedSeed: int  #943 (line in Coconut source)
        usedSize: int  #943 (line in Coconut source)
        numDiscarded: int  #943 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #943 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #943 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #943 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #943 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #943 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded,) = _coconut.data_field_getters(9)  #943 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #943 (line in Coconut source)
    def __new__(cls,  #943 (line in Coconut source)
        numTests: int,  #944 (line in Coconut source)
        numShrinks: int,  #945 (line in Coconut source)
        failingTestCase: T.List[str],  #946 (line in Coconut source)
        reason: str,  #947 (line in Coconut source)
        theException: _coconut.typing.Optional[BaseException],  #948 (line in Coconut source)
        output: str,  #949 (line in Coconut source)
        usedSeed: int=0,  #950 (line in Coconut source)
        usedSize: int=0,  #951 (line in Coconut source)
        numDiscarded: int=0):  #952 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numTests, numShrinks, failingTestCase, reason, theException, output, usedSeed, usedSize, numDiscarded))  #943 (line in Coconut source)
    if not TYPE_CHECKING:  #943 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0], 7: __new__.__defaults__[1], 8: __new__.__defaults__[2]}  #943 (line in Coconut source)
        _field_defaults = {"usedSeed": __new__.__defaults__[0], "usedSize": __new__.__defaults__[1], "numDiscarded": __new__.__defaults__[2]}  #943 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output', 'usedSeed', 'usedSize', 'numDiscarded'))  #943 (line in Coconut source)

class NoExpectedFailure(_coconut_union_Result, _coconut.NamedTuple("NoExpectedFailure", [("numTests", 'int'), ("output", 'str')]), _coconut.union_variant):  #955 (line in Coconut source)
    __slots__ = ()  #955 (line in Coconut source)
    _coconut_is_data = True  #955 (line in Coconut source)
    __match_args__ = ('numTests', 'output')  #955 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #955 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #955 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #955 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #955 (line in Coconut source)
    def __eq__(self, other):  #955 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #955 (line in Coconut source)
    def __hash__(self):  #955 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #955 (line in Coconut source)
    if not TYPE_CHECKING:  #955 (line in Coconut source)
        numTests: int  #955 (line in Coconut source)
        output: str  #955 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #955 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #955 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #955 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #955 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #955 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, output,) = _coconut.data_field_getters(2)  #955 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #955 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numTests', 'output'))  #955 (line in Coconut source)


if TYPE_CHECKING:  #928 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = Success | GaveUp | Failure | NoExpectedFailure  #928 (line in Coconut source)
else:  #928 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure, NoExpectedFailure)  #928 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #928 (line in Coconut source)
    Result = _coconut_union_Result  #928 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #958 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #961 (line in Coconut source)
    return (_coconut.isinstance)(result, Success)  #962 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #958 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #965 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #965 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #969 (line in Coconut source)
    _coconut_where_steps_0 = (  #971 (line in Coconut source)
        (list)(  #975 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()), iterate(_first_failing_child, rose))), _coconut.slice(None,  #972 (line in Coconut source)
            max_shrinks + 1))))  #973 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #970 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #969 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #979 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #979 (line in Coconut source)


def _percent(k: int, n: int) -> str:  #983 (line in Coconut source)
    return f"{100 * k / max(n, 1):.4g}%"  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #983 (line in Coconut source)


def _by_frequency(counts: T.Mapping[str, int]) -> T.List[(_coconut.typing.Tuple[str, int])]:  #986 (line in Coconut source)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_frequency)  #986 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #990 (line in Coconut source)
    return "".join(  #991 (line in Coconut source)
        ["\n" + str(round(100 * k / passed)) + "% " + name  #992 (line in Coconut source)
        for name, k in _by_frequency(labels)])  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #990 (line in Coconut source)


def _table_lines(tables: T.Mapping[str, T.Mapping[str, int]]) -> str:  #997 (line in Coconut source)
    return "".join(  #998 (line in Coconut source)
        [f"\n\n{name} ({total} in total):" + "".join(  #999 (line in Coconut source)
            [f"\n{_percent(k, total)} {value}" for value, k in _by_frequency(counts)])  #1000 (line in Coconut source)
        for name, counts in tables.items()  #1002 (line in Coconut source)
        for total in [sum(counts.values()),]])  #1003 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_lines)  #997 (line in Coconut source)


class _Run(_coconut.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("tables", 'T.Dict[str, T.Dict[str, int]]'), ("options", 'T.Dict[str, T.Any]'), ("result", '_coconut.typing.Optional[Result]')])):  #1007 (line in Coconut source)
    """The state of quickCheck's loop: options holds the Args, updated with those that the tests set."""  #1015 (line in Coconut source)

    __slots__ = ()  #1007 (line in Coconut source)
    _coconut_is_data = True  #1007 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'tables', 'options', 'result')  #1007 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1007 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1007 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1007 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1007 (line in Coconut source)
    def __eq__(self, other):  #1007 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1007 (line in Coconut source)
    def __hash__(self):  #1007 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1007 (line in Coconut source)
    if not TYPE_CHECKING:  #1007 (line in Coconut source)
        passed: int  #1007 (line in Coconut source)
        discarded: int  #1007 (line in Coconut source)
        labels: T.Dict[str, int]  #1007 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]  #1007 (line in Coconut source)
        options: T.Dict[str, T.Any]  #1007 (line in Coconut source)
        result: _coconut.typing.Optional[Result]  #1007 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1007 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1007 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1007 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1007 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1007 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, tables, options, result,) = _coconut.data_field_getters(6)  #1007 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1007 (line in Coconut source)
    def __new__(cls,  #1007 (line in Coconut source)
        passed: int=0,  #1008 (line in Coconut source)
        discarded: int=0,  #1009 (line in Coconut source)
        labels: T.Dict[str, int]={},  #1010 (line in Coconut source)
        tables: T.Dict[str, T.Dict[str, int]]={},  #1011 (line in Coconut source)
        options: T.Dict[str, T.Any]={},  #1012 (line in Coconut source)
        result: _coconut.typing.Optional[Result]=None):  #1013 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, tables, options, result))  #1007 (line in Coconut source)
    if not TYPE_CHECKING:  #1007 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #1007 (line in Coconut source)
        _field_defaults = {"passed": __new__.__defaults__[0], "discarded": __new__.__defaults__[1], "labels": __new__.__defaults__[2], "tables": __new__.__defaults__[3], "options": __new__.__defaults__[4], "result": __new__.__defaults__[5]}  #1007 (line in Coconut source)

    @_coconut_tco  #1017 (line in Coconut source)
    def finish(self, result: Result) -> _Run:  #1017 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(result=result)  #1017 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'discarded', 'labels', 'tables', 'options', 'result'))  #1017 (line in Coconut source)

def _tally(counts: T.Dict[str, int], names: _coconut.typing.Iterable[str]) -> T.Dict[str, int]:  #1020 (line in Coconut source)
    return reduce(lambda acc, name: acc | {name: acc.get(name, 0) + 1}, names, counts)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tally)  #1020 (line in Coconut source)


def _failure(run: _Run, rose: _Rose, seed: int, size: int) -> Result:  #1024 (line in Coconut source)
    _coconut_where_tests_0 = run.passed + 1  #1028 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, run.options["maxShrinks"])  #1029 (line in Coconut source)
    _coconut_where_failed_0 = ident(  #1030 (line in Coconut source)
        _coconut_where_final_0.outcome, side_effect=lambda o: [unIO(action) for action in o.on_failure])  #1031 (line in Coconut source)
    _coconut_where_shown_0 = _shown_args(_coconut_where_failed_0)  #1033 (line in Coconut source)
    _coconut_where_reason_0 = ((  #1034 (line in Coconut source)
        "Falsified"  #1035 (line in Coconut source)
        if _coconut_where_failed_0.error is None  #1036 (line in Coconut source)
        else "Exception thrown: " + repr(_coconut_where_failed_0.error)) if  #1037 (line in Coconut source)
        (__coconut_none_coalesce_2__ := _coconut_where_failed_0.reason) is None else __coconut_none_coalesce_2__)  #1034 (line in Coconut source)
    _coconut_where_output_0 = (  #1039 (line in Coconut source)
        "*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(_coconut_where_tests_0, "test")  #1040 (line in Coconut source)
        + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):"  #1041 (line in Coconut source)
        + "".join(["\n" + line for line in _coconut_where_shown_0 + list(_coconut_where_failed_0.messages)]))  #1042 (line in Coconut source)


    # Coverage (cover, coverTable, and checkCoverage):


    return Failure(  #1025 (line in Coconut source)
        _coconut_where_tests_0, _coconut_where_shrinks_0, _coconut_where_shown_0, _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0, seed, size, run.discarded)  #1026 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #1024 (line in Coconut source)


class Confidence(_coconut.NamedTuple("Confidence", [("certainty", 'int'), ("tolerance", 'float')])):  #1049 (line in Coconut source)
    """
    data Confidence = Confidence {certainty :: Integer, tolerance :: Double}
    -- checkCoverage is wrong at most once in certainty tries, and is happy
    --  with tolerance times the percentage asked for
    """  #1054 (line in Coconut source)


    __slots__ = ()  #1049 (line in Coconut source)
    _coconut_is_data = True  #1049 (line in Coconut source)
    __match_args__ = ('certainty', 'tolerance')  #1049 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1049 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1049 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1049 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1049 (line in Coconut source)
    def __eq__(self, other):  #1049 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1049 (line in Coconut source)
    def __hash__(self):  #1049 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1049 (line in Coconut source)
    if not TYPE_CHECKING:  #1049 (line in Coconut source)
        certainty: int  #1049 (line in Coconut source)
        tolerance: float  #1049 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1049 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1049 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1049 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1049 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1049 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (certainty, tolerance,) = _coconut.data_field_getters(2)  #1049 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1049 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('certainty', 'tolerance'))  #1049 (line in Coconut source)

stdConfidence = Confidence(10**9, 0.9)  #1057 (line in Coconut source)


class _Coverage(_coconut.NamedTuple("_Coverage", [("what", 'str'), ("count", 'int'), ("total", 'int'), ("wanted", 'float')])):  #1060 (line in Coconut source)
    """How many of the total cases were in a class, and what percentage should have been."""  #1061 (line in Coconut source)

    __slots__ = ()  #1060 (line in Coconut source)
    _coconut_is_data = True  #1060 (line in Coconut source)
    __match_args__ = ('what', 'count', 'total', 'wanted')  #1060 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1060 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1060 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1060 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1060 (line in Coconut source)
    def __eq__(self, other):  #1060 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1060 (line in Coconut source)
    def __hash__(self):  #1060 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1060 (line in Coconut source)
    if not TYPE_CHECKING:  #1060 (line in Coconut source)
        what: str  #1060 (line in Coconut source)
        count: int  #1060 (line in Coconut source)
        total: int  #1060 (line in Coconut source)
        wanted: float  #1060 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1060 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1060 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1060 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1060 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1060 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (what, count, total, wanted,) = _coconut.data_field_getters(4)  #1060 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1060 (line in Coconut source)

    def bound(self, p: float) -> float:  #1063 (line in Coconut source)
        """The proportion that we can say this is above (or, for p > 0.5, below) with error probability p."""  #1064 (line in Coconut source)
        _coconut_where_n_1 = max(self.total, 1)  #1068 (line in Coconut source)
        _coconut_where_k_0 = self.count / _coconut_where_n_1  #1069 (line in Coconut source)
        _coconut_where_z_0 = _statistics.NormalDist().inv_cdf(p)  #1070 (line in Coconut source)

        return (_coconut_where_k_0 + _coconut_where_z_0**2 / (2 * _coconut_where_n_1) + _coconut_where_z_0 * (_coconut_where_k_0 * (1 - _coconut_where_k_0) / _coconut_where_n_1 + _coconut_where_z_0**2 / (4 * _coconut_where_n_1**2))**0.5) / (  #1065 (line in Coconut source)
            1 + _coconut_where_z_0**2 / _coconut_where_n_1)  #1066 (line in Coconut source)


    def warning(  #1072 (line in Coconut source)
        self  #1073 (line in Coconut source)
        ) -> str:  #1074 (line in Coconut source)
        return f"Only {_percent(self.count, self.total)} {self.what}, but expected {self.wanted:.4g}%"  #1074 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('what', 'count', 'total', 'wanted'))  #1072 (line in Coconut source)

def _coverage(run: _Run) -> T.List[_Coverage]:  #1077 (line in Coconut source)
    return [  #1078 (line in Coconut source)
        _Coverage(value, run.labels.get(value, 0), run.passed, wanted) if table is None  #1079 (line in Coconut source)
        else _Coverage(value, counts.get(value, 0), sum(counts.values()), wanted)  #1080 (line in Coconut source)
        for (table, value), wanted in run.options.get("cover", {}).items()  #1081 (line in Coconut source)
        for counts in [run.tables.get(table, {}),]]  #1082 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coverage)  #1077 (line in Coconut source)


def _not_covered(run: _Run) -> str:  #1086 (line in Coconut source)
    """What checkCoverage is sure isn't covered often enough."""  #1087 (line in Coconut source)
    return "".join(  #1088 (line in Coconut source)
        ["\n" + c.warning()  #1089 (line in Coconut source)
        for c in _coverage(run)  #1090 (line in Coconut source)
        if c.bound(1 - 0.5 / run.options["checkCoverage"].certainty) < c.wanted / 100])  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_covered)  #1086 (line in Coconut source)


@_coconut_tco  #1095 (line in Coconut source)
def _surely_covered(run: _Run) -> bool:  #1095 (line in Coconut source)
    _coconut_where_confidence_0 = run.options["checkCoverage"]  #1099 (line in Coconut source)


    return _coconut_tail_call_of(_builtins.all)(  #1095 (line in Coconut source)
        (c.bound(0.5 / _coconut_where_confidence_0.certainty) >= _coconut_where_confidence_0.tolerance * c.wanted / 100  #1096 (line in Coconut source)
        for c in _coverage(run)))  #1097 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_surely_covered)  #1095 (line in Coconut source)


def _passed(run: _Run) -> Result:  #1102 (line in Coconut source)
    """The result of a run that has passed enough tests."""  #1103 (line in Coconut source)
    _coconut_where_warnings_0 = "".join(  #1113 (line in Coconut source)
        ["\n" + c.warning()  #1114 (line in Coconut source)
        for c in _coverage(run)  #1115 (line in Coconut source)
        if c.count < c.total * c.wanted / 100])  #1116 (line in Coconut source)


    return Success(  #1104 (line in Coconut source)
        run.passed,  #1105 (line in Coconut source)
        dict(run.labels),  #1106 (line in Coconut source)
        "+++ OK, passed " + _plural(run.passed, "test") + (  #1107 (line in Coconut source)
            "." if not run.labels else ":" + _label_lines(run.labels, run.passed)  #1108 (line in Coconut source)
        ) + _table_lines(run.tables) + _coconut_where_warnings_0,  #1109 (line in Coconut source)
        run.discarded,  #1110 (line in Coconut source)
        run.tables)  #1111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passed)  #1102 (line in Coconut source)


if TYPE_CHECKING:  #1120 (line in Coconut source)
    @_coconut_tco  #1120 (line in Coconut source)
    def _enough_passed(run: _Run) -> _Run:  #1120 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1120 (line in Coconut source)

        if not run.options.get("expect", True):  #1123 (line in Coconut source)
            return run.finish(  #1123 (line in Coconut source)
                NoExpectedFailure(  #1124 (line in Coconut source)
                    run.passed,  #1125 (line in Coconut source)
                    f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1126 (line in Coconut source)
        if "checkCoverage" not in run.options:  #1129 (line in Coconut source)
            return run.finish(_passed(run))  #1129 (line in Coconut source)
        if _not_covered(run):  #1130 (line in Coconut source)
            return run.finish(  #1130 (line in Coconut source)
                Failure(  #1131 (line in Coconut source)
                    run.passed,  #1132 (line in Coconut source)
                    0, [],  #1133 (line in Coconut source)
                    "Insufficient coverage",  #1135 (line in Coconut source)
                    None,  #1136 (line in Coconut source)
                    f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1137 (line in Coconut source)
                        run)))  #1138 (line in Coconut source)
        _coconut_case_run_0 = _coconut_sentinel  #1142 (line in Coconut source)
        if _surely_covered(_coconut_case_run_0):  #1142 (line in Coconut source)
            return _coconut_case_run_0.finish(_passed(_coconut_case_run_0))  #1142 (line in Coconut source)
        # until it's sure either way, keep doubling the number of tests
        _coconut_case_run_1 = _coconut_sentinel  #1144 (line in Coconut source)
        return _coconut_case_run_1._replace(options=_coconut_case_run_1.options | {"maxSuccess": 2 * _coconut_case_run_1.passed})  #1144 (line in Coconut source)


else:  #1120 (line in Coconut source)
    @_coconut_tco  #1120 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": '_Run', "return": '_Run'})  #1120 (line in Coconut source)
    def _enough_passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1120 (line in Coconut source)
        """What to do once maxSuccess tests have passed."""  #1120 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1120 (line in Coconut source)
        if not _coconut_match_check_5:  #1123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1123 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1123 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_45  #1123 (line in Coconut source)
                if not _coconut_match_kwargs:  #1123 (line in Coconut source)
                    _coconut_match_check_5 = True  #1123 (line in Coconut source)
            if _coconut_match_check_5:  #1123 (line in Coconut source)
                run = _coconut_match_set_name_run  #1123 (line in Coconut source)
                if not run.options.get("expect", True):  #1123 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1123 (line in Coconut source)
                        NoExpectedFailure(  #1124 (line in Coconut source)
                            run.passed,  #1125 (line in Coconut source)
                            f"*** Failed! Passed {_plural(run.passed, 'test')} (expected failure)."))  #1126 (line in Coconut source)
                else:  #1123 (line in Coconut source)
                    _coconut_match_check_5 = False  #1123 (line in Coconut source)

        if not _coconut_match_check_5:  #1129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1129 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1129 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_46  #1129 (line in Coconut source)
                if not _coconut_match_kwargs:  #1129 (line in Coconut source)
                    _coconut_match_check_5 = True  #1129 (line in Coconut source)
            if _coconut_match_check_5:  #1129 (line in Coconut source)
                run = _coconut_match_set_name_run  #1129 (line in Coconut source)
                if "checkCoverage" not in run.options:  #1129 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1129 (line in Coconut source)
                else:  #1129 (line in Coconut source)
                    _coconut_match_check_5 = False  #1129 (line in Coconut source)

        if not _coconut_match_check_5:  #1130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1130 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1130 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_47  #1130 (line in Coconut source)
                if not _coconut_match_kwargs:  #1130 (line in Coconut source)
                    _coconut_match_check_5 = True  #1130 (line in Coconut source)
            if _coconut_match_check_5:  #1130 (line in Coconut source)
                run = _coconut_match_set_name_run  #1130 (line in Coconut source)
                if _not_covered(run):  #1130 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1130 (line in Coconut source)
                        Failure(  #1131 (line in Coconut source)
                            run.passed,  #1132 (line in Coconut source)
                            0, [],  #1133 (line in Coconut source)
                            "Insufficient coverage",  #1135 (line in Coconut source)
                            None,  #1136 (line in Coconut source)
                            f"*** Failed! Insufficient coverage (after {_plural(run.passed, 'test')}):" + _not_covered(  #1137 (line in Coconut source)
                                run)))  #1138 (line in Coconut source)
                else:  #1130 (line in Coconut source)
                    _coconut_match_check_5 = False  #1130 (line in Coconut source)

        if not _coconut_match_check_5:  #1142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1142 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1142 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_48  #1142 (line in Coconut source)
                if not _coconut_match_kwargs:  #1142 (line in Coconut source)
                    _coconut_match_check_5 = True  #1142 (line in Coconut source)
            if _coconut_match_check_5:  #1142 (line in Coconut source)
                run = _coconut_match_set_name_run  #1142 (line in Coconut source)
                if _surely_covered(run):  #1142 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(_passed(run))  #1142 (line in Coconut source)

                else:  #1142 (line in Coconut source)
                    _coconut_match_check_5 = False  #1142 (line in Coconut source)

        if not _coconut_match_check_5:  #1144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #1144 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #1144 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_49  #1144 (line in Coconut source)
                if not _coconut_match_kwargs:  #1144 (line in Coconut source)
                    _coconut_match_check_5 = True  #1144 (line in Coconut source)
            if _coconut_match_check_5:  #1144 (line in Coconut source)
                run = _coconut_match_set_name_run  #1144 (line in Coconut source)

                return _coconut_tail_call_of(run._replace)(options=run.options | {"maxSuccess": 2 * run.passed})  #1144 (line in Coconut source)



        if _coconut_match_check_5 is False:  #1120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enough_passed', _coconut_match_args, _coconut_match_kwargs)  #1120 (line in Coconut source)




if TYPE_CHECKING:  #1147 (line in Coconut source)
    @_coconut_tco  #1147 (line in Coconut source)
    def _test_once(rng: _random.Random, p: Property, run: _Run) -> _Run:  #1147 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1147 (line in Coconut source)

        if run.passed >= run.options["maxSuccess"]:  #1150 (line in Coconut source)
            return _enough_passed(run)  #1150 (line in Coconut source)
        if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1155 (line in Coconut source)
            return run.finish(  #1156 (line in Coconut source)
                GaveUp(  #1157 (line in Coconut source)
                    run.passed,  #1158 (line in Coconut source)
                    run.discarded,  #1159 (line in Coconut source)
                    "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1160 (line in Coconut source)
                        run.discarded  #1161 (line in Coconut source)
                    ) + " discarded tests."))  #1162 (line in Coconut source)
        max_size = run.options["maxSize"]  #1166 (line in Coconut source)
        size = min(  #1167 (line in Coconut source)
            max_size,  #1168 (line in Coconut source)
            (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1169 (line in Coconut source)
        first = run.passed == run.discarded == 0  #1171 (line in Coconut source)
        used_seed, used_size = (  #1172 (line in Coconut source)
            run.options["replay"]  #1173 (line in Coconut source)
            if first and run.options["replay"]  #1174 (line in Coconut source)
            else (rng.getrandbits(64), size))  #1175 (line in Coconut source)
        rose = p.rose(used_size, _random.Random(used_seed))  #1177 (line in Coconut source)
        return _after_test(  #1178 (line in Coconut source)
            rose,  #1179 (line in Coconut source)
            used_seed,  #1180 (line in Coconut source)
            used_size,  #1181 (line in Coconut source)
            run._replace(options=run.options | rose.outcome.options))  #1182 (line in Coconut source)


else:  #1147 (line in Coconut source)
    @_coconut_tco  #1147 (line in Coconut source)
    @_coconut_match_params('0 rng, p, run', {"rng": '_random.Random', "p": 'Property', "run": '_Run', "return": '_Run'})  #1147 (line in Coconut source)
    def _test_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1147 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #1147 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #1147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1147 (line in Coconut source)
        if not _coconut_match_check_6:  #1150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1150 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1150 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_50  #1150 (line in Coconut source)
                if not _coconut_match_kwargs:  #1150 (line in Coconut source)
                    _coconut_match_check_6 = True  #1150 (line in Coconut source)
            if _coconut_match_check_6:  #1150 (line in Coconut source)
                run = _coconut_match_set_name_run  #1150 (line in Coconut source)
                if run.passed >= run.options["maxSuccess"]:  #1150 (line in Coconut source)

                    return _coconut_tail_call_of(_enough_passed)(run)  #1150 (line in Coconut source)
                else:  #1150 (line in Coconut source)
                    _coconut_match_check_6 = False  #1150 (line in Coconut source)

        if not _coconut_match_check_6:  #1151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1151 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1151 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_51  #1151 (line in Coconut source)
                if not _coconut_match_kwargs:  #1151 (line in Coconut source)
                    _coconut_match_check_6 = True  #1151 (line in Coconut source)
            if _coconut_match_check_6:  #1151 (line in Coconut source)
                run = _coconut_match_set_name_run  #1151 (line in Coconut source)
                if run.discarded >= run.options["maxDiscardRatio"] * run.options["maxSuccess"]:  #1155 (line in Coconut source)

                    return _coconut_tail_call_of(run.finish)(  #1156 (line in Coconut source)
                        GaveUp(  #1157 (line in Coconut source)
                            run.passed,  #1158 (line in Coconut source)
                            run.discarded,  #1159 (line in Coconut source)
                            "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(  #1160 (line in Coconut source)
                                run.discarded  #1161 (line in Coconut source)
                            ) + " discarded tests."))  #1162 (line in Coconut source)
                else:  #1155 (line in Coconut source)
                    _coconut_match_check_6 = False  #1151 (line in Coconut source)

        if not _coconut_match_check_6:  #1165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("run" in _coconut_match_kwargs)):  #1165 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rng")  #1165 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #1165 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("run")  #1165 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_52  #1165 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_53  #1165 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_54  #1165 (line in Coconut source)
                if not _coconut_match_kwargs:  #1165 (line in Coconut source)
                    _coconut_match_check_6 = True  #1165 (line in Coconut source)
            if _coconut_match_check_6:  #1165 (line in Coconut source)
                rng = _coconut_match_set_name_rng  #1165 (line in Coconut source)
                p = _coconut_match_set_name_p  #1165 (line in Coconut source)
                run = _coconut_match_set_name_run  #1165 (line in Coconut source)

                max_size = run.options["maxSize"]  #1166 (line in Coconut source)
                size = min(  #1167 (line in Coconut source)
                    max_size,  #1168 (line in Coconut source)
                    (run.passed * max_size) // run.options["maxSuccess"] + run.discarded // 10)  #1169 (line in Coconut source)
                first = run.passed == run.discarded == 0  #1171 (line in Coconut source)
                used_seed, used_size = (  #1172 (line in Coconut source)
                    run.options["replay"]  #1173 (line in Coconut source)
                    if first and run.options["replay"]  #1174 (line in Coconut source)
                    else (rng.getrandbits(64), size))  #1175 (line in Coconut source)
                rose = p.rose(used_size, _random.Random(used_seed))  #1177 (line in Coconut source)
                return _coconut_tail_call_of(_after_test)(  #1178 (line in Coconut source)
                    rose,  #1179 (line in Coconut source)
                    used_seed,  #1180 (line in Coconut source)
                    used_size,  #1181 (line in Coconut source)
                    run._replace(options=run.options | rose.outcome.options))  #1182 (line in Coconut source)



        if _coconut_match_check_6 is False:  #1147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once', _coconut_match_args, _coconut_match_kwargs)  #1147 (line in Coconut source)




@_coconut_tco  #1186 (line in Coconut source)
def _after_test(rose: _Rose, seed: int, size: int, run: _Run) -> _Run:  #1186 (line in Coconut source)
    outcome = rose.outcome  #1187 (line in Coconut source)
    if run.options.get("verbose"):  #1188 (line in Coconut source)
        shown = {None: "Skipped (precondition false)", True: "Passed", False: "Failed"}[  #1189 (line in Coconut source)
            outcome.ok]  #1190 (line in Coconut source)
        write_report(  #1192 (line in Coconut source)
            shown + ":" + "".join(["\n" + line for line in _shown_args(outcome)]) + "\n\n")  #1193 (line in Coconut source)
    _coconut_case_match_to_1 = outcome.ok  #1195 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #1196 (line in Coconut source)
    if TYPE_CHECKING:  #1196 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #1196 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #1196 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1196 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #1196 (line in Coconut source)
        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #1196 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1197 (line in Coconut source)
        if TYPE_CHECKING:  #1197 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1197 (line in Coconut source)
        if _coconut_case_match_to_1 is True:  #1197 (line in Coconut source)
            _coconut_case_match_check_1 = True  #1197 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #1197 (line in Coconut source)
            return _coconut_tail_call_of(run._replace)(  #1197 (line in Coconut source)
                passed=run.passed + 1,  #1198 (line in Coconut source)
                labels=_tally(run.labels, outcome.labels),  #1199 (line in Coconut source)
                tables=reduce(  #1200 (line in Coconut source)
                    lambda tables, table: tables | {  #1201 (line in Coconut source)
                        table[0]: _tally(tables.get(table[0], {}), table[1])},  #1202 (line in Coconut source)
                    outcome.tables,  #1204 (line in Coconut source)
                    run.tables))  #1205 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #1208 (line in Coconut source)
        if TYPE_CHECKING:  #1208 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #1208 (line in Coconut source)
        _coconut_case_match_check_1 = True  #1208 (line in Coconut source)
        if _coconut_case_match_check_1 and not (not run.options.get("expect", True)):  #1208 (line in Coconut source)
            _coconut_case_match_check_1 = False  #1208 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #1208 (line in Coconut source)
            if TYPE_CHECKING:  #1208 (line in Coconut source)
                assert not run.options.get("expect", True)  #1208 (line in Coconut source)
            return _coconut_tail_call_of(run.finish)(  #1208 (line in Coconut source)
                Success(  #1209 (line in Coconut source)
                    run.passed + 1, {},  #1210 (line in Coconut source)
                    f"+++ OK, failed as expected (after {_plural(run.passed + 1, 'test')}).",  #1212 (line in Coconut source)
                    run.discarded))  #1213 (line in Coconut source)
    return _coconut_tail_call_of(run.finish)(_failure(run, rose, seed, size))  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_test)  #1186 (line in Coconut source)


def _check(args: Args, prop: T.Any) -> Result:  #1219 (line in Coconut source)
    return ((T.cast)(Result,  #1227 (line in Coconut source)
        (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None,  #1224 (line in Coconut source)
        iterate(  #1220 (line in Coconut source)
            _coconut_partial(_test_once, _random.Random(args.seed), property(prop)),  #1221 (line in Coconut source)
            _Run(options=args._asdict())))), (0)))  #1222 (line in Coconut source)
        .result))  #1226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #1219 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #1231 (line in Coconut source)
    return ident(  #1232 (line in Coconut source)
        result,  #1233 (line in Coconut source)
        side_effect=lambda _: write_report(result.output + "\n") if args.chatty else None)  #1234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #1231 (line in Coconut source)


@_coconut_tco  #1238 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #1238 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #1241 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #1242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #1238 (line in Coconut source)


@_coconut_tco  #1245 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO[Result]:  #1245 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #1248 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #1249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #1245 (line in Coconut source)


@_coconut_tco  #1252 (line in Coconut source)
def quickCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #1252 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #1255 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), quickCheckWithResult(args, prop))  #1256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #1252 (line in Coconut source)


@_coconut_tco  #1259 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO[Unit]:  #1259 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #1264 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #1259 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> (_coconut.typing.Tuple[()]):  #1268 (line in Coconut source)
    result = _check(args, prop)  #1269 (line in Coconut source)
    if not isSuccess(result):  #1270 (line in Coconut source)
        raise AssertionError(result.output)  #1271 (line in Coconut source)
    return ()  #1272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #1268 (line in Coconut source)


@_coconut_tco  #1275 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1275 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #1280 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #1281 (line in Coconut source)


# More generators:


#: chooseInt :: (Int, Int) -> Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #1275 (line in Coconut source)


chooseInt = choose  #1288 (line in Coconut source)
chooseInteger = choose  #1289 (line in Coconut source)
chooseBoundedIntegral = choose  #1290 (line in Coconut source)


@_coconut_tco  #1293 (line in Coconut source)
def chooseEnum(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen[T.Any]:  #1293 (line in Coconut source)
    """
    chooseEnum :: Enum a => (a, a) -> Gen a
    """  #1296 (line in Coconut source)
    from prelude.base.enum import enumFromTo  #1297 (line in Coconut source)
    return _coconut_tail_call_of(elements)(list(enumFromTo(*bounds)))  #1298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseEnum)  #1293 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1301 (line in Coconut source)

@_coconut_tco  #1305 (line in Coconut source)
def chooseAny(tp: TypeForm[_coconut_typevar_A_24]) -> Gen[_coconut_typevar_A_24]:  #1301 (line in Coconut source)
    """
    chooseAny :: Random a => Gen a
    -- from System.Random's random, so (unlike arbitrary) whatever the size
    """  #1305 (line in Coconut source)
    from prelude.System.Random import random  #1306 (line in Coconut source)
    return _coconut_tail_call_of(_from_generator)(_coconut_partial(random, tp))  #1307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chooseAny)  #1301 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1310 (line in Coconut source)

def growingElements(xs: _coconut.typing.Sequence[_coconut_typevar_A_25]) -> Gen[_coconut_typevar_A_25]:  #1310 (line in Coconut source)
    """
    growingElements :: [a] -> Gen a
    -- an element from the start of xs, of which more is used as the size
    --  grows
    """  #1315 (line in Coconut source)
    return Gen(lambda n, r: r.choice(xs[:max(1, min(len(xs), 1 + len(xs) * n // 100))]))  #1316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(growingElements)  #1310 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1319 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1319 (line in Coconut source)

@_coconut_tco  #1323 (line in Coconut source)
def suchThatMap(g: Gen[_coconut_typevar_A_26], func: _coconut.typing.Callable[[_coconut_typevar_A_26], Maybe[_coconut_typevar_B_1]]) -> Gen[_coconut_typevar_B_1]:  #1319 (line in Coconut source)
    """
    suchThatMap :: Gen a -> (a -> Maybe b) -> Gen b
    -- retries until func gives a Just
    """  #1323 (line in Coconut source)
    def _coconut_lambda_0(m: Maybe[_coconut_typevar_B_1]):  #1324 (line in Coconut source)
        return bool(m)  #1324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #1324 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(  #1324 (line in Coconut source)
        lambda m: T.cast(T.Any, m).x,  #1325 (line in Coconut source)
        suchThat((fmap)(func, g), (_coconut_lambda_0)))  #1324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMap)  #1319 (line in Coconut source)


def _apply_arbitrary(func: _coconut.typing.Callable[..., T.Any], *tps: T.Any) -> Gen[T.Any]:  #1329 (line in Coconut source)
    return Gen(lambda n, r: func(*(arbitrary(tp).run(n, r) for tp in tps)))  #1330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_arbitrary)  #1329 (line in Coconut source)


@_coconut_tco  #1333 (line in Coconut source)
def applyArbitrary2(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: T.Any, b: T.Any) -> Gen[T.Any]:  #1333 (line in Coconut source)
    """
    applyArbitrary2 :: (Arbitrary a, Arbitrary b) => (a -> b -> r) -> Gen r
    -- func of arbitrary arguments of the types given
    """  #1337 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b)  #1338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary2)  #1333 (line in Coconut source)


@_coconut_tco  #1341 (line in Coconut source)
def applyArbitrary3(  #1341 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #1342 (line in Coconut source)
    a: T.Any,  #1343 (line in Coconut source)
    b: T.Any,  #1344 (line in Coconut source)
    c: T.Any  #1345 (line in Coconut source)
    ) -> Gen[T.Any]:  #1346 (line in Coconut source)
    """
    applyArbitrary3 :: (Arbitrary a, Arbitrary b, Arbitrary c) => (a -> b -> c -> r) -> Gen r
    """  #1349 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c)  #1350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary3)  #1341 (line in Coconut source)


@_coconut_tco  #1353 (line in Coconut source)
def applyArbitrary4(  #1353 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #1354 (line in Coconut source)
    a: T.Any,  #1355 (line in Coconut source)
    b: T.Any,  #1356 (line in Coconut source)
    c: T.Any,  #1357 (line in Coconut source)
    d: T.Any  #1358 (line in Coconut source)
    ) -> Gen[T.Any]:  #1359 (line in Coconut source)
    """
    applyArbitrary4 :: (Arbitrary a, Arbitrary b, Arbitrary c, Arbitrary d) => (a -> b -> c -> d -> r) -> Gen r
    """  #1362 (line in Coconut source)
    return _coconut_tail_call_of(_apply_arbitrary)(func, a, b, c, d)  #1363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyArbitrary4)  #1353 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1366 (line in Coconut source)

def infiniteListOf(g: Gen[_coconut_typevar_A_27]) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_27]]:  #1366 (line in Coconut source)
    """
    infiniteListOf :: Gen a -> Gen [a]
    -- a lazy, infinite list
    """  #1370 (line in Coconut source)
    return Gen(lambda n, r: _infinite_list(g, n, r.getrandbits(64)))  #1371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteListOf)  #1366 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1374 (line in Coconut source)

def _infinite_list(g: Gen[_coconut_typevar_A_28], n: int, seed: int) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #1374 (line in Coconut source)
    _coconut_where_rng_0 = _random.Random(seed)  #1376 (line in Coconut source)


    return reiterable((g.run(n, _coconut_where_rng_0) for _ in count()))  #1375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infinite_list)  #1374 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1379 (line in Coconut source)

@_coconut_tco  #1382 (line in Coconut source)
def infiniteList(tp: TypeForm[_coconut_typevar_A_29]=int) -> Gen[_coconut.typing.Iterable[_coconut_typevar_A_29]]:  #1379 (line in Coconut source)
    """
    infiniteList :: Arbitrary a => Gen [a]
    """  #1382 (line in Coconut source)
    return _coconut_tail_call_of(infiniteListOf)(arbitrary(tp))  #1383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infiniteList)  #1379 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1386 (line in Coconut source)

@_coconut_tco  #1389 (line in Coconut source)
def orderedList(tp: TypeForm[_coconut_typevar_A_30]=int) -> Gen[T.List[_coconut_typevar_A_30]]:  #1386 (line in Coconut source)
    """
    orderedList :: (Ord a, Arbitrary a) => Gen [a]
    """  #1389 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sorted, listOf(arbitrary(tp)))  #1390 (line in Coconut source)


#: arbitrarySizedIntegral :: Integral a => Gen a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedList)  #1386 (line in Coconut source)


arbitrarySizedIntegral: Gen[int] = Gen(lambda n, r: r.randint(-n, n))  #1394 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1394 (line in Coconut source)

#: arbitrarySizedNatural :: Integral a => Gen a
arbitrarySizedNatural: Gen[int] = Gen(lambda n, r: r.randint(0, n))  #1397 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1397 (line in Coconut source)

#: arbitrarySizedFractional :: Fractional a => Gen a
arbitrarySizedFractional: Gen[float] = Gen(lambda n, r: r.uniform(-n, n))  #1400 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1400 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #1403 (line in Coconut source)

@_coconut_tco  #1406 (line in Coconut source)
def arbitraryBoundedEnum(tp: TypeForm[_coconut_typevar_A_31]) -> Gen[_coconut_typevar_A_31]:  #1403 (line in Coconut source)
    """
    arbitraryBoundedEnum :: (Bounded a, Enum a) => Gen a
    """  #1406 (line in Coconut source)
    return _coconut_tail_call_of(chooseEnum)((minBound(tp), maxBound(tp)))  #1407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedEnum)  #1403 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", bound='int', infer_variance=True)  #1410 (line in Coconut source)

@_coconut_tco  #1414 (line in Coconut source)
def arbitraryBoundedIntegral(tp: type[_coconut_typevar_A_32]) -> Gen[_coconut_typevar_A_32]:  #1410 (line in Coconut source)
    """
    arbitraryBoundedIntegral :: (Bounded a, Integral a) => Gen a
    -- e.g. for the types of Data.Int and Data.Word
    """  #1414 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tp, choose((int(minBound(tp)), int(maxBound(tp)))))  #1415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryBoundedIntegral)  #1410 (line in Coconut source)


def _is_surrogate(c: str) -> bool:  #1418 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #1418 (line in Coconut source)


#: arbitraryUnicodeChar :: Gen Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_surrogate)  #1418 (line in Coconut source)


arbitraryUnicodeChar: Gen[str] = suchThat(  #1422 (line in Coconut source)
    (fmap)(chr, choose((0, 0x10FFFF))), _coconut_base_compose(_is_surrogate, ((_coconut.operator.not_), 0, False)))  #1423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1422 (line in Coconut source)

#: arbitraryASCIIChar :: Gen Char
arbitraryASCIIChar: Gen[str] = (fmap)(chr, choose((0, 127)))  #1427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1427 (line in Coconut source)

#: arbitraryPrintableChar :: Gen Char
arbitraryPrintableChar: Gen[str] = suchThat(arbitraryUnicodeChar, str.isprintable)  #1430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1430 (line in Coconut source)


# More shrinking:

#: genericShrink :: (Generic a, RecursivelyShrink (Rep a), GSubterms (Rep a) a) => a -> [a]
genericShrink = shrink  #1436 (line in Coconut source)


def shrinkNothing(_: T.Any) -> T.List[T.Any]:  #1439 (line in Coconut source)
    """
    shrinkNothing :: a -> [a]
    """  #1442 (line in Coconut source)
    return []  #1443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkNothing)  #1439 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1446 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1446 (line in Coconut source)

@_coconut_tco  #1450 (line in Coconut source)
def shrinkMapBy(to: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut_typevar_B_2], back: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_33], shrinker: _coconut.typing.Callable[[_coconut_typevar_A_33], _coconut.typing.Iterable[_coconut_typevar_A_33]], x: _coconut_typevar_B_2) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #1446 (line in Coconut source)
    """
    shrinkMapBy :: (a -> b) -> (b -> a) -> (a -> [a]) -> b -> [b]
    -- shrinks x as the value of another type that back gives
    """  #1450 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(to, shrinker(back(x)))  #1451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMapBy)  #1446 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1454 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #1454 (line in Coconut source)

@_coconut_tco  #1458 (line in Coconut source)
def shrinkMap(to: _coconut.typing.Callable[[_coconut_typevar_A_34], _coconut_typevar_B_3], back: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_34], tp: TypeForm[_coconut_typevar_A_34], x: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #1454 (line in Coconut source)
    """
    shrinkMap :: Arbitrary a => (a -> b) -> (b -> a) -> b -> [b]
    -- shrinkMapBy with the shrink of tp
    """  #1458 (line in Coconut source)
    return _coconut_tail_call_of(shrinkMapBy)(to, back, _coconut_partial(shrink, tp), x)  #1459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkMap)  #1454 (line in Coconut source)


@_coconut_tco  #1462 (line in Coconut source)
def shrinkRealFrac(x: float) -> _coconut.typing.Iterable[float]:  #1462 (line in Coconut source)
    """
    shrinkRealFrac :: RealFrac a => a -> [a]
    """  #1465 (line in Coconut source)
    return _coconut_tail_call_of(_shrink_float)(x)  #1466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkRealFrac)  #1462 (line in Coconut source)


def shrinkBoundedEnum(x: T.Any) -> T.List[T.Any]:  #1469 (line in Coconut source)
    """
    shrinkBoundedEnum :: (Bounded a, Enum a, Eq a) => a -> [a]
    -- the values that come before x
    """  #1473 (line in Coconut source)
    return (  #1474 (line in Coconut source)
        (list)(  #1477 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ()),  #1476 (line in Coconut source)
        enumFrom(minBound(type(x))))))  #1475 (line in Coconut source)


# Random functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkBoundedEnum)  #1469 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #1484 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #1484 (line in Coconut source)
class Fun(_coconut.typing.Generic[_coconut_typevar_A_35, _coconut_typevar_B_4]):  #1484 (line in Coconut source)
    """
    data Fun a b
    -- a random function that can be shown and shrunk, from
    --  arbitrary(Fun[A, B]) or arbitrary(A -> B). It chooses each result
    --  when it's first called with an argument, so it only shows the
    --  arguments that it was called with: {1->"a", _->""}
    """  #1491 (line in Coconut source)

    def __init__(  #1493 (line in Coconut source)
        self,  #1494 (line in Coconut source)
        known: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any])],  #1495 (line in Coconut source)
        default: T.Any,  #1496 (line in Coconut source)
        result_type: T.Any,  #1497 (line in Coconut source)
        choose_result: _coconut.typing.Optional[(_coconut.typing.Callable[[str], T.Any])]=None  #1498 (line in Coconut source)
        ) -> None:  #1499 (line in Coconut source)
        self._known = dict(known)  # NOQA (the results chosen so far, by the arguments as shown)  #1500 (line in Coconut source)
        self._default = default  # NOQA (setting a field)  #1501 (line in Coconut source)
        self._result_type = result_type  # NOQA (setting a field)  #1502 (line in Coconut source)
        self._choose = choose_result  # NOQA (setting a field)  #1503 (line in Coconut source)


    @classmethod  #1505 (line in Coconut source)
    def __arbitrary__(cls, _: T.Any=int, result_type: T.Any=int) -> Gen:  #1506 (line in Coconut source)
        _coconut_where_results_0 = arbitrary(result_type)  #1515 (line in Coconut source)

        return Gen(  #1507 (line in Coconut source)
            lambda n, r: Fun({},  #1508 (line in Coconut source)
                _coconut_where_results_0.run(0, r),  #1510 (line in Coconut source)
                result_type,  #1511 (line in Coconut source)
                _result_chooser(_coconut_where_results_0, n, r.getrandbits(64))))  #1512 (line in Coconut source)


    def __call__(self, *args: T.Any) -> T.Any:  #1517 (line in Coconut source)
        key = ", ".join(_builtins.map(show, args))  #1518 (line in Coconut source)
        if key not in self._known:  #1519 (line in Coconut source)
            if self._choose is None:  #1520 (line in Coconut source)
                return self._default  #1521 (line in Coconut source)
            self._known[key] = (args, self._choose(key))  # NOQA (remembering the result)  #1522 (line in Coconut source)
        return self._known[key][1]  #1523 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> T.Iterator[Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]]:  #1525 (line in Coconut source)
        """The function with fewer special cases, then with smaller results."""  #1526 (line in Coconut source)
        return iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #1527 (line in Coconut source)
            (lambda: ((self._with({}, self._default),) if self._known else ()),  #1528 (line in Coconut source)
            lambda: (  #1529 (line in Coconut source)
                self._with(dict(entries), self._default)  #1530 (line in Coconut source)
                for entries in shrinkList(shrinkNothing, list(self._known.items()))),  #1531 (line in Coconut source)
            lambda: (  #1533 (line in Coconut source)
                self._with(self._known | {key: (args, z)}, self._default)  #1534 (line in Coconut source)
                for key, (args, y) in self._known.items()  #1535 (line in Coconut source)
                for z in shrink(self._result_type, y)),  #1536 (line in Coconut source)
            lambda: (  #1538 (line in Coconut source)
                self._with(self._known, z)  #1539 (line in Coconut source)
                for z in shrink(self._result_type, self._default))))))  #1540 (line in Coconut source)


    def _with(  #1544 (line in Coconut source)
        self,  #1545 (line in Coconut source)
        known: T.Mapping[str, T.Any],  #1546 (line in Coconut source)
        default: T.Any) -> Fun[_coconut_typevar_A_35, _coconut_typevar_B_4]:  #1547 (line in Coconut source)
        return Fun(known, default, self._result_type)  #1548 (line in Coconut source)


    def __show__(self) -> str:  #1550 (line in Coconut source)
        return "{" + "".join([key + "->" + show(y) + ", " for key, (_, y) in self._known.items()]) + "_->" + show(  #1551 (line in Coconut source)
            self._default  #1552 (line in Coconut source)
            ) + "}"  #1553 (line in Coconut source)


    @_coconut_tco  #1555 (line in Coconut source)
    def __repr__(self) -> str:  #1555 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #1555 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1555 (line in Coconut source)

def _result_chooser(results: Gen, n: int, seed: int) -> _coconut.typing.Callable[[str], T.Any]:  #1558 (line in Coconut source)
    return lambda key: results.run(n, _random.Random(f"{seed} {key}"))  #1559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_chooser)  #1558 (line in Coconut source)


@_coconut_tco  #1562 (line in Coconut source)
def applyFun(func: Fun[T.Any, T.Any], x: T.Any) -> T.Any:  #1562 (line in Coconut source)
    """
    applyFun :: Fun a b -> a -> b
    -- (a Fun can also just be called)
    """  #1566 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun)  #1562 (line in Coconut source)


@_coconut_tco  #1570 (line in Coconut source)
def applyFun2(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any) -> T.Any:  #1570 (line in Coconut source)
    """
    applyFun2 :: Fun (a, b) c -> a -> b -> c
    """  #1573 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #1574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun2)  #1570 (line in Coconut source)


@_coconut_tco  #1577 (line in Coconut source)
def applyFun3(func: Fun[T.Any, T.Any], x: T.Any, y: T.Any, z: T.Any) -> T.Any:  #1577 (line in Coconut source)
    """
    applyFun3 :: Fun (a, b, c) d -> a -> b -> c -> d
    """  #1580 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y, z)  #1581 (line in Coconut source)


# More modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFun3)  #1577 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #1587 (line in Coconut source)
if TYPE_CHECKING:  #1587 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.typing.Tuple['_coconut_typevar_A_36'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_36]):  #1587 (line in Coconut source)
        __match_args__ = ('getNegative',)  #1587 (line in Coconut source)
        def __new__(cls, getNegative: '_coconut_typevar_A_36'):  #1587 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1587 (line in Coconut source)
        @_coconut.property  #1587 (line in Coconut source)
        def getNegative(self) -> '_coconut_typevar_A_36':  #1587 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1587 (line in Coconut source)
else:  #1587 (line in Coconut source)
    class _coconut_data_fields_Negative(_coconut.NamedTuple("Negative", [("getNegative", '_coconut_typevar_A_36')]), _coconut.typing.Generic[_coconut_typevar_A_36]):  #1587 (line in Coconut source)
        __slots__ = ()  #1587 (line in Coconut source)
class Negative(_coconut_data_fields_Negative[_coconut_typevar_A_36], _coconut.typing.Generic[_coconut_typevar_A_36]):  #1587 (line in Coconut source)
    """
    newtype Negative a = Negative {getNegative :: a}
    """  #1590 (line in Coconut source)

    __slots__ = ()  #1587 (line in Coconut source)
    _coconut_is_data = True  #1587 (line in Coconut source)
    __match_args__ = ('getNegative',)  #1587 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1587 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1587 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1587 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1587 (line in Coconut source)
    def __eq__(self, other):  #1587 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1587 (line in Coconut source)
    def __hash__(self):  #1587 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1587 (line in Coconut source)
    if not TYPE_CHECKING:  #1587 (line in Coconut source)
        getNegative: _coconut_typevar_A_36  #1587 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1587 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1587 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1587 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1587 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1587 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1587 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNegative,) = _coconut.data_field_getters(1)  #1587 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1587 (line in Coconut source)

    @classmethod  #1592 (line in Coconut source)
    @_coconut_tco  #1593 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1593 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Negative, suchThat((fmap)(lambda x: -abs(x), arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))))  #1594 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Negative]:  #1596 (line in Coconut source)
        return (Negative(y) for y in shrink(tp, T.cast(T.Any, self.getNegative)) if y < 0)  #1597 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNegative',))  #1597 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #1600 (line in Coconut source)
if TYPE_CHECKING:  #1600 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.typing.Tuple['_coconut_typevar_A_37'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_37]):  #1600 (line in Coconut source)
        __match_args__ = ('getNonPositive',)  #1600 (line in Coconut source)
        def __new__(cls, getNonPositive: '_coconut_typevar_A_37'):  #1600 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1600 (line in Coconut source)
        @_coconut.property  #1600 (line in Coconut source)
        def getNonPositive(self) -> '_coconut_typevar_A_37':  #1600 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1600 (line in Coconut source)
else:  #1600 (line in Coconut source)
    class _coconut_data_fields_NonPositive(_coconut.NamedTuple("NonPositive", [("getNonPositive", '_coconut_typevar_A_37')]), _coconut.typing.Generic[_coconut_typevar_A_37]):  #1600 (line in Coconut source)
        __slots__ = ()  #1600 (line in Coconut source)
class NonPositive(_coconut_data_fields_NonPositive[_coconut_typevar_A_37], _coconut.typing.Generic[_coconut_typevar_A_37]):  #1600 (line in Coconut source)
    """
    newtype NonPositive a = NonPositive {getNonPositive :: a}
    """  #1603 (line in Coconut source)

    __slots__ = ()  #1600 (line in Coconut source)
    _coconut_is_data = True  #1600 (line in Coconut source)
    __match_args__ = ('getNonPositive',)  #1600 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1600 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1600 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1600 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1600 (line in Coconut source)
    def __eq__(self, other):  #1600 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1600 (line in Coconut source)
    def __hash__(self):  #1600 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1600 (line in Coconut source)
    if not TYPE_CHECKING:  #1600 (line in Coconut source)
        getNonPositive: _coconut_typevar_A_37  #1600 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1600 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1600 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1600 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1600 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1600 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1600 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonPositive,) = _coconut.data_field_getters(1)  #1600 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1600 (line in Coconut source)

    @classmethod  #1605 (line in Coconut source)
    @_coconut_tco  #1606 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1606 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: NonPositive(-abs(x)), arbitrary(tp))  #1607 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonPositive]:  #1609 (line in Coconut source)
        return (NonPositive(y)  #1610 (line in Coconut source)
            for y in shrink(tp, T.cast(T.Any, self.getNonPositive))  #1611 (line in Coconut source)
            if y <= 0)  #1612 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getNonPositive',))  #1609 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #1616 (line in Coconut source)
if TYPE_CHECKING:  #1616 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.typing.Tuple['_coconut_typevar_A_38'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_38]):  #1616 (line in Coconut source)
        __match_args__ = ('getBlind',)  #1616 (line in Coconut source)
        def __new__(cls, getBlind: '_coconut_typevar_A_38'):  #1616 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1616 (line in Coconut source)
        @_coconut.property  #1616 (line in Coconut source)
        def getBlind(self) -> '_coconut_typevar_A_38':  #1616 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1616 (line in Coconut source)
else:  #1616 (line in Coconut source)
    class _coconut_data_fields_Blind(_coconut.NamedTuple("Blind", [("getBlind", '_coconut_typevar_A_38')]), _coconut.typing.Generic[_coconut_typevar_A_38]):  #1616 (line in Coconut source)
        __slots__ = ()  #1616 (line in Coconut source)
class Blind(_coconut_data_fields_Blind[_coconut_typevar_A_38], _coconut.typing.Generic[_coconut_typevar_A_38]):  #1616 (line in Coconut source)
    """
    newtype Blind a = Blind {getBlind :: a}
    -- a value that isn't shown (or shrunk), for types with no show
    """  #1620 (line in Coconut source)

    __slots__ = ()  #1616 (line in Coconut source)
    _coconut_is_data = True  #1616 (line in Coconut source)
    __match_args__ = ('getBlind',)  #1616 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1616 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1616 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1616 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1616 (line in Coconut source)
    def __eq__(self, other):  #1616 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1616 (line in Coconut source)
    def __hash__(self):  #1616 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1616 (line in Coconut source)
    if not TYPE_CHECKING:  #1616 (line in Coconut source)
        getBlind: _coconut_typevar_A_38  #1616 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1616 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1616 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1616 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1616 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1616 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1616 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBlind,) = _coconut.data_field_getters(1)  #1616 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1616 (line in Coconut source)

    @classmethod  #1622 (line in Coconut source)
    @_coconut_tco  #1623 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1623 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Blind, arbitrary(tp))  #1623 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Blind]:  #1625 (line in Coconut source)
        return []  #1625 (line in Coconut source)


    def __show__(self) -> str:  #1627 (line in Coconut source)
        return "(*)"  #1627 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBlind',))  #1627 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #1630 (line in Coconut source)
if TYPE_CHECKING:  #1630 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.typing.Tuple['_coconut_typevar_A_39'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_39]):  #1630 (line in Coconut source)
        __match_args__ = ('getFixed',)  #1630 (line in Coconut source)
        def __new__(cls, getFixed: '_coconut_typevar_A_39'):  #1630 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1630 (line in Coconut source)
        @_coconut.property  #1630 (line in Coconut source)
        def getFixed(self) -> '_coconut_typevar_A_39':  #1630 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1630 (line in Coconut source)
else:  #1630 (line in Coconut source)
    class _coconut_data_fields_Fixed(_coconut.NamedTuple("Fixed", [("getFixed", '_coconut_typevar_A_39')]), _coconut.typing.Generic[_coconut_typevar_A_39]):  #1630 (line in Coconut source)
        __slots__ = ()  #1630 (line in Coconut source)
class Fixed(_coconut_data_fields_Fixed[_coconut_typevar_A_39], _coconut.typing.Generic[_coconut_typevar_A_39]):  #1630 (line in Coconut source)
    """
    newtype Fixed a = Fixed {getFixed :: a}
    -- a value that isn't shrunk
    """  #1634 (line in Coconut source)

    __slots__ = ()  #1630 (line in Coconut source)
    _coconut_is_data = True  #1630 (line in Coconut source)
    __match_args__ = ('getFixed',)  #1630 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1630 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1630 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1630 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1630 (line in Coconut source)
    def __eq__(self, other):  #1630 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1630 (line in Coconut source)
    def __hash__(self):  #1630 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1630 (line in Coconut source)
    if not TYPE_CHECKING:  #1630 (line in Coconut source)
        getFixed: _coconut_typevar_A_39  #1630 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1630 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1630 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1630 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1630 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1630 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1630 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFixed,) = _coconut.data_field_getters(1)  #1630 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1630 (line in Coconut source)

    @classmethod  #1636 (line in Coconut source)
    @_coconut_tco  #1637 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1637 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Fixed, arbitrary(tp))  #1637 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Fixed]:  #1639 (line in Coconut source)
        return []  #1639 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFixed',))  #1639 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #1642 (line in Coconut source)
if TYPE_CHECKING:  #1642 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_40]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_40]):  #1642 (line in Coconut source)
        __match_args__ = ('getOrdered',)  #1642 (line in Coconut source)
        def __new__(cls, getOrdered: 'T.List[_coconut_typevar_A_40]'):  #1642 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1642 (line in Coconut source)
        @_coconut.property  #1642 (line in Coconut source)
        def getOrdered(self) -> 'T.List[_coconut_typevar_A_40]':  #1642 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1642 (line in Coconut source)
else:  #1642 (line in Coconut source)
    class _coconut_data_fields_OrderedList(_coconut.NamedTuple("OrderedList", [("getOrdered", 'T.List[_coconut_typevar_A_40]')]), _coconut.typing.Generic[_coconut_typevar_A_40]):  #1642 (line in Coconut source)
        __slots__ = ()  #1642 (line in Coconut source)
class OrderedList(_coconut_data_fields_OrderedList[_coconut_typevar_A_40], _coconut.typing.Generic[_coconut_typevar_A_40]):  #1642 (line in Coconut source)
    """
    newtype OrderedList a = Ordered {getOrdered :: [a]}
    """  #1645 (line in Coconut source)

    __slots__ = ()  #1642 (line in Coconut source)
    _coconut_is_data = True  #1642 (line in Coconut source)
    __match_args__ = ('getOrdered',)  #1642 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1642 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1642 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1642 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1642 (line in Coconut source)
    def __eq__(self, other):  #1642 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1642 (line in Coconut source)
    def __hash__(self):  #1642 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1642 (line in Coconut source)
    if not TYPE_CHECKING:  #1642 (line in Coconut source)
        getOrdered: T.List[_coconut_typevar_A_40]  #1642 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1642 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1642 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1642 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1642 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1642 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1642 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOrdered,) = _coconut.data_field_getters(1)  #1642 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1642 (line in Coconut source)

    @classmethod  #1647 (line in Coconut source)
    @_coconut_tco  #1648 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1648 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1648 (line in Coconut source)
            OrderedList,  #1649 (line in Coconut source)
            orderedList(tp))  #1648 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[OrderedList]:  #1652 (line in Coconut source)
        return (OrderedList(ys)  #1653 (line in Coconut source)
            for ys in shrinkList(_coconut_partial(shrink, tp), self.getOrdered)  #1654 (line in Coconut source)
            if ys == sorted(ys))  #1655 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOrdered',))  #1652 (line in Coconut source)

SortedList = OrderedList  #1659 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #1662 (line in Coconut source)
if TYPE_CHECKING:  #1662 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.typing.Tuple['_coconut_typevar_A_41'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_41]):  #1662 (line in Coconut source)
        __match_args__ = ('getLarge',)  #1662 (line in Coconut source)
        def __new__(cls, getLarge: '_coconut_typevar_A_41'):  #1662 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1662 (line in Coconut source)
        @_coconut.property  #1662 (line in Coconut source)
        def getLarge(self) -> '_coconut_typevar_A_41':  #1662 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1662 (line in Coconut source)
else:  #1662 (line in Coconut source)
    class _coconut_data_fields_Large(_coconut.NamedTuple("Large", [("getLarge", '_coconut_typevar_A_41')]), _coconut.typing.Generic[_coconut_typevar_A_41]):  #1662 (line in Coconut source)
        __slots__ = ()  #1662 (line in Coconut source)
class Large(_coconut_data_fields_Large[_coconut_typevar_A_41], _coconut.typing.Generic[_coconut_typevar_A_41]):  #1662 (line in Coconut source)
    """
    newtype Large a = Large {getLarge :: a}
    -- an integer from the whole range of a 64-bit Int, whatever the size
    """  #1666 (line in Coconut source)

    __slots__ = ()  #1662 (line in Coconut source)
    _coconut_is_data = True  #1662 (line in Coconut source)
    __match_args__ = ('getLarge',)  #1662 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1662 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1662 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1662 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1662 (line in Coconut source)
    def __eq__(self, other):  #1662 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1662 (line in Coconut source)
    def __hash__(self):  #1662 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1662 (line in Coconut source)
    if not TYPE_CHECKING:  #1662 (line in Coconut source)
        getLarge: _coconut_typevar_A_41  #1662 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1662 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1662 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1662 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1662 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1662 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1662 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLarge,) = _coconut.data_field_getters(1)  #1662 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1662 (line in Coconut source)

    @classmethod  #1668 (line in Coconut source)
    @_coconut_tco  #1669 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1669 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1669 (line in Coconut source)
            Large,  #1670 (line in Coconut source)
            choose((-(2**63), 2**63 - 1)))  #1669 (line in Coconut source)


    @_coconut_tco  #1673 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Large]:  #1673 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Large, shrinkIntegral(T.cast(int, self.getLarge)))  #1674 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLarge',))  #1673 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #1678 (line in Coconut source)
if TYPE_CHECKING:  #1678 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.typing.Tuple['_coconut_typevar_A_42'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_42]):  #1678 (line in Coconut source)
        __match_args__ = ('getSmall',)  #1678 (line in Coconut source)
        def __new__(cls, getSmall: '_coconut_typevar_A_42'):  #1678 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1678 (line in Coconut source)
        @_coconut.property  #1678 (line in Coconut source)
        def getSmall(self) -> '_coconut_typevar_A_42':  #1678 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1678 (line in Coconut source)
else:  #1678 (line in Coconut source)
    class _coconut_data_fields_Small(_coconut.NamedTuple("Small", [("getSmall", '_coconut_typevar_A_42')]), _coconut.typing.Generic[_coconut_typevar_A_42]):  #1678 (line in Coconut source)
        __slots__ = ()  #1678 (line in Coconut source)
class Small(_coconut_data_fields_Small[_coconut_typevar_A_42], _coconut.typing.Generic[_coconut_typevar_A_42]):  #1678 (line in Coconut source)
    """
    newtype Small a = Small {getSmall :: a}
    -- an integer that depends on the size (which is what int does too)
    """  #1682 (line in Coconut source)

    __slots__ = ()  #1678 (line in Coconut source)
    _coconut_is_data = True  #1678 (line in Coconut source)
    __match_args__ = ('getSmall',)  #1678 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1678 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1678 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1678 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1678 (line in Coconut source)
    def __eq__(self, other):  #1678 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1678 (line in Coconut source)
    def __hash__(self):  #1678 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1678 (line in Coconut source)
    if not TYPE_CHECKING:  #1678 (line in Coconut source)
        getSmall: _coconut_typevar_A_42  #1678 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1678 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1678 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1678 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1678 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1678 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1678 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSmall,) = _coconut.data_field_getters(1)  #1678 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1678 (line in Coconut source)

    @classmethod  #1684 (line in Coconut source)
    @_coconut_tco  #1685 (line in Coconut source)
    def __arbitrary__(cls, *_: T.Any) -> Gen:  #1685 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Small, arbitrarySizedIntegral)  #1685 (line in Coconut source)


    @_coconut_tco  #1687 (line in Coconut source)
    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[Small]:  #1687 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(Small, shrinkIntegral(T.cast(int, self.getSmall)))  #1688 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSmall',))  #1687 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #1692 (line in Coconut source)
if TYPE_CHECKING:  #1692 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.typing.Tuple['_coconut_typevar_A_43'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_43]):  #1692 (line in Coconut source)
        __match_args__ = ('getShrink2',)  #1692 (line in Coconut source)
        def __new__(cls, getShrink2: '_coconut_typevar_A_43'):  #1692 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1692 (line in Coconut source)
        @_coconut.property  #1692 (line in Coconut source)
        def getShrink2(self) -> '_coconut_typevar_A_43':  #1692 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1692 (line in Coconut source)
else:  #1692 (line in Coconut source)
    class _coconut_data_fields_Shrink2(_coconut.NamedTuple("Shrink2", [("getShrink2", '_coconut_typevar_A_43')]), _coconut.typing.Generic[_coconut_typevar_A_43]):  #1692 (line in Coconut source)
        __slots__ = ()  #1692 (line in Coconut source)
class Shrink2(_coconut_data_fields_Shrink2[_coconut_typevar_A_43], _coconut.typing.Generic[_coconut_typevar_A_43]):  #1692 (line in Coconut source)
    """
    newtype Shrink2 a = Shrink2 {getShrink2 :: a}
    -- shrinks two steps at a time
    """  #1696 (line in Coconut source)

    __slots__ = ()  #1692 (line in Coconut source)
    _coconut_is_data = True  #1692 (line in Coconut source)
    __match_args__ = ('getShrink2',)  #1692 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1692 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1692 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1692 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1692 (line in Coconut source)
    def __eq__(self, other):  #1692 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1692 (line in Coconut source)
    def __hash__(self):  #1692 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1692 (line in Coconut source)
    if not TYPE_CHECKING:  #1692 (line in Coconut source)
        getShrink2: _coconut_typevar_A_43  #1692 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1692 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1692 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1692 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1692 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1692 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1692 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getShrink2,) = _coconut.data_field_getters(1)  #1692 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1692 (line in Coconut source)

    @classmethod  #1698 (line in Coconut source)
    @_coconut_tco  #1699 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1699 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Shrink2, arbitrary(tp))  #1699 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Shrink2]:  #1701 (line in Coconut source)
        return (Shrink2(z) for y in shrink(tp, self.getShrink2) for z in _coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (y,), lambda: shrink(tp, y))) for y in (y,))))  #1702 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getShrink2',))  #1702 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #1705 (line in Coconut source)
if TYPE_CHECKING:  #1705 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.typing.Tuple['_coconut.typing.Iterable[_coconut_typevar_A_44]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #1705 (line in Coconut source)
        __match_args__ = ('getInfiniteList', 'shown')  #1705 (line in Coconut source)
        def __new__(cls, getInfiniteList: '_coconut.typing.Iterable[_coconut_typevar_A_44]', shown: 'int'):  #1705 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1705 (line in Coconut source)
        @_coconut.property  #1705 (line in Coconut source)
        def getInfiniteList(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_44]':  #1705 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1705 (line in Coconut source)
        @_coconut.property  #1705 (line in Coconut source)
        def shown(self) -> 'int':  #1705 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1705 (line in Coconut source)
else:  #1705 (line in Coconut source)
    class _coconut_data_fields_InfiniteList(_coconut.NamedTuple("InfiniteList", [("getInfiniteList", '_coconut.typing.Iterable[_coconut_typevar_A_44]'), ("shown", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #1705 (line in Coconut source)
        __slots__ = ()  #1705 (line in Coconut source)
class InfiniteList(_coconut_data_fields_InfiniteList[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #1705 (line in Coconut source)
    """
    data InfiniteList a = InfiniteList {getInfiniteList :: [a], ...}
    -- an infinite list, which shows its first elements
    """  #1709 (line in Coconut source)

    __slots__ = ()  #1705 (line in Coconut source)
    _coconut_is_data = True  #1705 (line in Coconut source)
    __match_args__ = ('getInfiniteList', 'shown')  #1705 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1705 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1705 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1705 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1705 (line in Coconut source)
    def __eq__(self, other):  #1705 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1705 (line in Coconut source)
    def __hash__(self):  #1705 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1705 (line in Coconut source)
    if not TYPE_CHECKING:  #1705 (line in Coconut source)
        getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44]  #1705 (line in Coconut source)
        shown: int  #1705 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1705 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1705 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1705 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1705 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1705 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1705 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getInfiniteList, shown,) = _coconut.data_field_getters(2)  #1705 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1705 (line in Coconut source)
    def __new__(cls, getInfiniteList: _coconut.typing.Iterable[_coconut_typevar_A_44], shown: int=10):  #1705 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getInfiniteList, shown))  #1705 (line in Coconut source)
    if not TYPE_CHECKING:  #1705 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #1705 (line in Coconut source)
        _field_defaults = {"shown": __new__.__defaults__[0]}  #1705 (line in Coconut source)

    @classmethod  #1711 (line in Coconut source)
    @_coconut_tco  #1712 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #1712 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1712 (line in Coconut source)
            InfiniteList,  #1713 (line in Coconut source)
            infiniteList(tp))  #1712 (line in Coconut source)


    def __shrink__(self, *_: T.Any) -> _coconut.typing.Iterable[InfiniteList]:  #1716 (line in Coconut source)
        return []  #1716 (line in Coconut source)


    def __show__(self) -> str:  #1718 (line in Coconut source)
        return (show((list)(_coconut_iter_getitem(self.getInfiniteList, _coconut.slice(None, self.shown)))) + " ++ ...")  #1719 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getInfiniteList', 'shown'))  #1718 (line in Coconut source)

class ASCIIString(_coconut.NamedTuple("ASCIIString", [("getASCIIString", 'str')])):  #1723 (line in Coconut source)
    """
    newtype ASCIIString = ASCIIString {getASCIIString :: String}
    """  #1726 (line in Coconut source)

    __slots__ = ()  #1723 (line in Coconut source)
    _coconut_is_data = True  #1723 (line in Coconut source)
    __match_args__ = ('getASCIIString',)  #1723 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1723 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1723 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1723 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1723 (line in Coconut source)
    def __eq__(self, other):  #1723 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1723 (line in Coconut source)
    def __hash__(self):  #1723 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1723 (line in Coconut source)
    if not TYPE_CHECKING:  #1723 (line in Coconut source)
        getASCIIString: str  #1723 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1723 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1723 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1723 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1723 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1723 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getASCIIString,) = _coconut.data_field_getters(1)  #1723 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1723 (line in Coconut source)

    @classmethod  #1728 (line in Coconut source)
    @_coconut_tco  #1729 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1729 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1729 (line in Coconut source)
            _coconut_base_compose("".join, (ASCIIString, 0, False)),  #1730 (line in Coconut source)
            listOf(arbitraryASCIIChar))  #1729 (line in Coconut source)


    @_coconut_tco  #1733 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[ASCIIString]:  #1733 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(ASCIIString, shrink(str, self.getASCIIString))  #1734 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getASCIIString',))  #1733 (line in Coconut source)

class UnicodeString(_coconut.NamedTuple("UnicodeString", [("getUnicodeString", 'str')])):  #1738 (line in Coconut source)
    """
    newtype UnicodeString = UnicodeString {getUnicodeString :: String}
    """  #1741 (line in Coconut source)

    __slots__ = ()  #1738 (line in Coconut source)
    _coconut_is_data = True  #1738 (line in Coconut source)
    __match_args__ = ('getUnicodeString',)  #1738 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1738 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1738 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1738 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1738 (line in Coconut source)
    def __eq__(self, other):  #1738 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1738 (line in Coconut source)
    def __hash__(self):  #1738 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1738 (line in Coconut source)
    if not TYPE_CHECKING:  #1738 (line in Coconut source)
        getUnicodeString: str  #1738 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1738 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1738 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1738 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1738 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1738 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnicodeString,) = _coconut.data_field_getters(1)  #1738 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1738 (line in Coconut source)

    @classmethod  #1743 (line in Coconut source)
    @_coconut_tco  #1744 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1744 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1744 (line in Coconut source)
            _coconut_base_compose("".join, (UnicodeString, 0, False)),  #1745 (line in Coconut source)
            listOf(arbitraryUnicodeChar))  #1744 (line in Coconut source)


    @_coconut_tco  #1748 (line in Coconut source)
    def __shrink__(self) -> _coconut.typing.Iterable[UnicodeString]:  #1748 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(UnicodeString, shrink(str, self.getUnicodeString))  #1749 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnicodeString',))  #1748 (line in Coconut source)

class PrintableString(_coconut.NamedTuple("PrintableString", [("getPrintableString", 'str')])):  #1753 (line in Coconut source)
    """
    newtype PrintableString = PrintableString {getPrintableString :: String}
    """  #1756 (line in Coconut source)

    __slots__ = ()  #1753 (line in Coconut source)
    _coconut_is_data = True  #1753 (line in Coconut source)
    __match_args__ = ('getPrintableString',)  #1753 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1753 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1753 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1753 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1753 (line in Coconut source)
    def __eq__(self, other):  #1753 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1753 (line in Coconut source)
    def __hash__(self):  #1753 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1753 (line in Coconut source)
    if not TYPE_CHECKING:  #1753 (line in Coconut source)
        getPrintableString: str  #1753 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1753 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1753 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1753 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1753 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1753 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrintableString,) = _coconut.data_field_getters(1)  #1753 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1753 (line in Coconut source)

    @classmethod  #1758 (line in Coconut source)
    @_coconut_tco  #1759 (line in Coconut source)
    def __arbitrary__(cls) -> Gen:  #1759 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1759 (line in Coconut source)
            _coconut_base_compose("".join, (PrintableString, 0, False)),  #1760 (line in Coconut source)
            listOf(arbitraryPrintableChar))  #1759 (line in Coconut source)


    @_coconut_tco  #1763 (line in Coconut source)
    def __shrink__(  #1763 (line in Coconut source)
        self) -> _coconut.typing.Iterable[PrintableString]:  #1764 (line in Coconut source)
        return _coconut_tail_call_of((_builtins.map))(  #1765 (line in Coconut source)
            PrintableString,  #1766 (line in Coconut source)
            shrink(str, self.getPrintableString))  #1765 (line in Coconut source)


    # More properties:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrintableString',))  #1763 (line in Coconut source)

def discard() -> T.NoReturn:  #1773 (line in Coconut source)
    """
    discard :: a
    -- discards the current test case (called, since Python is strict)
    """  #1777 (line in Coconut source)
    raise Discard()  #1778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #1773 (line in Coconut source)


@_coconut_tco  #1781 (line in Coconut source)
def forAllShow(gen: Gen, show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1781 (line in Coconut source)
    """
    forAllShow :: Testable prop => Gen a -> (a -> String) -> (a -> prop) -> Property
    """  #1784 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinkNothing, show_arg, func)  #1785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShow)  #1781 (line in Coconut source)


@_coconut_tco  #1788 (line in Coconut source)
def forAllShrinkBlind(  #1788 (line in Coconut source)
    gen: Gen,  #1789 (line in Coconut source)
    shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]],  #1790 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #1791 (line in Coconut source)
    ) -> Property:  #1792 (line in Coconut source)
    """
    forAllShrinkBlind :: Testable prop => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    -- without showing the argument
    """  #1796 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1797 (line in Coconut source)
        lambda o: o._replace(args=o.args[1:]),  #1798 (line in Coconut source)
        forAllShrinkShow(gen, shrinker, const("(*)"), func))  #1799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkBlind)  #1788 (line in Coconut source)


@_coconut_tco  #1803 (line in Coconut source)
def forAllBlind(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1803 (line in Coconut source)
    """
    forAllBlind :: Testable prop => Gen a -> (a -> prop) -> Property
    """  #1806 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(gen, shrinkNothing, func)  #1807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllBlind)  #1803 (line in Coconut source)


@_coconut_tco  #1810 (line in Coconut source)
def shrinking(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #1810 (line in Coconut source)
    """
    shrinking :: Testable prop => (a -> [a]) -> a -> (a -> prop) -> Property
    -- func(x), shrinking x if that fails
    """  #1814 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkBlind)(Gen.__pure__(x), shrinker, func)  #1815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinking)  #1810 (line in Coconut source)


def total(thunk: T.Any) -> Property:  #1818 (line in Coconut source)
    """
    total :: NFData a => a -> Property
    -- checks that evaluating thunk() (or the value it's given) all the way
    --  doesn't raise
    """  #1823 (line in Coconut source)
    from prelude.Control.DeepSeq import deepseq  #1824 (line in Coconut source)
    return Property(  #1825 (line in Coconut source)
        lambda n, r: _call_rose(  #1826 (line in Coconut source)
            lambda: deepseq(thunk() if callable(thunk) else thunk, True), n, r))  #1827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #1818 (line in Coconut source)


def ioProperty(io: IO[T.Any]) -> Property:  #1832 (line in Coconut source)
    """
    ioProperty :: Testable prop => IO prop -> Property
    -- runs io, and checks the property that it gives
    """  #1836 (line in Coconut source)
    return Property(lambda n, r: _call_rose(lambda: unIO(io), n, r))  #1837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ioProperty)  #1832 (line in Coconut source)


idempotentIOProperty = ioProperty  #1840 (line in Coconut source)


@_coconut_tco  #1843 (line in Coconut source)
def verbose(prop: T.Any) -> Property:  #1843 (line in Coconut source)
    """
    verbose :: Testable prop => prop -> Property
    -- prints every test case
    """  #1847 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("verbose", True, prop)  #1848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose)  #1843 (line in Coconut source)


withNumTests = withMaxSuccess  #1851 (line in Coconut source)


@_coconut_tco  #1854 (line in Coconut source)
def withDiscardRatio(ratio: int, prop: T.Any) -> Property:  #1854 (line in Coconut source)
    """
    withDiscardRatio :: Testable prop => Int -> prop -> Property
    """  #1857 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxDiscardRatio", ratio, prop)  #1858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDiscardRatio)  #1854 (line in Coconut source)


@_coconut_tco  #1861 (line in Coconut source)
def withMaxSize(n: int, prop: T.Any) -> Property:  #1861 (line in Coconut source)
    """
    withMaxSize :: Testable prop => Int -> prop -> Property
    """  #1864 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSize", n, mapSize(_coconut_partial(min, n), prop))  #1865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSize)  #1861 (line in Coconut source)


@_coconut_tco  #1868 (line in Coconut source)
def withMaxShrinks(n: int, prop: T.Any) -> Property:  #1868 (line in Coconut source)
    """
    withMaxShrinks :: Testable prop => Int -> prop -> Property
    """  #1871 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxShrinks", n, prop)  #1872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxShrinks)  #1868 (line in Coconut source)


@_coconut_tco  #1875 (line in Coconut source)
def again(prop: T.Any) -> Property:  #1875 (line in Coconut source)
    """
    again :: Testable prop => prop -> Property
    -- undoes once
    """  #1879 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("maxSuccess", stdArgs.maxSuccess, prop)  #1880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #1875 (line in Coconut source)


def mapSize(func: _coconut.typing.Callable[[int], int], prop: T.Any) -> Property:  #1883 (line in Coconut source)
    """
    mapSize :: Testable prop => (Int -> Int) -> prop -> Property
    """  #1886 (line in Coconut source)
    return Property(lambda n, r: property(prop).rose(func(n), r))  #1887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSize)  #1883 (line in Coconut source)


@_coconut_tco  #1890 (line in Coconut source)
def _within(  #1890 (line in Coconut source)
    microseconds: int,  #1891 (line in Coconut source)
    prop: T.Any,  #1892 (line in Coconut source)
    late: _Rose,  #1893 (line in Coconut source)
    n: int,  #1894 (line in Coconut source)
    r: _random.Random  #1895 (line in Coconut source)
    ) -> _Rose:  #1896 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(  #1897 (line in Coconut source)
        late, ident,  #1898 (line in Coconut source)
        unIO(_timeout(microseconds, IO(lambda: property(prop).rose(n, r)))))  #1897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #1890 (line in Coconut source)


def within(microseconds: int, prop: T.Any) -> Property:  #1902 (line in Coconut source)
    """
    within :: Testable prop => Int -> prop -> Property
    -- fails if checking prop (a function of no arguments, so that it isn't
    --  evaluated too soon) takes longer than this
    """  #1907 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _Rose(  #1908 (line in Coconut source)
        _Outcome(False, reason=f"Timeout of {microseconds} microseconds exceeded."))))  #1909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #1902 (line in Coconut source)


def discardAfter(microseconds: int, prop: T.Any) -> Property:  #1913 (line in Coconut source)
    """
    discardAfter :: Testable prop => Int -> prop -> Property
    -- within, but discards the test case instead
    """  #1917 (line in Coconut source)
    return Property(_coconut_partial(_within, microseconds, prop, _bool_rose(None)))  #1918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardAfter)  #1913 (line in Coconut source)


@_coconut_tco  #1921 (line in Coconut source)
def whenFail(action: IO[T.Any], prop: T.Any) -> Property:  #1921 (line in Coconut source)
    """
    whenFail :: Testable prop => IO () -> prop -> Property
    -- runs action after prop fails, once it's been shrunk
    """  #1925 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(on_failure=o.on_failure + (action,)), prop)  #1926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFail)  #1921 (line in Coconut source)


@_coconut_tco  #1929 (line in Coconut source)
def expectFailure(prop: T.Any) -> Property:  #1929 (line in Coconut source)
    """
    expectFailure :: Testable prop => prop -> Property
    -- passes if some test case fails
    """  #1933 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("expect", False, prop)  #1934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #1929 (line in Coconut source)


@_coconut_tco  #1937 (line in Coconut source)
def tabulate(table: str, values: _coconut.typing.Iterable[str], prop: T.Any) -> Property:  #1937 (line in Coconut source)
    """
    tabulate :: Testable prop => String -> [String] -> prop -> Property
    -- reports how often each value comes up in the table
    """  #1941 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(lambda o: o._replace(tables=o.tables + ((table, tuple(values)),)), prop)  #1942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #1937 (line in Coconut source)


@_coconut_tco  #1945 (line in Coconut source)
def _wanting(wanted: T.Mapping[T.Any, float], prop: T.Any) -> Property:  #1945 (line in Coconut source)
    return _coconut_tail_call_of(_map_outcome)(  #1946 (line in Coconut source)
        lambda o: o._replace(  #1947 (line in Coconut source)
            options=o.options | {"cover": o.options.get("cover", {}) | wanted}),  #1948 (line in Coconut source)
        prop)  #1950 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanting)  #1945 (line in Coconut source)


@_coconut_tco  #1954 (line in Coconut source)
def cover(percent: float, cond: bool, name: str, prop: T.Any) -> Property:  #1954 (line in Coconut source)
    """
    cover :: Testable prop => Double -> Bool -> String -> prop -> Property
    -- classify, warning if less than percent of the test cases are in the
    --  class (see checkCoverage)
    """  #1959 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(None, name): percent}, classify(cond, name, prop))  #1960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cover)  #1954 (line in Coconut source)


@_coconut_tco  #1963 (line in Coconut source)
def coverTable(table: str, percents: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, float])], prop: T.Any) -> Property:  #1963 (line in Coconut source)
    """
    coverTable :: Testable prop => String -> [(String, Double)] -> prop -> Property
    -- the same for the values in a table (see tabulate)
    """  #1967 (line in Coconut source)
    return _coconut_tail_call_of(_wanting)({(table, value): percent for value, percent in percents}, prop)  #1968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverTable)  #1963 (line in Coconut source)


@_coconut_tco  #1971 (line in Coconut source)
def checkCoverageWith(confidence: Confidence, prop: T.Any) -> Property:  #1971 (line in Coconut source)
    """
    checkCoverageWith :: Testable prop => Confidence -> prop -> Property
    """  #1974 (line in Coconut source)
    return _coconut_tail_call_of(_with_option)("checkCoverage", confidence, prop)  #1975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverageWith)  #1971 (line in Coconut source)


@_coconut_tco  #1978 (line in Coconut source)
def checkCoverage(prop: T.Any) -> Property:  #1978 (line in Coconut source)
    """
    checkCoverage :: Testable prop => prop -> Property
    -- fails if what cover and coverTable asked for isn't met, running as
    --  many tests as it takes to be sure (with stdConfidence)
    """  #1983 (line in Coconut source)
    return _coconut_tail_call_of(checkCoverageWith)(stdConfidence, prop)  #1984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCoverage)  #1978 (line in Coconut source)


@_coconut_tco  #1987 (line in Coconut source)
def notEqual(x: T.Any, y: T.Any) -> Property:  #1987 (line in Coconut source)
    """
    (=/=) :: (Eq a, Show a) => a -> a -> Property
    -- x != y, showing both sides when it fails
    """  #1991 (line in Coconut source)
    if x != y:  #1992 (line in Coconut source)
        return _coconut_tail_call_of(property)(True)  #1992 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + " == " + show(y), False)  #1992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notEqual)  #1987 (line in Coconut source)


@_coconut_tco  #1995 (line in Coconut source)
def bothProperties(p: T.Any, q: T.Any) -> Property:  #1995 (line in Coconut source)
    """
    (.&&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #1998 (line in Coconut source)
    return _coconut_tail_call_of(conjoin)([p, q])  #1999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothProperties)  #1995 (line in Coconut source)


@_coconut_tco  #2002 (line in Coconut source)
def eitherProperty(p: T.Any, q: T.Any) -> Property:  #2002 (line in Coconut source)
    """
    (.||.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    """  #2005 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p, q])  #2006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherProperty)  #2002 (line in Coconut source)


def randomProperty(p: T.Any, q: T.Any) -> Property:  #2009 (line in Coconut source)
    """
    (.&.) :: (Testable prop1, Testable prop2) => prop1 -> prop2 -> Property
    -- checks one of them, chosen at random, in each test
    """  #2013 (line in Coconut source)
    return Property(lambda n, r: property(r.choice([p, q])).rose(n, r))  #2014 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomProperty)  #2009 (line in Coconut source)


_coconut_op_U3d_U2f_U3d = notEqual  #2021 (line in Coconut source)
_coconut_op_U2e_U26_U2e = randomProperty  #2022 (line in Coconut source)
_coconut_op_U2e_U26_U26_U2e = bothProperties  #2023 (line in Coconut source)
_coconut_op_U2e_U7c_U7c_U2e = eitherProperty  #2024 (line in Coconut source)


# More ways to run properties:


@_coconut_tco  #2030 (line in Coconut source)
def verboseCheckWithResult(args: Args, prop: T.Any) -> IO[Result]:  #2030 (line in Coconut source)
    """
    verboseCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #2033 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(args, verbose(prop))  #2034 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWithResult)  #2030 (line in Coconut source)


@_coconut_tco  #2037 (line in Coconut source)
def verboseCheckResult(prop: T.Any) -> IO[Result]:  #2037 (line in Coconut source)
    """
    verboseCheckResult :: Testable prop => prop -> IO Result
    """  #2040 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckResult)(verbose(prop))  #2041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckResult)  #2037 (line in Coconut source)


@_coconut_tco  #2044 (line in Coconut source)
def verboseCheckWith(args: Args, prop: T.Any) -> IO[Unit]:  #2044 (line in Coconut source)
    """
    verboseCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #2047 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(args, verbose(prop))  #2048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckWith)  #2044 (line in Coconut source)


@_coconut_tco  #2051 (line in Coconut source)
def verboseCheck(prop: T.Any) -> IO[Unit]:  #2051 (line in Coconut source)
    """
    verboseCheck :: Testable prop => prop -> IO ()
    -- quickCheck, printing every test case
    """  #2055 (line in Coconut source)
    return _coconut_tail_call_of(quickCheck)(verbose(prop))  #2056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheck)  #2051 (line in Coconut source)


if TYPE_CHECKING:  #2059 (line in Coconut source)
    @_coconut_tco  #2059 (line in Coconut source)
    def recheck(result: Result, prop: T.Any) -> IO[Unit]:  #2059 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #2059 (line in Coconut source)

        if _coconut.isinstance(result, Failure):  #2065 (line in Coconut source)
            _coconut_case_result_0 = result  #2065 (line in Coconut source)
            return quickCheckWith(  #2065 (line in Coconut source)
                stdArgs._replace(replay=(_coconut_case_result_0.usedSeed, _coconut_case_result_0.usedSize)), once(prop))  #2066 (line in Coconut source)
        return quickCheck(prop)  #2068 (line in Coconut source)


else:  #2059 (line in Coconut source)
    @_coconut_tco  #2059 (line in Coconut source)
    @_coconut_match_params('0 result, prop', {"result": 'Result', "prop": 'T.Any', "return": 'IO[Unit]'})  #2059 (line in Coconut source)
    def recheck(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #2059 (line in Coconut source)
        """
    recheck :: Testable prop => Result -> prop -> IO ()
    -- runs just the test case that failed in an earlier result
    """  #2059 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #2059 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #2059 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #2059 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #2059 (line in Coconut source)
        if not _coconut_match_check_7:  #2065 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #2065 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2065 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #2065 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2065 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_55, Failure):  #2065 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_55  #2065 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_temp_56  #2065 (line in Coconut source)
                    if not _coconut_match_kwargs:  #2065 (line in Coconut source)
                        _coconut_match_check_7 = True  #2065 (line in Coconut source)
            if _coconut_match_check_7:  #2065 (line in Coconut source)
                result = _coconut_match_set_name_result  #2065 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2065 (line in Coconut source)

                return _coconut_tail_call_of(quickCheckWith)(  #2065 (line in Coconut source)
                    stdArgs._replace(replay=(result.usedSeed, result.usedSize)), once(prop))  #2066 (line in Coconut source)

        if not _coconut_match_check_7:  #2068 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #2068 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("prop" in _coconut_match_kwargs)):  #2068 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prop")  #2068 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_57  #2068 (line in Coconut source)
                if not _coconut_match_kwargs:  #2068 (line in Coconut source)
                    _coconut_match_check_7 = True  #2068 (line in Coconut source)
            if _coconut_match_check_7:  #2068 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #2068 (line in Coconut source)

                return _coconut_tail_call_of(quickCheck)(prop)  #2068 (line in Coconut source)



        if _coconut_match_check_7 is False:  #2059 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recheck', _coconut_match_args, _coconut_match_kwargs)  #2059 (line in Coconut source)




@_coconut_tco  #2071 (line in Coconut source)
def labelledExamplesWith(args: Args, prop: T.Any) -> IO[Unit]:  #2071 (line in Coconut source)
    """
    labelledExamplesWith :: Testable prop => Args -> prop -> IO ()
    """  #2074 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2075 (line in Coconut source)
        lambda: ident((),  #2076 (line in Coconut source)
            side_effect=lambda _: [  #2078 (line in Coconut source)
                _builtins.print(line)  #2079 (line in Coconut source)
                for line in _labelled_examples(args, property(prop))]))  #2080 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamplesWith)  #2071 (line in Coconut source)


def _labelled_examples(args: Args, prop: Property) -> T.List[str]:  #2086 (line in Coconut source)
    _coconut_where_rng_1 = _random.Random(args.seed)  #2094 (line in Coconut source)
    _coconut_where_roses_2 = [  #2095 (line in Coconut source)
        prop.rose(i * args.maxSize // args.maxSuccess, _coconut_where_rng_1)  #2096 (line in Coconut source)
        for i in range(args.maxSuccess)]  #2097 (line in Coconut source)
    _coconut_where_examples_0 = {  #2099 (line in Coconut source)
        name: rose  #2100 (line in Coconut source)
        for rose in reversed(_coconut_where_roses_2)  #2101 (line in Coconut source)
        if rose.outcome.ok  #2102 (line in Coconut source)
        for name in rose.outcome.labels}  #2103 (line in Coconut source)


    return [  #2087 (line in Coconut source)
        f"*** Found example of {name}" + "".join(  #2088 (line in Coconut source)
            ["\n" + line for line in _shown_args(smallest.outcome)]  #2089 (line in Coconut source)
        ) + "\n"  #2090 (line in Coconut source)
        for name, rose in _coconut_where_examples_0.items()  #2091 (line in Coconut source)
        for smallest in [_smallest_with(name, rose, args.maxShrinks),]]  #2092 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled_examples)  #2086 (line in Coconut source)


def _smallest_with(name: str, rose: _Rose, max_shrinks: int) -> _Rose:  #2107 (line in Coconut source)
    """rose, shrunk as far as it goes while it still passes and has the label name."""  #2108 (line in Coconut source)
    def _coconut_where_step_0(r: T.Any) -> T.Any:  #2109 (line in Coconut source)
        return next(  #2114 (line in Coconut source)
            (c for c in r.children() if c.outcome.ok and name in c.outcome.labels), None)  #2115 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #2114 (line in Coconut source)


    return (  #2109 (line in Coconut source)
        ((list)(  #2111 (line in Coconut source)
        _coconut_iter_getitem(((takewhile)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()), iterate(_coconut_where_step_0, rose))), _coconut.slice(None, max_shrinks + 1))))[-1])  #2110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_with)  #2107 (line in Coconut source)


@_coconut_tco  #2119 (line in Coconut source)
def labelledExamples(prop: T.Any) -> IO[Unit]:  #2119 (line in Coconut source)
    """
    labelledExamples :: Testable prop => prop -> IO ()
    -- prints a small test case for each label
    """  #2123 (line in Coconut source)
    return _coconut_tail_call_of(labelledExamplesWith)(stdArgs, prop)  #2124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelledExamples)  #2119 (line in Coconut source)


def allProperties(module: T.Any) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #2127 (line in Coconut source)
    """
    allProperties :: Q Exp -- :: [(String, Property)]
    -- the functions in a module (or a dict, such as globals()) whose names
    --  start with prop_
    """  #2132 (line in Coconut source)
    return [  #2133 (line in Coconut source)
        (name, property(x)) for name,  #2134 (line in Coconut source)
        x in (module if (isinstance)(module, _abc.Mapping) else vars(module)).items()  #2135 (line in Coconut source)
        if name.startswith("prop_")]  #2136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allProperties)  #2127 (line in Coconut source)


@_coconut_tco  #2140 (line in Coconut source)
def quickCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2140 (line in Coconut source)
    """
    quickCheckAll :: Q Exp -- :: IO Bool
    -- checks every property in a module (see allProperties), and gives
    --  whether they all passed
    """  #2145 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2146 (line in Coconut source)
        lambda: _builtins.all(  #2147 (line in Coconut source)
            [_check_named(args, name, prop) for name, prop in allProperties(module)]))  #2148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckAll)  #2140 (line in Coconut source)


@_coconut_tco  #2153 (line in Coconut source)
def _check_named(args: Args, name: str, prop: Property) -> bool:  #2153 (line in Coconut source)
    _builtins.print(f"=== {name} ===")  #2154 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(_report(args, _check(args, prop)))  #2155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_named)  #2153 (line in Coconut source)


@_coconut_tco  #2158 (line in Coconut source)
def verboseCheckAll(module: T.Any, args: Args=stdArgs) -> IO[bool]:  #2158 (line in Coconut source)
    """
    verboseCheckAll :: Q Exp -- :: IO Bool
    """  #2161 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #2162 (line in Coconut source)
        lambda: _builtins.all([  #2163 (line in Coconut source)
                _check_named(args, name, verbose(prop))  #2165 (line in Coconut source)
                for name, prop in allProperties(module)]))  #2166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verboseCheckAll)  #2158 (line in Coconut source)


__all__ = [  #2172 (line in Coconut source)
    "Gen",  #2173 (line in Coconut source)
    "asGen",  #2174 (line in Coconut source)
    "choose",  #2175 (line in Coconut source)
    "elements",  #2176 (line in Coconut source)
    "oneof",  #2177 (line in Coconut source)
    "frequency",  #2178 (line in Coconut source)
    "sized",  #2179 (line in Coconut source)
    "getSize",  #2180 (line in Coconut source)
    "resize",  #2181 (line in Coconut source)
    "scale",  #2182 (line in Coconut source)
    "vectorOf",  #2183 (line in Coconut source)
    "listOf",  #2184 (line in Coconut source)
    "listOf1",  #2185 (line in Coconut source)
    "suchThat",  #2186 (line in Coconut source)
    "suchThatMaybe",  #2187 (line in Coconut source)
    "sublistOf",  #2188 (line in Coconut source)
    "shuffle",  #2189 (line in Coconut source)
    "generate",  #2190 (line in Coconut source)
    "sample_",  #2191 (line in Coconut source)
    "sample",  #2192 (line in Coconut source)
    "arbitrary",  #2193 (line in Coconut source)
    "vector",  #2194 (line in Coconut source)
    "shrinkIntegral",  #2195 (line in Coconut source)
    "shrinkList",  #2196 (line in Coconut source)
    "shrink",  #2197 (line in Coconut source)
    "Positive",  #2198 (line in Coconut source)
    "NonNegative",  #2199 (line in Coconut source)
    "NonZero",  #2200 (line in Coconut source)
    "NonEmptyList",  #2201 (line in Coconut source)
    "Property",  #2202 (line in Coconut source)
    "property",  #2203 (line in Coconut source)
    "forAllShrinkShow",  #2204 (line in Coconut source)
    "forAllShrink",  #2205 (line in Coconut source)
    "forAll",  #2206 (line in Coconut source)
    "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d",  #2207 (line in Coconut source)
    "counterexample",  #2210 (line in Coconut source)
    "label",  #2211 (line in Coconut source)
    "collect",  #2212 (line in Coconut source)
    "classify",  #2213 (line in Coconut source)
    "noShrinking",  #2214 (line in Coconut source)
    "withMaxSuccess",  #2215 (line in Coconut source)
    "once",  #2216 (line in Coconut source)
    "conjoin",  #2217 (line in Coconut source)
    "disjoin",  #2218 (line in Coconut source)
    "Args",  #2219 (line in Coconut source)
    "stdArgs",  #2220 (line in Coconut source)
    "Result",  #2221 (line in Coconut source)
    "Success",  #2222 (line in Coconut source)
    "GaveUp",  #2223 (line in Coconut source)
    "Failure",  #2224 (line in Coconut source)
    "isSuccess",  #2225 (line in Coconut source)
    "quickCheckWithResult",  #2226 (line in Coconut source)
    "quickCheckResult",  #2227 (line in Coconut source)
    "quickCheckWith",  #2228 (line in Coconut source)
    "quickCheck",  #2229 (line in Coconut source)
    "assertProperty",  #2230 (line in Coconut source)
    "chooseInt",  #2231 (line in Coconut source)
    "chooseInteger",  #2232 (line in Coconut source)
    "chooseEnum",  #2233 (line in Coconut source)
    "chooseBoundedIntegral",  #2234 (line in Coconut source)
    "chooseAny",  #2235 (line in Coconut source)
    "growingElements",  #2236 (line in Coconut source)
    "suchThatMap",  #2237 (line in Coconut source)
    "applyArbitrary2",  #2238 (line in Coconut source)
    "applyArbitrary3",  #2239 (line in Coconut source)
    "applyArbitrary4",  #2240 (line in Coconut source)
    "infiniteListOf",  #2241 (line in Coconut source)
    "infiniteList",  #2242 (line in Coconut source)
    "orderedList",  #2243 (line in Coconut source)
    "arbitrarySizedIntegral",  #2244 (line in Coconut source)
    "arbitrarySizedNatural",  #2245 (line in Coconut source)
    "arbitrarySizedFractional",  #2246 (line in Coconut source)
    "arbitraryBoundedEnum",  #2247 (line in Coconut source)
    "arbitraryBoundedIntegral",  #2248 (line in Coconut source)
    "arbitraryUnicodeChar",  #2249 (line in Coconut source)
    "arbitraryASCIIChar",  #2250 (line in Coconut source)
    "arbitraryPrintableChar",  #2251 (line in Coconut source)
    "genericShrink",  #2252 (line in Coconut source)
    "shrinkNothing",  #2253 (line in Coconut source)
    "shrinkMap",  #2254 (line in Coconut source)
    "shrinkMapBy",  #2255 (line in Coconut source)
    "shrinkRealFrac",  #2256 (line in Coconut source)
    "shrinkBoundedEnum",  #2257 (line in Coconut source)
    "Fun",  #2258 (line in Coconut source)
    "applyFun",  #2259 (line in Coconut source)
    "applyFun2",  #2260 (line in Coconut source)
    "applyFun3",  #2261 (line in Coconut source)
    "Negative",  #2262 (line in Coconut source)
    "NonPositive",  #2263 (line in Coconut source)
    "Blind",  #2264 (line in Coconut source)
    "Fixed",  #2265 (line in Coconut source)
    "OrderedList",  #2266 (line in Coconut source)
    "SortedList",  #2267 (line in Coconut source)
    "Large",  #2268 (line in Coconut source)
    "Small",  #2269 (line in Coconut source)
    "Shrink2",  #2270 (line in Coconut source)
    "InfiniteList",  #2271 (line in Coconut source)
    "ASCIIString",  #2272 (line in Coconut source)
    "UnicodeString",  #2273 (line in Coconut source)
    "PrintableString",  #2274 (line in Coconut source)
    "Discard",  #2275 (line in Coconut source)
    "discard",  #2276 (line in Coconut source)
    "forAllShow",  #2277 (line in Coconut source)
    "forAllBlind",  #2278 (line in Coconut source)
    "forAllShrinkBlind",  #2279 (line in Coconut source)
    "shrinking",  #2280 (line in Coconut source)
    "total",  #2281 (line in Coconut source)
    "ioProperty",  #2282 (line in Coconut source)
    "idempotentIOProperty",  #2283 (line in Coconut source)
    "verbose",  #2284 (line in Coconut source)
    "withNumTests",  #2285 (line in Coconut source)
    "withDiscardRatio",  #2286 (line in Coconut source)
    "withMaxSize",  #2287 (line in Coconut source)
    "withMaxShrinks",  #2288 (line in Coconut source)
    "within",  #2289 (line in Coconut source)
    "discardAfter",  #2290 (line in Coconut source)
    "again",  #2291 (line in Coconut source)
    "mapSize",  #2292 (line in Coconut source)
    "whenFail",  #2293 (line in Coconut source)
    "expectFailure",  #2294 (line in Coconut source)
    "tabulate",  #2295 (line in Coconut source)
    "cover",  #2296 (line in Coconut source)
    "coverTable",  #2297 (line in Coconut source)
    "Confidence",  #2298 (line in Coconut source)
    "stdConfidence",  #2299 (line in Coconut source)
    "checkCoverage",  #2300 (line in Coconut source)
    "checkCoverageWith",  #2301 (line in Coconut source)
    "notEqual",  #2302 (line in Coconut source)
    "bothProperties",  #2303 (line in Coconut source)
    "eitherProperty",  #2304 (line in Coconut source)
    "randomProperty", "_coconut_op_U3d_U2f_U3d", "_coconut_op_U2e_U26_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #2305 (line in Coconut source)
    "NoExpectedFailure",  #2310 (line in Coconut source)
    "recheck",  #2311 (line in Coconut source)
    "verboseCheck",  #2312 (line in Coconut source)
    "verboseCheckWith",  #2313 (line in Coconut source)
    "verboseCheckResult",  #2314 (line in Coconut source)
    "verboseCheckWithResult",  #2315 (line in Coconut source)
    "labelledExamples",  #2316 (line in Coconut source)
    "labelledExamplesWith",  #2317 (line in Coconut source)
    "quickCheckAll",  #2318 (line in Coconut source)
    "verboseCheckAll",  #2319 (line in Coconut source)
    "allProperties"]  #2320 (line in Coconut source)
