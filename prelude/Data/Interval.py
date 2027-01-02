#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc4a8845

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Interval.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Interval (the data-interval package): intervals of numbers, dates, or
whatever else has an order, whose ends can each be open, closed, or infinite.

    from prelude.Data.Interval import inf, intersection
    from prelude.Data.Interval import operator <=..<, operator <..<=, operator <=..<=, operator <!

    office_hours = 9 <=..< 17
    12 in office_hours                                  # True
    office_hours `intersection` (12 <..<= inf)          # 12 <..< 17
    (0 <=..< 1) <! (1 <=..< 2)                          # True: all are less than all
    (1 <=..<= 2) * (-1 <=..<= 3) + 1                    # -1 <=..<= 7

<=..<=, <=..<, <..<=, and <..< make them, from ends that are plain values or
Extended ones (inf and -inf). An interval with nothing in it is always empty.

Operators that end in ! compare all of an interval's points with all of
another's, and those that end in ? find out whether there are any two points
that compare like that (<??, ..., which find two such points, are in Haskell's
order: Just((x, y)) with x from the interval on the left).

An interval is a number too, if its ends are: what comes of a function or
operator is an interval that everything it could give is in. | is hull, and
& is intersection. Data.IntegerInterval has intervals of just integers, whose
ends are always closed, Data.IntervalSet unions of intervals, and
Data.IntervalMap.Lazy maps from them. All of the functions here that take an
interval work on an IntegerInterval.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import math as _math  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)
from fractions import Fraction as _Fraction  #32 (line in Coconut source)

from prelude.base.classes import fmap  #34 (line in Coconut source)
from prelude.base.classes import liftA2  #34 (line in Coconut source)
from prelude.base.deriving import deriving  #35 (line in Coconut source)
from prelude.base.deriving import Bounded  #35 (line in Coconut source)
from prelude.base.deriving import Enum  #35 (line in Coconut source)
from prelude.base.deriving import Ord  #35 (line in Coconut source)
from prelude.base.deriving import Read  #35 (line in Coconut source)
from prelude.base.deriving import readable_function  #35 (line in Coconut source)
from prelude.base.deriving import readable_infix_constructors  #35 (line in Coconut source)
from prelude.base.num import acos  #38 (line in Coconut source)
from prelude.base.num import acosh  #38 (line in Coconut source)
from prelude.base.num import asin  #38 (line in Coconut source)
from prelude.base.num import asinh  #38 (line in Coconut source)
from prelude.base.num import atan  #38 (line in Coconut source)
from prelude.base.num import atanh  #38 (line in Coconut source)
from prelude.base.num import cos  #38 (line in Coconut source)
from prelude.base.num import cosh  #38 (line in Coconut source)
from prelude.base.num import exp  #38 (line in Coconut source)
from prelude.base.num import FloatingNumber  #38 (line in Coconut source)
from prelude.base.num import log  #38 (line in Coconut source)
from prelude.base.num import sinh  #38 (line in Coconut source)
from prelude.base.num import sqrt  #38 (line in Coconut source)
from prelude.base.num import tan  #38 (line in Coconut source)
from prelude.base.num import tanh  #38 (line in Coconut source)
from prelude.base.read import lex  #55 (line in Coconut source)
from prelude.base.read import readsPrec  #55 (line in Coconut source)
from prelude.base.show import showPrec  #56 (line in Coconut source)
from prelude.base.types import Just  #57 (line in Coconut source)
from prelude.base.types import Maybe  #57 (line in Coconut source)
from prelude.base.types import Nothing  #57 (line in Coconut source)
from prelude.Data.Tuple import swap  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import extended  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import Extended  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import Finite  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import inf  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import isFinite  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import isInfinite  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import NegInf  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import PosInf  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import toRealFloat  #59 (line in Coconut source)
from prelude.Data.ExtendedReal import fromRealFloat  #59 (line in Coconut source)
from prelude.Data.IntervalRelation import After  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Before  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Contains  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import During  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Equal  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import FinishedBy  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Finishes  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import JustAfter  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import JustBefore  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import OverlappedBy  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Overlaps  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Relation  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import StartedBy  #63 (line in Coconut source)
from prelude.Data.IntervalRelation import Starts  #63 (line in Coconut source)




@deriving(Ord, Enum, Bounded, Read)  #105 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Boundary'))  #106 (line in Coconut source)
class _coconut_union_Boundary(_coconut.union_base):  #106 (line in Coconut source)
    """
    data Boundary = Open | Closed
    -- whether an interval has its end in it
    """  #110 (line in Coconut source)

    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Open], _coconut.typing.Type[Closed]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Boundary]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('Open', 'Closed')  #106 (line in Coconut source)
class Open(_coconut_union_Boundary, _coconut.collections.namedtuple("Open", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)


class Closed(_coconut_union_Boundary, _coconut.collections.namedtuple("Closed", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)



#: an end of an interval, and whether it's in it
if TYPE_CHECKING:  #106 (line in Coconut source)
    Boundary: _coconut.typing.TypeAlias = Open | Closed  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_Boundary.__union_variants__ = (Open, Closed)  #106 (line in Coconut source)
    _coconut_union_Boundary.__union__ = _coconut_union_Boundary  #106 (line in Coconut source)
    Boundary = _coconut_union_Boundary  #106 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #118 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    Bound = _coconut.TypeAliasType("Bound", '(_coconut.typing.Tuple[Extended[_coconut_typevar_A_0], Boundary])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    Bound = _coconut_type_alias('Bound', '(_coconut.typing.Tuple[Extended[_coconut_typevar_A_0], Boundary])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #118 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #121 (line in Coconut source)
class AnyInterval(FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_1]):  #121 (line in Coconut source)
    """
    What Interval and IntegerInterval share, which is everything that can be
    done with their ends and a way to make another one from its ends.
    """  #125 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)

    if T.TYPE_CHECKING:  #128 (line in Coconut source)
        @property  #129 (line in Coconut source)
        def lower(self) -> Bound[_coconut_typevar_A_1]:  #130 (line in Coconut source)
            ...  #130 (line in Coconut source)


        @property  #132 (line in Coconut source)
        def upper(self) -> Bound[_coconut_typevar_A_1]:  #133 (line in Coconut source)
            ...  #133 (line in Coconut source)


        def __contains__(self, x: T.Any) -> bool:  #135 (line in Coconut source)
            ...  #135 (line in Coconut source)


    def _with(self, lower: (_coconut.typing.Tuple[T.Any, Boundary]), upper: (_coconut.typing.Tuple[T.Any, Boundary])) -> T.Self:  #137 (line in Coconut source)
        """An interval of the same type with these ends."""  #138 (line in Coconut source)
        raise NotImplementedError  #139 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def _point(self, x: T.Any) -> AnyInterval[T.Any]:  #141 (line in Coconut source)
        """The interval of just x, for a plain value beside this one."""  #142 (line in Coconut source)
        return _coconut_tail_call_of(singleton)(x)  #143 (line in Coconut source)


    @_coconut_tco  #145 (line in Coconut source)
    def _real(self) -> Interval[_coconut_typevar_A_1]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(interval)(self.lower, self.upper)  #145 (line in Coconut source)


    def _pickup(self) -> Maybe[_coconut_typevar_A_1]:  #147 (line in Coconut source)
        raise NotImplementedError  #148 (line in Coconut source)


    def _touches(self, other: AnyInterval[_coconut_typevar_A_1]) -> bool:  #150 (line in Coconut source)
        """Whether there's nothing between two intervals that have nothing in common, where one ends and the other starts."""  #151 (line in Coconut source)
        raise NotImplementedError  #152 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #154 (line in Coconut source)
        low, op, high = (  #155 (line in Coconut source)
            showPrec(6, self.lower[0]), _operator_of(self), showPrec(6, self.upper[0]))  #156 (line in Coconut source)
        shown = "empty" if null(self) else f"{low} {op} {high}"  #158 (line in Coconut source)
        return lambda rest: (f"({shown})" if d > 5 and not null(self) else shown) + rest  #159 (line in Coconut source)

    # As a lattice:


    @_coconut_tco  #163 (line in Coconut source)
    def __or__(self, other: T.Any) -> T.Self:  #163 (line in Coconut source)
        return _coconut_tail_call_of(hull)(self, other)  #163 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __and__(self, other: T.Any) -> T.Self:  #165 (line in Coconut source)
        return _coconut_tail_call_of(intersection)(self, other)  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __bottom__(self) -> T.Self:  #167 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(*_nothing)  #167 (line in Coconut source)


    @_coconut_tco  #169 (line in Coconut source)
    def __top__(self) -> T.Self:  #169 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(*_everything)  #169 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #173 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #173 (line in Coconut source)
        return _coconut_tail_call_of(_combined)(self, other, lambda a, b: (  #173 (line in Coconut source)
            _sum(a.lower, b.lower), _sum(a.upper, b.upper)))  #174 (line in Coconut source)


    def __radd__(self, other: T.Any) -> T.Any:  #177 (line in Coconut source)
        return self + other  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call_of(_combined)(self, other, lambda a, b: (  #179 (line in Coconut source)
            _difference(a.lower, b.upper), _difference(a.upper, b.lower)))  #180 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> T.Any:  #183 (line in Coconut source)
        return self._point(other) - self  #183 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #185 (line in Coconut source)
        return _coconut_tail_call_of(_combined)(  #185 (line in Coconut source)
            self,  #186 (line in Coconut source)
            other,  #187 (line in Coconut source)
            lambda a, b: _extremes(  #188 (line in Coconut source)
                [_product(x, y) for x in (a.lower, a.upper) for y in (b.lower, b.upper)]))  #189 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> T.Any:  #193 (line in Coconut source)
        return self * other  #193 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #195 (line in Coconut source)
        a, b = (x._real() for x in _alike(self, other))  #196 (line in Coconut source)
        return a * _recip(_one_like(a, b), b)  #197 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> T.Any:  #199 (line in Coconut source)
        return singleton(other) / self  #199 (line in Coconut source)


    @_coconut_tco  #201 (line in Coconut source)
    def __neg__(self) -> T.Self:  #201 (line in Coconut source)
        (low, in1), (high, in2) = self.lower, self.upper  #202 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((-high, in2), (-low, in1))  #203 (line in Coconut source)


    def __abs__(self) -> T.Self:  #205 (line in Coconut source)
        positive = self._with((0, Closed()), (inf, Open()))  #206 (line in Coconut source)
        return (self & positive) | (-self & positive)  #207 (line in Coconut source)


    @_coconut_tco  #209 (line in Coconut source)
    def __signum__(self) -> T.Self:  #209 (line in Coconut source)
        return _coconut_tail_call_of(_hulls_like)(  #209 (line in Coconut source)
            self, [  #210 (line in Coconut source)
                self._point(x)  #212 (line in Coconut source)
                for x, part in (  #213 (line in Coconut source)
                    (0, (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 0)),  #214 (line in Coconut source)
                    (1, (_coconut_op_U3c_U2e_U2e_U3c)(0, inf)),  #215 (line in Coconut source)
                    (-1, (_coconut_op_U3c_U2e_U2e_U3c)(NegInf(), 0)))  #216 (line in Coconut source)
                if not null(self._real() & part)])  #218 (line in Coconut source)


    if TYPE_CHECKING:  #222 (line in Coconut source)
        @_coconut_tco  #222 (line in Coconut source)
        def __pow__(self, power: T.Any) -> T.Any:  #222 (line in Coconut source)
            """
        i ** n for an int is the powers of what's in i (which is less than i * i
        has in it, if some of it is negative), and otherwise it's Haskell's (**),
        for floats.
        """  #222 (line in Coconut source)

            if null(self):  #229 (line in Coconut source)
                return self  #229 (line in Coconut source)
            if power == 0:  #230 (line in Coconut source)
                _coconut_case_self_0 = _coconut_sentinel  #230 (line in Coconut source)
                return _coconut_case_self_0._point(1)  #230 (line in Coconut source)
            _coconut_case_item_0 = power  #231 (line in Coconut source)
            if _coconut.bool():  #231 (line in Coconut source)
                _coconut_case_self_1 = _coconut_sentinel  #231 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, int)  #231 (line in Coconut source)
                _coconut_case_n_0 = _coconut_case_item_0  #231 (line in Coconut source)
                if _coconut_case_n_0 < 0:  #231 (line in Coconut source)
                    return 1 / _coconut_case_self_1**-_coconut_case_n_0  #231 (line in Coconut source)
            _coconut_case_item_1 = power  #232 (line in Coconut source)
            if _coconut.bool():  #232 (line in Coconut source)
                _coconut_case_self_2 = _coconut_sentinel  #232 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, int)  #232 (line in Coconut source)
                _coconut_case_n_1 = _coconut_case_item_1  #232 (line in Coconut source)
                if _coconut_case_n_1 % 2:  #232 (line in Coconut source)
                    return mapMonotonic(lambda x: x**_coconut_case_n_1, _coconut_case_self_2)  #232 (line in Coconut source)
            if _coconut.isinstance(power, int):  #233 (line in Coconut source)
                _coconut_case_self_3 = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_case_n_2 = power  #233 (line in Coconut source)
                return mapMonotonic(lambda x: x**_coconut_case_n_2, abs(_coconut_case_self_3))  #233 (line in Coconut source)
            _coconut_case_self_4 = _coconut_sentinel  #234 (line in Coconut source)
            return _power(_coconut_case_self_4._real(), _alike(_coconut_case_self_4, power)[1]._real())  #234 (line in Coconut source)

    else:  #222 (line in Coconut source)
        @_coconut_tco  #222 (line in Coconut source)
        @_coconut_match_params('0 self, power', {"power": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #222 (line in Coconut source)
        def __pow__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
            """
        i ** n for an int is the powers of what's in i (which is less than i * i
        has in it, if some of it is negative), and otherwise it's Haskell's (**),
        for floats.
        """  #222 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #222 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #222 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
            if not _coconut_match_check_0:  #229 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #229 (line in Coconut source)
                    if not _coconut_match_kwargs:  #229 (line in Coconut source)
                        _coconut_match_check_0 = True  #229 (line in Coconut source)
                if _coconut_match_check_0:  #229 (line in Coconut source)
                    self = _coconut_match_set_name_self  #229 (line in Coconut source)
                    if null(self):  #229 (line in Coconut source)

                        return self  #229 (line in Coconut source)
                    else:  #229 (line in Coconut source)
                        _coconut_match_check_0 = False  #229 (line in Coconut source)

            if not _coconut_match_check_0:  #230 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                    if _coconut_match_args[1] == 0:  #230 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_0 = True  #230 (line in Coconut source)
                if _coconut_match_check_0:  #230 (line in Coconut source)
                    self = _coconut_match_set_name_self  #230 (line in Coconut source)

                    return _coconut_tail_call_of(self._point)(1)  #230 (line in Coconut source)

            if not _coconut_match_check_0:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #231 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #231 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #231 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, int):  #231 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_0 = True  #231 (line in Coconut source)
                if _coconut_match_check_0:  #231 (line in Coconut source)
                    self = _coconut_match_set_name_self  #231 (line in Coconut source)
                    n = _coconut_match_set_name_n  #231 (line in Coconut source)
                    if n < 0:  #231 (line in Coconut source)

                        return 1 / self**-n  #231 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut_match_check_0 = False  #231 (line in Coconut source)

            if not _coconut_match_check_0:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #232 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #232 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #232 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, int):  #232 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
                if _coconut_match_check_0:  #232 (line in Coconut source)
                    self = _coconut_match_set_name_self  #232 (line in Coconut source)
                    n = _coconut_match_set_name_n  #232 (line in Coconut source)
                    if n % 2:  #232 (line in Coconut source)

                        return _coconut_tail_call_of(mapMonotonic)(lambda x: x**n, self)  #232 (line in Coconut source)
                    else:  #232 (line in Coconut source)
                        _coconut_match_check_0 = False  #232 (line in Coconut source)

            if not _coconut_match_check_0:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #233 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #233 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_4  #233 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_5, int):  #233 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_0 = True  #233 (line in Coconut source)
                if _coconut_match_check_0:  #233 (line in Coconut source)
                    self = _coconut_match_set_name_self  #233 (line in Coconut source)
                    n = _coconut_match_set_name_n  #233 (line in Coconut source)

                    return _coconut_tail_call_of(mapMonotonic)(lambda x: x**n, abs(self))  #233 (line in Coconut source)

            if not _coconut_match_check_0:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("power" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #234 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("power")  #234 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #234 (line in Coconut source)
                    _coconut_match_set_name_power = _coconut_match_temp_7  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_0 = True  #234 (line in Coconut source)
                if _coconut_match_check_0:  #234 (line in Coconut source)
                    self = _coconut_match_set_name_self  #234 (line in Coconut source)
                    power = _coconut_match_set_name_power  #234 (line in Coconut source)

                    return _coconut_tail_call_of(_power)(self._real(), _alike(self, power)[1]._real())  #234 (line in Coconut source)


            if _coconut_match_check_0 is False:  #222 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pow__', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




    def __rpow__(self, base: T.Any) -> T.Any:  #236 (line in Coconut source)
        return self._point(base)**self  #236 (line in Coconut source)

    # Floating's functions:


    def __exp__(self) -> Interval[float]:  #240 (line in Coconut source)
        return _increasing(exp, self) & ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __log__(self) -> Interval[float]:  #242 (line in Coconut source)
        positive = self._real() & ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))  #243 (line in Coconut source)
        if not null(positive):  #247 (line in Coconut source)
            return _coconut_tail_call_of(interval)(*(  #244 (line in Coconut source)
                (NegInf(), Open()) if end == 0 else (fmap(log, end), closed)  #245 (line in Coconut source)
                for end, closed in (positive.lower, positive.upper)))  #246 (line in Coconut source)
        return empty  #247 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def __sqrt__(self) -> Interval[float]:  #249 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(  #249 (line in Coconut source)
            sqrt, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)))  #250 (line in Coconut source)


    @_coconut_tco  #253 (line in Coconut source)
    def __sin__(self) -> Interval[float]:  #253 (line in Coconut source)
        return _coconut_tail_call_of(cos)(_math.pi / 2 - self._real())  #253 (line in Coconut source)


    @_coconut_tco  #255 (line in Coconut source)
    def __cos__(self) -> Interval[float]:  #255 (line in Coconut source)
        return _coconut_tail_call_of(_cos)(self._real())  #255 (line in Coconut source)


    @_coconut_tco  #257 (line in Coconut source)
    def __tan__(self) -> Interval[float]:  #257 (line in Coconut source)
        return _coconut_tail_call_of(_tan)(self._real())  #257 (line in Coconut source)


    @_coconut_tco  #259 (line in Coconut source)
    def __asin__(self) -> Interval[float]:  #259 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(  #259 (line in Coconut source)
            asin, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)))  #260 (line in Coconut source)


    @_coconut_tco  #263 (line in Coconut source)
    def __acos__(self) -> Interval[float]:  #263 (line in Coconut source)
        return _coconut_tail_call_of(mapAntiMonotonic)(  #263 (line in Coconut source)
            acos, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)))  #264 (line in Coconut source)


    @_coconut_tco  #267 (line in Coconut source)
    def __atan__(self) -> Interval[float]:  #267 (line in Coconut source)
        low, high = fmap(atan, self.lower[0]), fmap(atan, self.upper[0])  #268 (line in Coconut source)
        if not null(self):  #272 (line in Coconut source)
            return _coconut_tail_call_of(interval)(  #269 (line in Coconut source)
                (-_math.pi / 2, Closed()) if isInfinite(low) else (low, self.lower[1]),  #270 (line in Coconut source)
                (_math.pi / 2, Closed()) if isInfinite(high) else (high, self.upper[1]))  #271 (line in Coconut source)
        return empty  #272 (line in Coconut source)


    @_coconut_tco  #274 (line in Coconut source)
    def __sinh__(self) -> Interval[float]:  #274 (line in Coconut source)
        return _coconut_tail_call_of(_increasing)(sinh, self)  #274 (line in Coconut source)


    @_coconut_tco  #276 (line in Coconut source)
    def __cosh__(self) -> Interval[float]:  #276 (line in Coconut source)
        return _coconut_tail_call_of(_increasing)(cosh, abs(self))  #276 (line in Coconut source)


    def __tanh__(self) -> Interval[float]:  #278 (line in Coconut source)
        return mapMonotonic(tanh, self._real()) & ((_coconut_op_U3c_U2e_U2e_U3c)(-1, 1))  #278 (line in Coconut source)


    @_coconut_tco  #282 (line in Coconut source)
    def __asinh__(self) -> Interval[float]:  #282 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(asinh, self._real())  #282 (line in Coconut source)


    @_coconut_tco  #284 (line in Coconut source)
    def __acosh__(self) -> Interval[float]:  #284 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(  #284 (line in Coconut source)
            acosh, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)))  #285 (line in Coconut source)


    @_coconut_tco  #288 (line in Coconut source)
    def __atanh__(self) -> Interval[float]:  #288 (line in Coconut source)
        inside = self._real() & ((_coconut_op_U3c_U2e_U2e_U3c)(-1, 1))  #289 (line in Coconut source)
        if not null(inside):  #293 (line in Coconut source)
            return _coconut_tail_call_of(interval)(*(  #290 (line in Coconut source)
                (end * inf, Open()) if abs(end) == 1 else (fmap(atanh, end), closed)  #291 (line in Coconut source)
                for end, closed in (inside.lower, inside.upper)))  #292 (line in Coconut source)
        return empty  #293 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #290 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #290 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #297 (line in Coconut source)
if TYPE_CHECKING:  #297 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.data_own.contains, _coconut.typing.Tuple['Bound[_coconut_typevar_A_2]', 'Bound[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #297 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #297 (line in Coconut source)
        def __new__(cls, lower: 'Bound[_coconut_typevar_A_2]', upper: 'Bound[_coconut_typevar_A_2]'):  #297 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #297 (line in Coconut source)
        @_coconut.property  #297 (line in Coconut source)
        def lower(self) -> 'Bound[_coconut_typevar_A_2]':  #297 (line in Coconut source)
            raise _coconut.NotImplementedError()  #297 (line in Coconut source)
        @_coconut.property  #297 (line in Coconut source)
        def upper(self) -> 'Bound[_coconut_typevar_A_2]':  #297 (line in Coconut source)
            raise _coconut.NotImplementedError()  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.NamedTuple("Interval", [("lower", 'Bound[_coconut_typevar_A_2]'), ("upper", 'Bound[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #297 (line in Coconut source)
        __slots__ = ()  #297 (line in Coconut source)
@deriving(Ord)  #296 (line in Coconut source)
class Interval(_coconut_data_fields_Interval[_coconut_typevar_A_2], AnyInterval[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #297 (line in Coconut source)
    """
    An interval, made by interval, the operators, whole, empty, or singleton
    (rather than from this, which doesn't check its ends).
    """  #301 (line in Coconut source)

    # (tuple's come before a base class's)
    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #297 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        lower: Bound[_coconut_typevar_A_2]  #297 (line in Coconut source)
        upper: Bound[_coconut_typevar_A_2]  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #297 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #297 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #297 (line in Coconut source)
        __iter_getitem__ = None  #297 (line in Coconut source)

    @_coconut_tco  #304 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #304 (line in Coconut source)
        return _coconut_tail_call_of(member)(x, self)  #304 (line in Coconut source)


    @_coconut_tco  #306 (line in Coconut source)
    def __repr__(self) -> str:  #306 (line in Coconut source)
        return _coconut_tail_call_of(_python)(self)  #306 (line in Coconut source)


    @_coconut_tco  #308 (line in Coconut source)
    def _with(self, lower: (_coconut.typing.Tuple[T.Any, Boundary]), upper: (_coconut.typing.Tuple[T.Any, Boundary])) -> T.Self:  #308 (line in Coconut source)
        return _coconut_tail_call_of(interval)(lower, upper)  # type: ignore  #309 (line in Coconut source)


    def _real(self) -> Interval[_coconut_typevar_A_2]:  #311 (line in Coconut source)
        return self  #311 (line in Coconut source)


    @staticmethod  #313 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Interval[T.Any], str])]:  #314 (line in Coconut source)
        return [(empty, rest) for token, rest in lex(s) if token == "empty"] or [  #315 (line in Coconut source)
            (i, rest) for i, rest in readsPrec(d, s) if (isinstance)(i, Interval)]  #316 (line in Coconut source)


    @_coconut_tco  #319 (line in Coconut source)
    def _pickup(self) -> Maybe[T.Any]:  #319 (line in Coconut source)
        (low, in1), (high, in2) = self.lower, self.upper  #320 (line in Coconut source)
        if null(self):  #321 (line in Coconut source)
            return _coconut_tail_call_of(Nothing)()  #322 (line in Coconut source)
        _coconut_case_match_to_0 = (low, high)  #323 (line in Coconut source)
        if not TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_temp_9 = _coconut_sentinel  #324 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #324 (line in Coconut source)
        if not TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #324 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #324 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #324 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #324 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #324 (line in Coconut source)
                x = _coconut.unmatched  #324 (line in Coconut source)
                y = _coconut.unmatched  #324 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #324 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #324 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_0[1]  #324 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))) and (_coconut.isinstance(_coconut_match_temp_11, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #324 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_10, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_11, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #324 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #324 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #324 (line in Coconut source)
            if _coconut_case_match_check_0:  #324 (line in Coconut source)
                x = _coconut_match_set_name_x  #324 (line in Coconut source)
                y = _coconut_match_set_name_y  #324 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #324 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #324 (line in Coconut source)
            middle: T.Any = x if x == y else x + (y - x) / 2  # type: ignore  #325 (line in Coconut source)
            return _coconut_tail_call_of(Just)(middle)  #326 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #327 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #327 (line in Coconut source)
                if TYPE_CHECKING:  #327 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #327 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #327 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #327 (line in Coconut source)
                    x = _coconut.unmatched  #327 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #327 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #327 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #327 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Finite, 'Finite', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #327 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #327 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #327 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #327 (line in Coconut source)
                if _coconut_case_match_check_0:  #327 (line in Coconut source)
                    x = _coconut_match_set_name_x  #327 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #327 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #327 (line in Coconut source)
                return _coconut_tail_call_of(Just)(x if in1 == Closed() else x + 1)  # type: ignore  #328 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #329 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #329 (line in Coconut source)
                if TYPE_CHECKING:  #329 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #329 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0[0], _coconut.unhandled_data_type(Finite, 1)[0] or Finite)  #329 (line in Coconut source)
                    _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #329 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #329 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #329 (line in Coconut source)
                    y = _coconut.unmatched  #329 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #329 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_case_match_to_0[1]  #329 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_14 or _coconut.isinstance(_coconut_match_temp_14, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #329 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Finite, 'Finite', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #329 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_15[0]  #329 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #329 (line in Coconut source)
                if _coconut_case_match_check_0:  #329 (line in Coconut source)
                    y = _coconut_match_set_name_y  #329 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #329 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #329 (line in Coconut source)
                return _coconut_tail_call_of(Just)(y if in2 == Closed() else y - 1)  # type: ignore  #330 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #331 (line in Coconut source)
            return _coconut_tail_call_of(Just)(0)  #332 (line in Coconut source)


    def _touches(self, other: AnyInterval[_coconut_typevar_A_2]) -> bool:  #334 (line in Coconut source)
        return any(  #334 (line in Coconut source)
            (x == y and Closed() in (in1, in2)  #335 (line in Coconut source)
            for (x, in1), (y, in2) in (  #336 (line in Coconut source)
                (self.lower, other.upper), (self.upper, other.lower))))  #337 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #334 (line in Coconut source)

_nothing: (_coconut.typing.Tuple[T.Any, T.Any]) = ((PosInf(), Open()), (NegInf(), Open()))  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)
_everything: (_coconut.typing.Tuple[T.Any, T.Any]) = ((NegInf(), Open()), (PosInf(), Open()))  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)


# Making intervals:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def interval(  #349 (line in Coconut source)
    lower: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_3], _coconut_typevar_A_3], Boundary]),  #350 (line in Coconut source)
    upper: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_3], _coconut_typevar_A_3], Boundary])  #351 (line in Coconut source)
    ) -> Interval[_coconut_typevar_A_3]:  #352 (line in Coconut source)
    """
    interval :: Ord r
             => (Extended r, Boundary)  -- lower bound and whether it is included
             -> (Extended r, Boundary)  -- upper bound and whether it is included
             -> Interval r
    """  #358 (line in Coconut source)
    low, high = extended(lower[0]), extended(upper[0])  #359 (line in Coconut source)
    in1 = lower[1] if isFinite(low) else Open()  #360 (line in Coconut source)
    in2 = upper[1] if isFinite(high) else Open()  #361 (line in Coconut source)
    if low < high or (low == high and in1 == in2 == Closed()):  #364 (line in Coconut source)
        return _coconut_tail_call_of(Interval)((low, in1), (high, in2))  #363 (line in Coconut source)
    return empty  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #349 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def fromUnorderedBounds(  #369 (line in Coconut source)
    p: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_4], _coconut_typevar_A_4], Boundary]),  #370 (line in Coconut source)
    q: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_4], _coconut_typevar_A_4], Boundary])  #371 (line in Coconut source)
    ) -> Interval[_coconut_typevar_A_4]:  #372 (line in Coconut source)
    """
    fromUnorderedBounds :: Ord r
                        => (Extended r, Boundary) -> (Extended r, Boundary) -> Interval r
    -- interval, for two ends in either order
    """  #377 (line in Coconut source)
    if extended(p[0]) <= extended(q[0]):  #378 (line in Coconut source)
        return _coconut_tail_call_of(interval)(p, q)  #378 (line in Coconut source)
    return _coconut_tail_call_of(interval)(q, p)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromUnorderedBounds)  #369 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #385 (line in Coconut source)
def closed(low: _coconut.typing.Union[Extended[_coconut_typevar_A_5], _coconut_typevar_A_5], high: _coconut.typing.Union[Extended[_coconut_typevar_A_5], _coconut_typevar_A_5]) -> Interval[_coconut_typevar_A_5]:  #381 (line in Coconut source)
    """
    closed, (<=..<=) :: Ord r => Extended r -> Extended r -> Interval r
    -- [low, high]
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Closed()), (high, Closed()))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closed)  #381 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def closedOpen(low: _coconut.typing.Union[Extended[_coconut_typevar_A_6], _coconut_typevar_A_6], high: _coconut.typing.Union[Extended[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Interval[_coconut_typevar_A_6]:  #389 (line in Coconut source)
    """
    closedOpen, (<=..<) :: Ord r => Extended r -> Extended r -> Interval r
    -- [low, high)
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Closed()), (high, Open()))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closedOpen)  #389 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def openClosed(low: _coconut.typing.Union[Extended[_coconut_typevar_A_7], _coconut_typevar_A_7], high: _coconut.typing.Union[Extended[_coconut_typevar_A_7], _coconut_typevar_A_7]) -> Interval[_coconut_typevar_A_7]:  #397 (line in Coconut source)
    """
    openClosed, (<..<=) :: Ord r => Extended r -> Extended r -> Interval r
    -- (low, high]
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Open()), (high, Closed()))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClosed)  #397 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def open(low: _coconut.typing.Union[Extended[_coconut_typevar_A_8], _coconut_typevar_A_8], high: _coconut.typing.Union[Extended[_coconut_typevar_A_8], _coconut_typevar_A_8]) -> Interval[_coconut_typevar_A_8]:  #405 (line in Coconut source)
    """
    open, (<..<) :: Ord r => Extended r -> Extended r -> Interval r
    -- (low, high)
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Open()), (high, Open()))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(open)  #405 (line in Coconut source)


_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d = closed  #413 (line in Coconut source)
_coconut_op_U3c_U3d_U2e_U2e_U3c = closedOpen  #414 (line in Coconut source)
_coconut_op_U3c_U2e_U2e_U3c_U3d = openClosed  #415 (line in Coconut source)
_coconut_op_U3c_U2e_U2e_U3c = open  #416 (line in Coconut source)


#: empty :: Ord r => Interval r
empty: Interval[T.Any] = Interval(*_nothing)  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)

#: whole :: Ord r => Interval r
whole: Interval[T.Any] = Interval(*_everything)  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #426 (line in Coconut source)

@_coconut_tco  #429 (line in Coconut source)
def singleton(x: _coconut_typevar_A_9) -> Interval[_coconut_typevar_A_9]:  #426 (line in Coconut source)
    """
    singleton :: Ord r => r -> Interval r
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(x, x)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #426 (line in Coconut source)


def _operator_of(i: AnyInterval[T.Any]) -> str:  #433 (line in Coconut source)
    return f"<{('=' if i.lower[1] == Closed() else '')}..<{('=' if i.upper[1] == Closed() else '')}"  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator_of)  #433 (line in Coconut source)


readable_function(interval, 2)  #437 (line in Coconut source)
readable_infix_constructors.update({"<=..<=": (5, closed), "<=..<": (5, closedOpen), "<..<=": (5, openClosed), "<..<": (5, open)})  # NOQA (what `read` knows about)  #438 (line in Coconut source)


def _python(i: AnyInterval[T.Any]) -> str:  #446 (line in Coconut source)
    """An interval as the operator that makes it from plain values."""  #447 (line in Coconut source)
    low, high = ("-inf" if x == NegInf() else "inf" if x == inf else repr(x.x) for x in (i.lower[0], i.upper[0]))  # type: ignore  #448 (line in Coconut source)
    return "empty" if null(i) else f"{low} {_operator_of(i)} {high}"  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python)  #446 (line in Coconut source)


def _alike(a: T.Any, b: T.Any) -> (_coconut.typing.Tuple[AnyInterval[T.Any], AnyInterval[T.Any]]):  #455 (line in Coconut source)
    """a and b as intervals of the same type, if either of them is one."""  #456 (line in Coconut source)
    x = a if (_coconut.isinstance)(a, AnyInterval) else b._point(a)  #457 (line in Coconut source)
    y = b if (_coconut.isinstance)(b, AnyInterval) else x._point(b)  #458 (line in Coconut source)
    return (x, y) if type(x) is type(y) else (x._real(), y._real())  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alike)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _combined(a: T.Any, b: T.Any, ends: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #462 (line in Coconut source)
    """The interval with the ends that ends gives for a and b, unless one of them is empty."""  #463 (line in Coconut source)
    x, y = _alike(a, b)  #464 (line in Coconut source)
    return _coconut_tail_call_of(x._with)(*(_nothing if null(x) or null(y) else ends(x, y)))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #462 (line in Coconut source)


def _sum(p: Bound[T.Any], q: Bound[T.Any]) -> Bound[T.Any]:  #468 (line in Coconut source)
    return (p[0] + q[0], min(p[1], q[1]))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum)  #468 (line in Coconut source)


def _difference(p: Bound[T.Any], q: Bound[T.Any]) -> Bound[T.Any]:  #473 (line in Coconut source)
    return (p[0] - q[0], min(p[1], q[1]))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_difference)  #473 (line in Coconut source)


if TYPE_CHECKING:  #478 (line in Coconut source)
    def _product(p: Bound[T.Any], q: Bound[T.Any]) -> Bound[T.Any]:  #478 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #478 (line in Coconut source)
            if _coconut.isinstance(p, _coconut.tuple) and _coconut.len(p) == 2:  #478 (line in Coconut source)
                if _coconut.isinstance(q, _coconut.tuple) and _coconut.len(q) == 2:  #478 (line in Coconut source)
                    pass  #478 (line in Coconut source)
                else:  #478 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(q, q if not _coconut.isinstance(q, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #478 (line in Coconut source)
            else:  #478 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(p, p if not _coconut.isinstance(p, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #478 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((p,)))  #480 (line in Coconut source)
        _coconut_case_item_2 = p  #480 (line in Coconut source)
        if _coconut.bool():  #480 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #480 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #480 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #480 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Closed)  #480 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #480 (line in Coconut source)
            _coconut_case_p_0 = _coconut_case_item_2  #480 (line in Coconut source)
            if _coconut_case_x_0 == 0:  #480 (line in Coconut source)
                return _coconut_case_p_0  #480 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((q,)))  #481 (line in Coconut source)
        _coconut_case_item_4 = q  #481 (line in Coconut source)
        if _coconut.bool():  #481 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #481 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #481 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Closed)  #481 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            _coconut_case_q_0 = _coconut_case_item_4  #481 (line in Coconut source)
            if _coconut_case_y_0 == 0:  #481 (line in Coconut source)
                return _coconut_case_q_0  #481 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((p,)))  #482 (line in Coconut source)
        _coconut_case_item_6 = p  #482 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((q,)))  #482 (line in Coconut source)
        _coconut_case_item_7 = q  #482 (line in Coconut source)
        if _coconut.bool():  #482 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #482 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #482 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #482 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #482 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #482 (line in Coconut source)
            in1 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #482 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #482 (line in Coconut source)
            in2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #482 (line in Coconut source)
            return (_coconut_case_x_1 * _coconut_case_y_1, min(in1, in2))  #482 (line in Coconut source)


        raise _coconut.NotImplementedError  #478 (line in Coconut source)
else:  #478 (line in Coconut source)
    @_coconut_match_params('0 p, q', {"p": 'Bound[T.Any]', "q": 'Bound[T.Any]', "return": 'Bound[T.Any]'})  #478 (line in Coconut source)
    def _product(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #478 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #478 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #478 (line in Coconut source)
        if not _coconut_match_check_1:  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #480 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #480 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #480 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #480 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #480 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16[1]  #480 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Closed):  #480 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, Closed, 'Closed', 0)  #480 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #480 (line in Coconut source)
                            if not _coconut_match_kwargs:  #480 (line in Coconut source)
                                _coconut_match_check_1 = True  #480 (line in Coconut source)
            if _coconut_match_check_1:  #480 (line in Coconut source)
                p = _coconut_match_set_name_p  #480 (line in Coconut source)
                x = _coconut_match_set_name_x  #480 (line in Coconut source)
                if x == 0:  #480 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #480 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, Closed()) as p, _ if x == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)

                    return p  #480 (line in Coconut source)
                else:  #480 (line in Coconut source)
                    _coconut_match_check_1 = False  #480 (line in Coconut source)

        if not _coconut_match_check_1:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #481 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #481 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_19  #481 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_19[0]  #481 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[1]  #481 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Closed):  #481 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Closed, 'Closed', 0)  #481 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #481 (line in Coconut source)
                            if not _coconut_match_kwargs:  #481 (line in Coconut source)
                                _coconut_match_check_1 = True  #481 (line in Coconut source)
            if _coconut_match_check_1:  #481 (line in Coconut source)
                q = _coconut_match_set_name_q  #481 (line in Coconut source)
                y = _coconut_match_set_name_y  #481 (line in Coconut source)
                if y == 0:  #481 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #481 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (y, Closed()) as q if y == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)

                    return q  #481 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    _coconut_match_check_1 = False  #481 (line in Coconut source)

        if not _coconut_match_check_1:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 2:  #482 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #482 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #482 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2) and ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2):  #482 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22[0]  #482 (line in Coconut source)
                    _coconut_match_set_name_in1 = _coconut_match_temp_22[1]  #482 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_23[0]  #482 (line in Coconut source)
                    _coconut_match_set_name_in2 = _coconut_match_temp_23[1]  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_1 = True  #482 (line in Coconut source)
            if _coconut_match_check_1:  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)
                in1 = _coconut_match_set_name_in1  #482 (line in Coconut source)
                y = _coconut_match_set_name_y  #482 (line in Coconut source)
                in2 = _coconut_match_set_name_in2  #482 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #482 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, in1), (y, in2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)

                return (x * y, min(in1, in2))  #482 (line in Coconut source)



        if _coconut_match_check_1 is False:  #478 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _product', _coconut_match_args, _coconut_match_kwargs)  #478 (line in Coconut source)




@_coconut_tco  #485 (line in Coconut source)
def _one_like(*intervals: Interval[T.Any]) -> T.Any:  #485 (line in Coconut source)
    """1, as a fraction if any of the ends are, so that what it's divided by gives one too."""  #486 (line in Coconut source)
    ends = [  #487 (line in Coconut source)
        x.x for i in intervals for x, _ in (i.lower, i.upper) if (isinstance)(x, Finite)]  #488 (line in Coconut source)
    if any(((isinstance)(x, _Fraction) for x in ends)):  #490 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(1)  #490 (line in Coconut source)
    return 1  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_like)  #485 (line in Coconut source)


if TYPE_CHECKING:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def _recip(one: T.Any, i: Interval[T.Any]) -> Interval[T.Any]:  #493 (line in Coconut source)
        """The interval of one / x for all x in an interval."""  #493 (line in Coconut source)

        if null(i) or i == singleton(0):  #496 (line in Coconut source)
            return empty  #496 (line in Coconut source)
        _coconut_case_i_0 = _coconut_sentinel  #497 (line in Coconut source)
        if _coconut_case_i_0.lower[0] < 0 < _coconut_case_i_0.upper[0]:  #497 (line in Coconut source)
            return whole  #497 (line in Coconut source)
        _coconut_case_i_1 = _coconut_sentinel  #498 (line in Coconut source)
        return interval(*_extremes([  #498 (line in Coconut source)
            (infinity, Open()) if end[0] == 0 else (one / end[0], end[1])  #499 (line in Coconut source)
            for end, infinity in ((_coconut_case_i_1.lower, inf), (_coconut_case_i_1.upper, NegInf()))]))  #500 (line in Coconut source)


else:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    @_coconut_match_params('0 one, i', {"one": 'T.Any', "i": 'Interval[T.Any]', "return": 'Interval[T.Any]'})  #493 (line in Coconut source)
    def _recip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)
        """The interval of one / x for all x in an interval."""  #493 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #493 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #493 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #493 (line in Coconut source)
        if not _coconut_match_check_2:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #496 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_24  #496 (line in Coconut source)
                if not _coconut_match_kwargs:  #496 (line in Coconut source)
                    _coconut_match_check_2 = True  #496 (line in Coconut source)
            if _coconut_match_check_2:  #496 (line in Coconut source)
                i = _coconut_match_set_name_i  #496 (line in Coconut source)
                if null(i) or i == singleton(0):  #496 (line in Coconut source)

                    return empty  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut_match_check_2 = False  #496 (line in Coconut source)

        if not _coconut_match_check_2:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #497 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_25  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_2 = True  #497 (line in Coconut source)
            if _coconut_match_check_2:  #497 (line in Coconut source)
                i = _coconut_match_set_name_i  #497 (line in Coconut source)
                if i.lower[0] < 0 < i.upper[0]:  #497 (line in Coconut source)

                    return whole  #497 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_2 = False  #497 (line in Coconut source)

        if not _coconut_match_check_2:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #498 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #498 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_26  #498 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_27  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_2 = True  #498 (line in Coconut source)
            if _coconut_match_check_2:  #498 (line in Coconut source)
                one = _coconut_match_set_name_one  #498 (line in Coconut source)
                i = _coconut_match_set_name_i  #498 (line in Coconut source)

                return _coconut_tail_call_of(interval)(*_extremes([  #498 (line in Coconut source)
                    (infinity, Open()) if end[0] == 0 else (one / end[0], end[1])  #499 (line in Coconut source)
                    for end, infinity in ((i.lower, inf), (i.upper, NegInf()))]))  #500 (line in Coconut source)



        if _coconut_match_check_2 is False:  #493 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recip', _coconut_match_args, _coconut_match_kwargs)  #493 (line in Coconut source)




def _low_order(p: Bound[T.Any]) -> (_coconut.typing.Tuple[Extended[T.Any], bool]):  #504 (line in Coconut source)
    """What lower ends are ordered by: a closed one is less than an open one."""  #505 (line in Coconut source)
    return (p[0], p[1] == Open())  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_order)  #504 (line in Coconut source)


def _extremes(ends: _coconut.typing.Sequence[Bound[T.Any]]) -> (_coconut.typing.Tuple[Bound[T.Any], Bound[T.Any]]):  #509 (line in Coconut source)
    return (min(ends, key=_low_order), max(ends))  #510 (line in Coconut source)


# What's in them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #509 (line in Coconut source)


def null(i: AnyInterval[T.Any]) -> bool:  #517 (line in Coconut source)
    """
    null :: Ord r => Interval r -> Bool
    """  #520 (line in Coconut source)
    return i.lower[0] > i.upper[0]  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #517 (line in Coconut source)


def isSingleton(i: AnyInterval[T.Any]) -> bool:  #524 (line in Coconut source)
    """
    isSingleton :: Ord r => Interval r -> Bool
    """  #527 (line in Coconut source)
    return i.lower[0] == i.upper[0]  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSingleton)  #524 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #535 (line in Coconut source)
def extractSingleton(i: AnyInterval[_coconut_typevar_A_10]) -> Maybe[_coconut_typevar_A_10]:  #531 (line in Coconut source)
    """
    extractSingleton :: Ord r => Interval r -> Maybe r
    -- the only thing in it, if there's just one
    """  #535 (line in Coconut source)
    if isSingleton(i):  # type: ignore  #536 (line in Coconut source)
        return _coconut_tail_call_of(Just)(i.lower[0].x)  # type: ignore  #536 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  # type: ignore  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractSingleton)  #531 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #539 (line in Coconut source)

def member(x: _coconut_typevar_A_11, i: AnyInterval[_coconut_typevar_A_11]) -> bool:  #539 (line in Coconut source)
    """
    member :: Ord r => r -> Interval r -> Bool
    -- (also written x in i)
    """  #543 (line in Coconut source)
    (low, in1), (high, in2) = i.lower, i.upper  #544 (line in Coconut source)
    return (  #545 (line in Coconut source)
        (low < x or (in1 == Closed() and low == x))  #546 (line in Coconut source)
        and (high > x or (in2 == Closed() and high == x)))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #539 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #551 (line in Coconut source)

def notMember(x: _coconut_typevar_A_12, i: AnyInterval[_coconut_typevar_A_12]) -> bool:  #551 (line in Coconut source)
    """
    notMember :: Ord r => r -> Interval r -> Bool
    """  #554 (line in Coconut source)
    return not member(x, i)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #551 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #558 (line in Coconut source)

def isSubsetOf(i: AnyInterval[_coconut_typevar_A_13], j: AnyInterval[_coconut_typevar_A_13]) -> bool:  #558 (line in Coconut source)
    """
    isSubsetOf :: Ord r => Interval r -> Interval r -> Bool
    """  #561 (line in Coconut source)
    return _low_order(i.lower) >= _low_order(j.lower) and i.upper <= j.upper  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #558 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #565 (line in Coconut source)

@_coconut_tco  #568 (line in Coconut source)
def isProperSubsetOf(i: AnyInterval[_coconut_typevar_A_14], j: AnyInterval[_coconut_typevar_A_14]) -> bool:  #565 (line in Coconut source)
    """
    isProperSubsetOf :: Ord r => Interval r -> Interval r -> Bool
    """  #568 (line in Coconut source)
    if TYPE_CHECKING:  #569 (line in Coconut source)
        return i != j and isSubsetOf(i, j)  #569 (line in Coconut source)
    else:  #569 (line in Coconut source)
        _coconut_tail_operand_0 = i != j  #569 (line in Coconut source)
        if not _coconut_tail_operand_0:  #569 (line in Coconut source)
            return _coconut_tail_operand_0  #569 (line in Coconut source)
        return _coconut_tail_call_of(isSubsetOf)(i, j)  #569 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #565 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #572 (line in Coconut source)

@_coconut_tco  #576 (line in Coconut source)
def isConnected(i: AnyInterval[_coconut_typevar_A_15], j: AnyInterval[_coconut_typevar_A_15]) -> bool:  #572 (line in Coconut source)
    """
    isConnected :: Ord r => Interval r -> Interval r -> Bool
    -- whether their union is an interval
    """  #576 (line in Coconut source)
    if TYPE_CHECKING:  #577 (line in Coconut source)
        return null(i) or null(j) or someEQ(i, j) or i._touches(j)  #577 (line in Coconut source)
    else:  #577 (line in Coconut source)
        _coconut_tail_operand_1 = null(i)  #577 (line in Coconut source)
        if _coconut_tail_operand_1:  #577 (line in Coconut source)
            return _coconut_tail_operand_1  #577 (line in Coconut source)
        _coconut_tail_operand_1 = null(j)  #577 (line in Coconut source)
        if _coconut_tail_operand_1:  #577 (line in Coconut source)
            return _coconut_tail_operand_1  #577 (line in Coconut source)
        _coconut_tail_operand_1 = someEQ(i, j)  #577 (line in Coconut source)
        if _coconut_tail_operand_1:  #577 (line in Coconut source)
            return _coconut_tail_operand_1  #577 (line in Coconut source)
        return _coconut_tail_call_of(i._touches)(j)  #577 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConnected)  #572 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #580 (line in Coconut source)

def lowerBound(i: AnyInterval[_coconut_typevar_A_16]) -> Extended[_coconut_typevar_A_16]:  #580 (line in Coconut source)
    """
    lowerBound :: Interval r -> Extended r
    -- (of an empty one, it's PosInf)
    """  #584 (line in Coconut source)
    return i.lower[0]  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBound)  #580 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #588 (line in Coconut source)

def upperBound(i: AnyInterval[_coconut_typevar_A_17]) -> Extended[_coconut_typevar_A_17]:  #588 (line in Coconut source)
    """
    upperBound :: Interval r -> Extended r
    """  #591 (line in Coconut source)
    return i.upper[0]  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBound)  #588 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #595 (line in Coconut source)

def lowerBound_(i: AnyInterval[_coconut_typevar_A_18]) -> Bound[_coconut_typevar_A_18]:  #595 (line in Coconut source)
    """
    lowerBound' :: Interval r -> (Extended r, Boundary)
    -- the lower bound, and whether it's in the interval
    """  #599 (line in Coconut source)
    return i.lower  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBound_)  #595 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #603 (line in Coconut source)

def upperBound_(i: AnyInterval[_coconut_typevar_A_19]) -> Bound[_coconut_typevar_A_19]:  #603 (line in Coconut source)
    """
    upperBound' :: Interval r -> (Extended r, Boundary)
    """  #606 (line in Coconut source)
    return i.upper  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBound_)  #603 (line in Coconut source)


if TYPE_CHECKING:  #610 (line in Coconut source)
    def width(i: AnyInterval[T.Any]) -> T.Any:  #610 (line in Coconut source)
        """
    width :: (Num r, Ord r) => Interval r -> r
    -- upper bound minus lower bound, which is an error for an unbounded one
    """  #610 (line in Coconut source)

        if null(i):  #616 (line in Coconut source)
            return 0  #616 (line in Coconut source)
        _coconut_case_i_2 = _coconut_sentinel  #617 (line in Coconut source)
        _coconut_case_match_to_1 = (_coconut_case_i_2.lower[0], _coconut_case_i_2.upper[0])  #618 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #619 (line in Coconut source)
        if TYPE_CHECKING:  #619 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #619 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #619 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #619 (line in Coconut source)
            x = _coconut.unmatched  #619 (line in Coconut source)
            y = _coconut.unmatched  #619 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #619 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #619 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1[1]  #619 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_28, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))) and (_coconut.isinstance(_coconut_match_temp_29, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #619 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #619 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30[0]  #619 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31[0]  #619 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #619 (line in Coconut source)
        if _coconut_case_match_check_1:  #619 (line in Coconut source)
            x = _coconut_match_set_name_x  #619 (line in Coconut source)
            y = _coconut_match_set_name_y  #619 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #619 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #619 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #619 (line in Coconut source)
            return y - x  #620 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #621 (line in Coconut source)
            raise ValueError("Data.Interval.width: unbounded interval")  #622 (line in Coconut source)



        return None  #617 (line in Coconut source)
else:  #610 (line in Coconut source)
    @_coconut_match_params('0 i', {"i": 'AnyInterval[T.Any]', "return": 'T.Any'})  #610 (line in Coconut source)
    def width(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #610 (line in Coconut source)
        """
    width :: (Num r, Ord r) => Interval r -> r
    -- upper bound minus lower bound, which is an error for an unbounded one
    """  #610 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #610 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #610 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #610 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #610 (line in Coconut source)
        if not _coconut_match_check_3:  #616 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #616 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #616 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #616 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_32  #616 (line in Coconut source)
                if not _coconut_match_kwargs:  #616 (line in Coconut source)
                    _coconut_match_check_3 = True  #616 (line in Coconut source)
            if _coconut_match_check_3:  #616 (line in Coconut source)
                i = _coconut_match_set_name_i  #616 (line in Coconut source)
                if null(i):  #616 (line in Coconut source)

                    return 0  #616 (line in Coconut source)
                else:  #616 (line in Coconut source)
                    _coconut_match_check_3 = False  #616 (line in Coconut source)

        if not _coconut_match_check_3:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #617 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #617 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_33  #617 (line in Coconut source)
                if not _coconut_match_kwargs:  #617 (line in Coconut source)
                    _coconut_match_check_3 = True  #617 (line in Coconut source)
            if _coconut_match_check_3:  #617 (line in Coconut source)
                i = _coconut_match_set_name_i  #617 (line in Coconut source)

                _coconut_case_match_to_1 = (i.lower[0], i.upper[0])  #618 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #619 (line in Coconut source)
                if TYPE_CHECKING:  #619 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #619 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #619 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #619 (line in Coconut source)
                    x = _coconut.unmatched  #619 (line in Coconut source)
                    y = _coconut.unmatched  #619 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #619 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #619 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_case_match_to_1[1]  #619 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_28, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))) and (_coconut.isinstance(_coconut_match_temp_29, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #619 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #619 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_30[0]  #619 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_31[0]  #619 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #619 (line in Coconut source)
                if _coconut_case_match_check_1:  #619 (line in Coconut source)
                    x = _coconut_match_set_name_x  #619 (line in Coconut source)
                    y = _coconut_match_set_name_y  #619 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #619 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #619 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #619 (line in Coconut source)
                    return y - x  #620 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #621 (line in Coconut source)
                    raise ValueError("Data.Interval.width: unbounded interval")  #622 (line in Coconut source)



        if _coconut_match_check_3 is False:  #610 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def width', _coconut_match_args, _coconut_match_kwargs)  #610 (line in Coconut source)




_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #625 (line in Coconut source)

@_coconut_tco  #629 (line in Coconut source)
def pickup(i: AnyInterval[_coconut_typevar_A_20]) -> Maybe[_coconut_typevar_A_20]:  #625 (line in Coconut source)
    """
    pickup :: (Real r, Fractional r) => Interval r -> Maybe r
    -- something that's in it, if anything is
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(i._pickup)()  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickup)  #625 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def simplestRationalWithin(i: AnyInterval[T.Any]) -> Maybe[_Fraction]:  #633 (line in Coconut source)
    """
    simplestRationalWithin :: RealFrac r => Interval r -> Maybe Rational
    -- the fraction in it with the smallest denominator (and then the smallest
    --  numerator), if there's anything in it
    """  #638 (line in Coconut source)
    exact = mapMonotonic(_Fraction, i._real())  #639 (line in Coconut source)
    if null(i):  #641 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #641 (line in Coconut source)
    if i.lower[0] >= 0 and 0 not in i:  #642 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_simplest(exact))  #642 (line in Coconut source)
    if i.upper[0] <= 0 and 0 not in i:  #643 (line in Coconut source)
        return _coconut_tail_call_of(Just)(-_simplest(-exact))  #643 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_Fraction(0))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplestRationalWithin)  #633 (line in Coconut source)


def _simplest(i: Interval[_Fraction]) -> _Fraction:  #648 (line in Coconut source)
    """The simplest fraction in an interval of positive ones."""  #649 (line in Coconut source)
    whole_part = _Fraction(_math.floor(i.lower[0].x))  # type: ignore  #650 (line in Coconut source)
    return (  #651 (line in Coconut source)
        whole_part if whole_part in i  #652 (line in Coconut source)
        else whole_part + 1 if whole_part + 1 in i  #653 (line in Coconut source)
        else whole_part + 1 / _simplest(1 / (i - whole_part)))  #654 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplest)  #648 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", bound='AnyInterval[T.Any]', infer_variance=True)  #661 (line in Coconut source)

@_coconut_tco  #665 (line in Coconut source)
def intersection(i: _coconut_typevar_I_0, j: T.Any) -> _coconut_typevar_I_0:  #661 (line in Coconut source)
    """
    intersection :: Ord r => Interval r -> Interval r -> Interval r
    -- (also written i & j)
    """  #665 (line in Coconut source)
    a, b = _alike(i, j)  #666 (line in Coconut source)
    return _coconut_tail_call_of(a._with)(max(a.lower, b.lower, key=_low_order), min(a.upper, b.upper))  # type: ignore  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #661 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #670 (line in Coconut source)

def intersections(intervals: _coconut.typing.Iterable[Interval[_coconut_typevar_A_21]]) -> Interval[_coconut_typevar_A_21]:  #670 (line in Coconut source)
    """
    intersections :: Ord r => [Interval r] -> Interval r
    """  #673 (line in Coconut source)
    return reduce(intersection, intervals, whole)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #670 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", bound='AnyInterval[T.Any]', infer_variance=True)  #677 (line in Coconut source)

@_coconut_tco  #681 (line in Coconut source)
def hull(i: _coconut_typevar_I_1, j: T.Any) -> _coconut_typevar_I_1:  #677 (line in Coconut source)
    """
    hull :: Ord r => Interval r -> Interval r -> Interval r
    -- the smallest interval that both of them are in (also written i | j)
    """  #681 (line in Coconut source)
    a, b = _alike(i, j)  #682 (line in Coconut source)
    return _coconut_tail_call_of(a._with)(min(a.lower, b.lower, key=_low_order), max(a.upper, b.upper))  # type: ignore  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hull)  #677 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #686 (line in Coconut source)

def hulls(intervals: _coconut.typing.Iterable[Interval[_coconut_typevar_A_22]]) -> Interval[_coconut_typevar_A_22]:  #686 (line in Coconut source)
    """
    hulls :: Ord r => [Interval r] -> Interval r
    """  #689 (line in Coconut source)
    return reduce(hull, intervals, empty)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hulls)  #686 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", bound='AnyInterval[T.Any]', infer_variance=True)  #693 (line in Coconut source)

def _hulls_like(i: _coconut_typevar_I_2, intervals: _coconut.typing.Iterable[T.Any]) -> _coconut_typevar_I_2:  #693 (line in Coconut source)
    """The hull of any number of intervals, which is of the same type as i if there are none."""  #694 (line in Coconut source)
    return reduce(hull, intervals, i._with(*_nothing))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hulls_like)  #693 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", bound='AnyInterval[T.Any]', infer_variance=True)  #698 (line in Coconut source)

@_coconut_tco  #702 (line in Coconut source)
def pointwiseMin(i: _coconut_typevar_I_3, j: T.Any) -> _coconut_typevar_I_3:  #698 (line in Coconut source)
    """
    pointwiseMin :: Ord r => Interval r -> Interval r -> Interval r
    -- the least of each thing in i and each one in j
    """  #702 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(i, j, lambda a, b: (  #703 (line in Coconut source)
        min(a.lower, b.lower, key=_low_order), min(a.upper, b.upper)))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointwiseMin)  #698 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", bound='AnyInterval[T.Any]', infer_variance=True)  #708 (line in Coconut source)

@_coconut_tco  #711 (line in Coconut source)
def pointwiseMax(i: _coconut_typevar_I_4, j: T.Any) -> _coconut_typevar_I_4:  #708 (line in Coconut source)
    """
    pointwiseMax :: Ord r => Interval r -> Interval r -> Interval r
    """  #711 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(i, j, lambda a, b: (  #712 (line in Coconut source)
        max(a.lower, b.lower, key=_low_order), max(a.upper, b.upper)))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointwiseMax)  #708 (line in Coconut source)


@_coconut_tco  #717 (line in Coconut source)
def mapMonotonic(func: _coconut.typing.Callable[[T.Any], T.Any], i: AnyInterval[T.Any]) -> T.Any:  #717 (line in Coconut source)
    """
    mapMonotonic :: (Ord a, Ord b) => (a -> b) -> Interval a -> Interval b
    -- for a function that's strictly increasing
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(i._with)(_mapped(func, i.lower), _mapped(func, i.upper))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMonotonic)  #717 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def mapAntiMonotonic(func: _coconut.typing.Callable[[T.Any], T.Any], i: AnyInterval[T.Any]) -> T.Any:  #725 (line in Coconut source)
    """
    mapAntiMonotonic :: (Ord a, Ord b) => (a -> b) -> Interval a -> Interval b
    -- for a function that's strictly decreasing
    """  #729 (line in Coconut source)
    return _coconut_tail_call_of(i._with)(*(  #730 (line in Coconut source)
        _nothing  #731 (line in Coconut source)
        if null(i)  #732 (line in Coconut source)
        else (_flipped(_mapped(func, i.upper)), _flipped(_mapped(func, i.lower)))))  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAntiMonotonic)  #725 (line in Coconut source)


if TYPE_CHECKING:  #737 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], p: Bound[T.Any]) -> Bound[T.Any]:  #737 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #739 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((p,)))  #739 (line in Coconut source)
        if _coconut.isinstance(p, _coconut.abc.Sequence) and not _coconut.isinstance(p, (_coconut.str, _coconut.bytes)) and _coconut.len(p) == 2 and _coconut.bool():  #739 (line in Coconut source)
            _coconut_case_item_8 = p[0]  # pyright: ignore[reportGeneralTypeIssues]  #739 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Finite)  #739 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Finite)(_coconut_case_item_8))[0]  #739 (line in Coconut source)
            closed = p[1]  # pyright: ignore[reportGeneralTypeIssues]  #739 (line in Coconut source)
            return (extended(func(x)), closed)  #739 (line in Coconut source)
        _coconut_case_p_1 = _coconut_sentinel  #740 (line in Coconut source)
        return _coconut_case_p_1  #740 (line in Coconut source)


else:  #737 (line in Coconut source)
    @_coconut_match_params('0 func, p', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "p": 'Bound[T.Any]', "return": 'Bound[T.Any]'})  #737 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #737 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #737 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #737 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #737 (line in Coconut source)
        if not _coconut_match_check_4:  #739 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #739 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #739 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #739 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2):  #739 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34[0]  #739 (line in Coconut source)
                    _coconut_match_set_name_closed = _coconut_match_temp_34[1]  #739 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite)):  #739 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #739 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #739 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #739 (line in Coconut source)
                            if not _coconut_match_kwargs:  #739 (line in Coconut source)
                                _coconut_match_check_4 = True  #739 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #739 (line in Coconut source)
                            _coconut_match_check_4 = None  #739 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_35, Finite, 'Finite', 1, ())  #739 (line in Coconut source)
            if _coconut_match_check_4:  #739 (line in Coconut source)
                func = _coconut_match_set_name_func  #739 (line in Coconut source)
                x = _coconut_match_set_name_x  #739 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #739 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #739 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, (Finite(x), closed))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #739 (line in Coconut source)

                return (extended(func(x)), closed)  #739 (line in Coconut source)

        if not _coconut_match_check_4:  #740 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #740 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #740 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_37  #740 (line in Coconut source)
                if not _coconut_match_kwargs:  #740 (line in Coconut source)
                    _coconut_match_check_4 = True  #740 (line in Coconut source)
            if _coconut_match_check_4:  #740 (line in Coconut source)
                p = _coconut_match_set_name_p  #740 (line in Coconut source)

                return p  #740 (line in Coconut source)



        if not _coconut_match_check_4:  #737 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #737 (line in Coconut source)




def _flipped(p: Bound[T.Any]) -> Bound[T.Any]:  #743 (line in Coconut source)
    return p if isFinite(p[0]) else (-p[0], p[1])  #743 (line in Coconut source)


# Comparing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #743 (line in Coconut source)


def allLT(i: T.Any, j: T.Any) -> bool:  #749 (line in Coconut source)
    """
    allLT, (<!) :: Ord r => Interval r -> Interval r -> Bool
    -- whether x < y for all x in i and y in j. As in all of these, a plain
    --  value is an interval of just that.
    """  #754 (line in Coconut source)
    a, b = _alike(i, j)  #755 (line in Coconut source)
    (high, in1), (low, in2) = a.upper, b.lower  #756 (line in Coconut source)
    return high < low or (high == low and (isInfinite(high) or Open() in (in1, in2)))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLT)  #749 (line in Coconut source)


def allLE(i: T.Any, j: T.Any) -> bool:  #760 (line in Coconut source)
    """
    allLE, (<=!) :: Ord r => Interval r -> Interval r -> Bool
    """  #763 (line in Coconut source)
    a, b = _alike(i, j)  #764 (line in Coconut source)
    return a.upper[0] <= b.lower[0]  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLE)  #760 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def allEQ(i: T.Any, j: T.Any) -> bool:  #768 (line in Coconut source)
    """
    allEQ, (==!) :: Ord r => Interval r -> Interval r -> Bool
    """  #771 (line in Coconut source)
    if TYPE_CHECKING:  #772 (line in Coconut source)
        return allLE(i, j) and allGE(i, j)  #772 (line in Coconut source)
    else:  #772 (line in Coconut source)
        _coconut_tail_operand_2 = allLE(i, j)  #772 (line in Coconut source)
        if not _coconut_tail_operand_2:  #772 (line in Coconut source)
            return _coconut_tail_operand_2  #772 (line in Coconut source)
        return _coconut_tail_call_of(allGE)(i, j)  #772 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(allEQ)  #768 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def allNE(i: T.Any, j: T.Any) -> bool:  #775 (line in Coconut source)
    """
    allNE, (/=!) :: Ord r => Interval r -> Interval r -> Bool
    """  #778 (line in Coconut source)
    return _coconut_tail_call_of(null)(intersection(*_alike(i, j)))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allNE)  #775 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def allGE(i: T.Any, j: T.Any) -> bool:  #782 (line in Coconut source)
    """
    allGE, (>=!) :: Ord r => Interval r -> Interval r -> Bool
    """  #785 (line in Coconut source)
    return _coconut_tail_call_of(allLE)(j, i)  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allGE)  #782 (line in Coconut source)


@_coconut_tco  #789 (line in Coconut source)
def allGT(i: T.Any, j: T.Any) -> bool:  #789 (line in Coconut source)
    """
    allGT, (>!) :: Ord r => Interval r -> Interval r -> Bool
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(allLT)(j, i)  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allGT)  #789 (line in Coconut source)


def someLT(i: T.Any, j: T.Any) -> bool:  #796 (line in Coconut source)
    """
    someLT, (<?) :: Ord r => Interval r -> Interval r -> Bool
    -- whether x < y for some x in i and y in j
    """  #800 (line in Coconut source)
    a, b = _alike(i, j)  #801 (line in Coconut source)
    return a.lower[0] < b.upper[0]  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someLT)  #796 (line in Coconut source)


def someLE(i: T.Any, j: T.Any) -> bool:  #805 (line in Coconut source)
    """
    someLE, (<=?) :: Ord r => Interval r -> Interval r -> Bool
    """  #808 (line in Coconut source)
    a, b = _alike(i, j)  #809 (line in Coconut source)
    (low, in1), (high, in2) = a.lower, b.upper  #810 (line in Coconut source)
    return low < high or (low == high and in1 == in2 == Closed())  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someLE)  #805 (line in Coconut source)


def someEQ(i: T.Any, j: T.Any) -> bool:  #814 (line in Coconut source)
    """
    someEQ, (==?) :: Ord r => Interval r -> Interval r -> Bool
    """  #817 (line in Coconut source)
    return not allNE(i, j)  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someEQ)  #814 (line in Coconut source)


def someNE(i: T.Any, j: T.Any) -> bool:  #821 (line in Coconut source)
    """
    someNE, (/=?) :: Ord r => Interval r -> Interval r -> Bool
    """  #824 (line in Coconut source)
    a, b = _alike(i, j)  #825 (line in Coconut source)
    return not (null(a) or null(b) or (a == b and isSingleton(a)))  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someNE)  #821 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def someGE(i: T.Any, j: T.Any) -> bool:  #829 (line in Coconut source)
    """
    someGE, (>=?) :: Ord r => Interval r -> Interval r -> Bool
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(someLE)(j, i)  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someGE)  #829 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def someGT(i: T.Any, j: T.Any) -> bool:  #836 (line in Coconut source)
    """
    someGT, (>?) :: Ord r => Interval r -> Interval r -> Bool
    """  #839 (line in Coconut source)
    return _coconut_tail_call_of(someLT)(j, i)  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someGT)  #836 (line in Coconut source)


@_coconut_tco  #843 (line in Coconut source)
def findLT(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #843 (line in Coconut source)
    """
    findLT, (<??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    -- an x in i and a y in j with x < y, if there are any
    """  #847 (line in Coconut source)
    a, b = _alike(i, j)  #848 (line in Coconut source)
    if not someLT(a, b):  #849 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #850 (line in Coconut source)
    _coconut_case_match_to_2 = pickup(intersection(a, b))  #851 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #852 (line in Coconut source)
    if TYPE_CHECKING:  #852 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #852 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #852 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #852 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #852 (line in Coconut source)
            _coconut_case_match_check_2 = True  #852 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #852 (line in Coconut source)
        return _coconut_tail_call_of(_pair)(a, b)  #853 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #854 (line in Coconut source)
        if TYPE_CHECKING:  #854 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #854 (line in Coconut source)
            _coconut_match_set_name_z = _coconut.unmatched  #854 (line in Coconut source)
            z = _coconut.unmatched  #854 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #854 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #854 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #854 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_39[0]  #854 (line in Coconut source)
                _coconut_case_match_check_2 = True  #854 (line in Coconut source)
        if _coconut_case_match_check_2:  #854 (line in Coconut source)
            z = _coconut_match_set_name_z  #854 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #854 (line in Coconut source)
            below = a & a._with((NegInf(), Open()), (z, Open()))  #855 (line in Coconut source)
            above = b & b._with((z, Open()), (inf, Open()))  #856 (line in Coconut source)
            if null(below):  #858 (line in Coconut source)
                return _coconut_tail_call_of(_pair)(a._point(z), above)  #858 (line in Coconut source)
            return _coconut_tail_call_of(_pair)(below, b._point(z))  #858 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #851 (line in Coconut source)
        if TYPE_CHECKING:  #851 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #851 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #851 (line in Coconut source)
                _coconut.match_already_handled()  #851 (line in Coconut source)
            else:  #851 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #851 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #851 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findLT)  #843 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def findLE(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #862 (line in Coconut source)
    """
    findLE, (<=??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #865 (line in Coconut source)
    a, b = _alike(i, j)  #866 (line in Coconut source)
    if someEQ(a, b):  #867 (line in Coconut source)
        return _coconut_tail_call_of(findEQ)(a, b)  #867 (line in Coconut source)
    if allLE(a, b):  #867 (line in Coconut source)
        return _coconut_tail_call_of(_pair)(a, b)  #867 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findLE)  #862 (line in Coconut source)


@_coconut_tco  #870 (line in Coconut source)
def findEQ(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #870 (line in Coconut source)
    """
    findEQ, (==??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda x: (x, x), pickup(intersection(*_alike(i, j))))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findEQ)  #870 (line in Coconut source)


@_coconut_tco  #877 (line in Coconut source)
def findNE(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #877 (line in Coconut source)
    """
    findNE, (/=??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #880 (line in Coconut source)
    if someLT(i, j):  #881 (line in Coconut source)
        return _coconut_tail_call_of(findLT)(i, j)  #881 (line in Coconut source)
    return _coconut_tail_call_of(findGT)(i, j)  #881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findNE)  #877 (line in Coconut source)


@_coconut_tco  #884 (line in Coconut source)
def findGE(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #884 (line in Coconut source)
    """
    findGE, (>=??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    -- an x in i and a y in j with x >= y
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(swap, findLE(j, i))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findGE)  #884 (line in Coconut source)


@_coconut_tco  #892 (line in Coconut source)
def findGT(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #892 (line in Coconut source)
    """
    findGT, (>??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(swap, findLT(j, i))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findGT)  #892 (line in Coconut source)


@_coconut_tco  #899 (line in Coconut source)
def _pair(i: AnyInterval[T.Any], j: AnyInterval[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #899 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, y: (x, y), pickup(i), pickup(j))  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #899 (line in Coconut source)


_coconut_op_U3c_U21 = allLT  #903 (line in Coconut source)
_coconut_op_U3c_U3d_U21 = allLE  #904 (line in Coconut source)
_coconut_op_U3d_U3d_U21 = allEQ  #905 (line in Coconut source)
_coconut_op_U2f_U3d_U21 = allNE  #906 (line in Coconut source)
_coconut_op_U3e_U3d_U21 = allGE  #907 (line in Coconut source)
_coconut_op_U3e_U21 = allGT  #908 (line in Coconut source)
_coconut_op_U3c_U3f = someLT  #909 (line in Coconut source)
_coconut_op_U3c_U3d_U3f = someLE  #910 (line in Coconut source)
_coconut_op_U3d_U3d_U3f = someEQ  #911 (line in Coconut source)
_coconut_op_U2f_U3d_U3f = someNE  #912 (line in Coconut source)
_coconut_op_U3e_U3d_U3f = someGE  #913 (line in Coconut source)
_coconut_op_U3e_U3f = someGT  #914 (line in Coconut source)
_coconut_op_U3c_U3f_U3f = findLT  #915 (line in Coconut source)
_coconut_op_U3c_U3d_U3f_U3f = findLE  #916 (line in Coconut source)
_coconut_op_U3d_U3d_U3f_U3f = findEQ  #917 (line in Coconut source)
_coconut_op_U2f_U3d_U3f_U3f = findNE  #918 (line in Coconut source)
_coconut_op_U3e_U3d_U3f_U3f = findGE  #919 (line in Coconut source)
_coconut_op_U3e_U3f_U3f = findGT  #920 (line in Coconut source)


@_coconut_tco  #923 (line in Coconut source)
def relate(i: AnyInterval[T.Any], j: AnyInterval[T.Any]) -> Relation:  #923 (line in Coconut source)
    """
    relate :: Ord r => Interval r -> Interval r -> Relation
    -- how two intervals that aren't empty lie to each other (see
    --  Data.IntervalRelation)
    """  #928 (line in Coconut source)
    _coconut_case_match_to_3 = (isSubsetOf(i, j), isSubsetOf(j, i))  #929 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #930 (line in Coconut source)
    if not TYPE_CHECKING:  #930 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #930 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #930 (line in Coconut source)
        if TYPE_CHECKING:  #930 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #930 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #930 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] is True) and (_coconut_case_match_to_3[1] is True):  #930 (line in Coconut source)
            _coconut_case_match_check_3 = True  #930 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #930 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #930 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #930 (line in Coconut source)
        return _coconut_tail_call_of(Equal)()  #930 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #931 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #931 (line in Coconut source)
            if TYPE_CHECKING:  #931 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #931 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #931 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] is True) and (_coconut_case_match_to_3[1] is False):  #931 (line in Coconut source)
                _coconut_case_match_check_3 = True  #931 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #931 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #931 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #931 (line in Coconut source)
            if i.lower == j.lower:  #932 (line in Coconut source)
                return _coconut_tail_call_of(Starts)()  #932 (line in Coconut source)
            if i.upper == j.upper:  #933 (line in Coconut source)
                return _coconut_tail_call_of(Finishes)()  #933 (line in Coconut source)
            return _coconut_tail_call_of(During)()  #934 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #936 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #936 (line in Coconut source)
            if TYPE_CHECKING:  #936 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #936 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #936 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] is False) and (_coconut_case_match_to_3[1] is True):  #936 (line in Coconut source)
                _coconut_case_match_check_3 = True  #936 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #936 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #936 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #936 (line in Coconut source)
            if i.lower == j.lower:  #937 (line in Coconut source)
                return _coconut_tail_call_of(StartedBy)()  #937 (line in Coconut source)
            if i.upper == j.upper:  #938 (line in Coconut source)
                return _coconut_tail_call_of(FinishedBy)()  #938 (line in Coconut source)
            return _coconut_tail_call_of(Contains)()  #939 (line in Coconut source)
    if someEQ(i, j):  #942 (line in Coconut source)
        if i.upper <= j.upper:  #942 (line in Coconut source)
            return _coconut_tail_call_of(Overlaps)()  #942 (line in Coconut source)
        return _coconut_tail_call_of(OverlappedBy)()  #942 (line in Coconut source)
    if i.upper <= j.upper:  #943 (line in Coconut source)
        if isConnected(i, j):  #943 (line in Coconut source)
            return _coconut_tail_call_of(JustBefore)()  #943 (line in Coconut source)
        return _coconut_tail_call_of(Before)()  #943 (line in Coconut source)
    if isConnected(i, j):  #944 (line in Coconut source)
        return _coconut_tail_call_of(JustAfter)()  #944 (line in Coconut source)
    return _coconut_tail_call_of(After)()  #944 (line in Coconut source)


# Functions of floats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relate)  #923 (line in Coconut source)


@_coconut_tco  #951 (line in Coconut source)
def _increasing(func: _coconut.typing.Callable[[float], float], i: AnyInterval[T.Any]) -> Interval[float]:  #951 (line in Coconut source)
    """mapMonotonic, for a function that gets too big for a float."""  #952 (line in Coconut source)

    @_coconut_tco  #954 (line in Coconut source)
    def safely(x: T.Any) -> float:  #954 (line in Coconut source)
        try:  #955 (line in Coconut source)
            return func(x)  #956 (line in Coconut source)
        except OverflowError:  #957 (line in Coconut source)
            return _coconut_tail_call_of(_math.copysign)(_math.inf, x)  #958 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safely, None, lambda: {"T": lambda: T, "float": lambda: float})  #954 (line in Coconut source)


    return _coconut_tail_call_of(mapMonotonic)(safely, i._real())  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increasing)  #951 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def _power(a: Interval[T.Any], b: Interval[T.Any]) -> Interval[T.Any]:  #963 (line in Coconut source)
    """
    a ** b: for negative numbers, only the powers that are integers are real ones.
    """  #966 (line in Coconut source)
    negative = a & ((_coconut_op_U3c_U2e_U2e_U3c)(NegInf(), 0))  #967 (line in Coconut source)
    return _coconut_tail_call_of(hulls)([  #968 (line in Coconut source)
        exp(log(a) * b),  #969 (line in Coconut source)
        _integral_powers(negative, b & ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))),  #970 (line in Coconut source)
        _integral_powers(1 / negative, -(b & ((_coconut_op_U3c_U2e_U2e_U3c)(NegInf(), 0)))),  #971 (line in Coconut source)
        *([singleton(1),] if 0 in b else []),  #972 (line in Coconut source)
        *([singleton(0),] if 0 in a and b.upper[0] > 0 else [])])  #973 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #963 (line in Coconut source)


def _integral_powers(a: Interval[T.Any], b: Interval[T.Any]) -> Interval[T.Any]:  #977 (line in Coconut source)
    """The powers of negative numbers by the integers in an interval of positive ones."""  #978 (line in Coconut source)
    if null(a) or null(b):  #979 (line in Coconut source)
        return empty  #980 (line in Coconut source)
    least = _math.floor(b.lower[0].x)  # type: ignore  #981 (line in Coconut source)
    low = least if least in b else least + 1  #982 (line in Coconut source)
    _coconut_case_match_to_4 = b.upper[0]  #983 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #984 (line in Coconut source)
    if TYPE_CHECKING:  #984 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #984 (line in Coconut source)
        x = _coconut.unmatched  #984 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite)):  #984 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_4, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #984 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #984 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #984 (line in Coconut source)
            _coconut_case_match_check_4 = True  #984 (line in Coconut source)
    if _coconut_case_match_check_4:  #984 (line in Coconut source)
        x = _coconut_match_set_name_x  #984 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #984 (line in Coconut source)
        most = _math.ceil(x)  #985 (line in Coconut source)
        high = most if most in b else most - 1  #986 (line in Coconut source)
        return (  #987 (line in Coconut source)
            empty if low > high  #988 (line in Coconut source)
            else a**low if low == high  #989 (line in Coconut source)
            else (a**low) | (a**(low + 1)) if a.lower[0] >= -1  #990 (line in Coconut source)
            else (a**high) | (a**(high - 1)))  #991 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #993 (line in Coconut source)
        return (a**low) | (a**(low + 1)) if a.lower[0] >= -1 else whole  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral_powers)  #977 (line in Coconut source)


@_coconut_tco  #997 (line in Coconut source)
def _cos(i: Interval[T.Any]) -> Interval[float]:  #997 (line in Coconut source)
    if null(i):  #998 (line in Coconut source)
        return empty  #999 (line in Coconut source)
    _coconut_case_match_to_5 = (i.lower, i.upper)  #1000 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1001 (line in Coconut source)
    if TYPE_CHECKING:  #1001 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #1001 (line in Coconut source)
        _coconut_match_set_name_low = _coconut.unmatched  #1001 (line in Coconut source)
        _coconut_match_set_name_in1 = _coconut.unmatched  #1001 (line in Coconut source)
        _coconut_match_set_name_high = _coconut.unmatched  #1001 (line in Coconut source)
        _coconut_match_set_name_in2 = _coconut.unmatched  #1001 (line in Coconut source)
        low = _coconut.unmatched  #1001 (line in Coconut source)
        in1 = _coconut.unmatched  #1001 (line in Coconut source)
        high = _coconut.unmatched  #1001 (line in Coconut source)
        in2 = _coconut.unmatched  #1001 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #1001 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_case_match_to_5[0]  #1001 (line in Coconut source)
        _coconut_match_temp_42 = _coconut_case_match_to_5[1]  #1001 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2) and ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 2):  #1001 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_temp_41[0]  #1001 (line in Coconut source)
            _coconut_match_set_name_in1 = _coconut_match_temp_41[1]  #1001 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_temp_42[0]  #1001 (line in Coconut source)
            _coconut_match_set_name_in2 = _coconut_match_temp_42[1]  #1001 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_43, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))) and (_coconut.isinstance(_coconut_match_temp_44, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #1001 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1001 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1001 (line in Coconut source)
                if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #1001 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_45[0]  #1001 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_46[0]  #1001 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #1001 (line in Coconut source)
    if _coconut_case_match_check_5:  #1001 (line in Coconut source)
        low = _coconut_match_set_name_low  #1001 (line in Coconut source)
        in1 = _coconut_match_set_name_in1  #1001 (line in Coconut source)
        high = _coconut_match_set_name_high  #1001 (line in Coconut source)
        in2 = _coconut_match_set_name_in2  #1001 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #1001 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((Finite(low), in1), (Finite(high), in2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1001 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1001 (line in Coconut source)
        turn = 2 * _math.pi  #1002 (line in Coconut source)
        cos1, cos2 = cos(low), cos(high)  #1003 (line in Coconut source)
        # whether each end is in the half of a turn where cos goes down
        down1, down2 = (  #1005 (line in Coconut source)
            ((x / turn) % 1, closed) < (1 / 2, Closed())  #1006 (line in Coconut source)
            for x, closed in ((low, in1), (high, in2)))  #1007 (line in Coconut source)
        if high - low >= turn:  #1009 (line in Coconut source)
            all_open = high - low == turn and in1 == in2 == Open()  #1010 (line in Coconut source)
            if all_open and cos1 == -1:  #1012 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3c_U2e_U2e_U3c_U3d))(-1, 1)  #1012 (line in Coconut source)
            if all_open and cos1 == 1:  #1013 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c))(-1, 1)  #1013 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1,  #1013 (line in Coconut source)
                1)  #1014 (line in Coconut source)
        highest = max((cos1, in1), (cos2, in2))  #1016 (line in Coconut source)
        lowest = min((cos1, in1), (cos2, in2), key=_low_order)  #1017 (line in Coconut source)
        if down1 and down2:  #1020 (line in Coconut source)
            if cos1 >= cos2:  #1019 (line in Coconut source)
                return _coconut_tail_call_of(interval)((cos2, in2), (cos1, in1))  #1019 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1, 1)  #1019 (line in Coconut source)
        if down1:  #1021 (line in Coconut source)
            return _coconut_tail_call_of(interval)((-1, Closed()), highest)  #1021 (line in Coconut source)
        if down2:  #1022 (line in Coconut source)
            return _coconut_tail_call_of(interval)(lowest, (1, Closed()))  #1022 (line in Coconut source)
        if cos1 > cos2:  #1023 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1, 1)  #1023 (line in Coconut source)
        return _coconut_tail_call_of(interval)((cos1, in1), (cos2, in2))  #1024 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1026 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1, 1)  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cos)  #997 (line in Coconut source)


@_coconut_tco  #1030 (line in Coconut source)
def _tan(i: Interval[T.Any]) -> Interval[float]:  #1030 (line in Coconut source)
    if null(i):  #1031 (line in Coconut source)
        return empty  #1032 (line in Coconut source)
    _coconut_case_match_to_6 = (i.lower, i.upper)  #1033 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1034 (line in Coconut source)
    if TYPE_CHECKING:  #1034 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_6,)))  #1034 (line in Coconut source)
        _coconut_match_set_name_low = _coconut.unmatched  #1034 (line in Coconut source)
        _coconut_match_set_name_in1 = _coconut.unmatched  #1034 (line in Coconut source)
        _coconut_match_set_name_high = _coconut.unmatched  #1034 (line in Coconut source)
        _coconut_match_set_name_in2 = _coconut.unmatched  #1034 (line in Coconut source)
        low = _coconut.unmatched  #1034 (line in Coconut source)
        in1 = _coconut.unmatched  #1034 (line in Coconut source)
        high = _coconut.unmatched  #1034 (line in Coconut source)
        in2 = _coconut.unmatched  #1034 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_6) == 2):  #1034 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_case_match_to_6[0]  #1034 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_case_match_to_6[1]  #1034 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_47, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_47) == 2) and ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2):  #1034 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_temp_47[0]  #1034 (line in Coconut source)
            _coconut_match_set_name_in1 = _coconut_match_temp_47[1]  #1034 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_temp_48[0]  #1034 (line in Coconut source)
            _coconut_match_set_name_in2 = _coconut_match_temp_48[1]  #1034 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_49, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))) and (_coconut.isinstance(_coconut_match_temp_50, Finite if TYPE_CHECKING or _coconut_type(Finite) is _coconut_type else _coconut_checkable(Finite))):  #1034 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1034 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1034 (line in Coconut source)
                if (_coconut_match_temp_51 is not None) and (_coconut_match_temp_52 is not None):  #1034 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_51[0]  #1034 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_52[0]  #1034 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #1034 (line in Coconut source)
    if _coconut_case_match_check_6:  #1034 (line in Coconut source)
        low = _coconut_match_set_name_low  #1034 (line in Coconut source)
        in1 = _coconut_match_set_name_in1  #1034 (line in Coconut source)
        high = _coconut_match_set_name_high  #1034 (line in Coconut source)
        in2 = _coconut_match_set_name_in2  #1034 (line in Coconut source)
    if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #1034 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((Finite(low), in1), (Finite(high), in2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1034 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1034 (line in Coconut source)
        if high - low < _math.pi and tan(low) <= tan(high):  #1037 (line in Coconut source)
            return _coconut_tail_call_of(interval)((tan(low), in1), (tan(high), in2))  #1036 (line in Coconut source)
        return whole  #1038 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1040 (line in Coconut source)
        return whole  #1041 (line in Coconut source)


# Beside maps and sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tan)  #1030 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #1047 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #1047 (line in Coconut source)

@_coconut_tco  #1053 (line in Coconut source)
def restrictMapKeysToInterval(  #1047 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0],  #1048 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_0]  #1049 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #1050 (line in Coconut source)
    """
    restrictMapKeysToInterval :: Ord k => Map k a -> Interval k -> Map k a
    """  #1053 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in m.items() if member(k, i)})  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictMapKeysToInterval)  #1047 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #1057 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #1057 (line in Coconut source)

@_coconut_tco  #1063 (line in Coconut source)
def withoutMapKeysFromInterval(  #1057 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_1],  #1058 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]  #1059 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #1060 (line in Coconut source)
    """
    withoutMapKeysFromInterval :: Ord k => Interval k -> Map k a -> Map k a
    """  #1063 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in m.items() if not member(k, i)})  #1064 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutMapKeysFromInterval)  #1057 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #1067 (line in Coconut source)

def intersectionSetAndInterval(  #1067 (line in Coconut source)
    xs: T.AbstractSet[_coconut_typevar_K_2],  #1068 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_2]  #1069 (line in Coconut source)
    ) -> frozenset[_coconut_typevar_K_2]:  #1070 (line in Coconut source)
    """
    intersectionSetAndInterval :: Ord k => Set k -> Interval k -> Set k
    """  #1073 (line in Coconut source)
    return frozenset((x for x in xs if member(x, i)))  #1074 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionSetAndInterval)  #1067 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #1077 (line in Coconut source)

def differenceSetAndInterval(  #1077 (line in Coconut source)
    xs: T.AbstractSet[_coconut_typevar_K_3],  #1078 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_3]  #1079 (line in Coconut source)
    ) -> frozenset[_coconut_typevar_K_3]:  #1080 (line in Coconut source)
    """
    differenceSetAndInterval :: Ord k => Set k -> Interval k -> Set k
    """  #1083 (line in Coconut source)
    return frozenset((x for x in xs if not member(x, i)))  #1084 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceSetAndInterval)  #1077 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d", "_coconut_op_U3c_U3d_U2e_U2e_U3c", "_coconut_op_U3c_U2e_U2e_U3c_U3d", "_coconut_op_U3c_U2e_U2e_U3c", "_coconut_op_U3c_U21", "_coconut_op_U3c_U3d_U21", "_coconut_op_U3d_U3d_U21", "_coconut_op_U2f_U3d_U21", "_coconut_op_U3e_U3d_U21", "_coconut_op_U3e_U21", "_coconut_op_U3c_U3f", "_coconut_op_U3c_U3d_U3f", "_coconut_op_U3d_U3d_U3f", "_coconut_op_U2f_U3d_U3f", "_coconut_op_U3e_U3d_U3f", "_coconut_op_U3e_U3f", "_coconut_op_U3c_U3f_U3f", "_coconut_op_U3c_U3d_U3f_U3f", "_coconut_op_U3d_U3d_U3f_U3f", "_coconut_op_U2f_U3d_U3f_U3f", "_coconut_op_U3e_U3d_U3f_U3f", "_coconut_op_U3e_U3f_U3f",  #1087 (line in Coconut source)
    "Extended",  #1110 (line in Coconut source)
    "Finite",  #1111 (line in Coconut source)
    "inf",  #1112 (line in Coconut source)
    "isFinite",  #1113 (line in Coconut source)
    "isInfinite",  #1114 (line in Coconut source)
    "NegInf",  #1115 (line in Coconut source)
    "PosInf",  #1116 (line in Coconut source)
    "toRealFloat",  #1117 (line in Coconut source)
    "fromRealFloat",  #1118 (line in Coconut source)
    "extended",  #1119 (line in Coconut source)
    "Boundary",  #1120 (line in Coconut source)
    "Open",  #1121 (line in Coconut source)
    "Closed",  #1122 (line in Coconut source)
    "Bound",  #1123 (line in Coconut source)
    "AnyInterval",  #1124 (line in Coconut source)
    "Interval",  #1125 (line in Coconut source)
    "interval",  #1126 (line in Coconut source)
    "fromUnorderedBounds",  #1127 (line in Coconut source)
    "closed",  #1128 (line in Coconut source)
    "closedOpen",  #1129 (line in Coconut source)
    "openClosed",  #1130 (line in Coconut source)
    "open",  #1131 (line in Coconut source)
    "empty",  #1132 (line in Coconut source)
    "whole",  #1133 (line in Coconut source)
    "singleton",  #1134 (line in Coconut source)
    "null",  #1135 (line in Coconut source)
    "isSingleton",  #1136 (line in Coconut source)
    "extractSingleton",  #1137 (line in Coconut source)
    "member",  #1138 (line in Coconut source)
    "notMember",  #1139 (line in Coconut source)
    "isSubsetOf",  #1140 (line in Coconut source)
    "isProperSubsetOf",  #1141 (line in Coconut source)
    "isConnected",  #1142 (line in Coconut source)
    "lowerBound",  #1143 (line in Coconut source)
    "upperBound",  #1144 (line in Coconut source)
    "lowerBound_",  #1145 (line in Coconut source)
    "upperBound_",  #1146 (line in Coconut source)
    "width",  #1147 (line in Coconut source)
    "pickup",  #1148 (line in Coconut source)
    "simplestRationalWithin",  #1149 (line in Coconut source)
    "intersection",  #1150 (line in Coconut source)
    "intersections",  #1151 (line in Coconut source)
    "hull",  #1152 (line in Coconut source)
    "hulls",  #1153 (line in Coconut source)
    "pointwiseMin",  #1154 (line in Coconut source)
    "pointwiseMax",  #1155 (line in Coconut source)
    "mapMonotonic",  #1156 (line in Coconut source)
    "mapAntiMonotonic",  #1157 (line in Coconut source)
    "allLT",  #1158 (line in Coconut source)
    "allLE",  #1159 (line in Coconut source)
    "allEQ",  #1160 (line in Coconut source)
    "allNE",  #1161 (line in Coconut source)
    "allGE",  #1162 (line in Coconut source)
    "allGT",  #1163 (line in Coconut source)
    "someLT",  #1164 (line in Coconut source)
    "someLE",  #1165 (line in Coconut source)
    "someEQ",  #1166 (line in Coconut source)
    "someNE",  #1167 (line in Coconut source)
    "someGE",  #1168 (line in Coconut source)
    "someGT",  #1169 (line in Coconut source)
    "findLT",  #1170 (line in Coconut source)
    "findLE",  #1171 (line in Coconut source)
    "findEQ",  #1172 (line in Coconut source)
    "findNE",  #1173 (line in Coconut source)
    "findGE",  #1174 (line in Coconut source)
    "findGT",  #1175 (line in Coconut source)
    "relate",  #1176 (line in Coconut source)
    "restrictMapKeysToInterval",  #1177 (line in Coconut source)
    "withoutMapKeysFromInterval",  #1178 (line in Coconut source)
    "intersectionSetAndInterval",  #1179 (line in Coconut source)
    "differenceSetAndInterval"]  #1180 (line in Coconut source)
