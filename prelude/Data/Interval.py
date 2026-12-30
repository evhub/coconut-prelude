#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63d05f9a

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../prelude-source/Data/Interval.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Interval (the data-interval package): intervals of numbers, dates, or
whatever else has an order, whose ends can each be open, closed, or infinite.

    from prelude.Data.Interval import inf, operator <=..<, operator <..<=, operator <!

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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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



import math as _math  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)
from fractions import Fraction as _Fraction  #31 (line in Coconut source)

from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.classes import liftA2  #33 (line in Coconut source)
from prelude.base.deriving import deriving  #34 (line in Coconut source)
from prelude.base.deriving import Bounded  #34 (line in Coconut source)
from prelude.base.deriving import Enum  #34 (line in Coconut source)
from prelude.base.deriving import Ord  #34 (line in Coconut source)
from prelude.base.deriving import Read  #34 (line in Coconut source)
from prelude.base.deriving import readable_function  #34 (line in Coconut source)
from prelude.base.deriving import readable_infix_constructors  #34 (line in Coconut source)
from prelude.base.num import acos  #37 (line in Coconut source)
from prelude.base.num import acosh  #37 (line in Coconut source)
from prelude.base.num import asin  #37 (line in Coconut source)
from prelude.base.num import asinh  #37 (line in Coconut source)
from prelude.base.num import atan  #37 (line in Coconut source)
from prelude.base.num import atanh  #37 (line in Coconut source)
from prelude.base.num import cos  #37 (line in Coconut source)
from prelude.base.num import cosh  #37 (line in Coconut source)
from prelude.base.num import exp  #37 (line in Coconut source)
from prelude.base.num import FloatingNumber  #37 (line in Coconut source)
from prelude.base.num import log  #37 (line in Coconut source)
from prelude.base.num import sinh  #37 (line in Coconut source)
from prelude.base.num import sqrt  #37 (line in Coconut source)
from prelude.base.num import tan  #37 (line in Coconut source)
from prelude.base.num import tanh  #37 (line in Coconut source)
from prelude.base.read import lex  #54 (line in Coconut source)
from prelude.base.read import readsPrec  #54 (line in Coconut source)
from prelude.base.show import showPrec  #55 (line in Coconut source)
from prelude.base.types import Just  #56 (line in Coconut source)
from prelude.base.types import Maybe  #56 (line in Coconut source)
from prelude.base.types import Nothing  #56 (line in Coconut source)
from prelude.Data.Tuple import swap  #57 (line in Coconut source)
from prelude.Data.ExtendedReal import extended  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import Extended  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import Finite  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import inf  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import isFinite  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import isInfinite  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import NegInf  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import PosInf  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import toRealFloat  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.ExtendedReal import fromRealFloat  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Data.IntervalRelation import After  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Before  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Contains  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import During  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Equal  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import FinishedBy  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Finishes  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import JustAfter  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import JustBefore  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import OverlappedBy  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Overlaps  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Relation  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import StartedBy  #62 (line in Coconut source)
from prelude.Data.IntervalRelation import Starts  #62 (line in Coconut source)




@deriving(Ord, Enum, Bounded, Read)  #104 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Boundary'))  #105 (line in Coconut source)
class _coconut_union_Boundary(_coconut.union_base):  #105 (line in Coconut source)
    """
    data Boundary = Open | Closed
    -- whether an interval has its end in it
    """  #109 (line in Coconut source)

    __slots__ = ()  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Open], _coconut.typing.Type[Closed]], ...]]'  #105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Boundary]]'  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_union_variants = ('Open', 'Closed')  #105 (line in Coconut source)
class Open(_coconut_union_Boundary, _coconut.collections.namedtuple("Open", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)


class Closed(_coconut_union_Boundary, _coconut.collections.namedtuple("Closed", ()), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ()  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)



#: an end of an interval, and whether it's in it
if TYPE_CHECKING:  #105 (line in Coconut source)
    Boundary: _coconut.typing.TypeAlias = Open | Closed  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _coconut_union_Boundary.__union_variants__ = (Open, Closed)  #105 (line in Coconut source)
    _coconut_union_Boundary.__union__ = _coconut_union_Boundary  #105 (line in Coconut source)
    Boundary = _coconut_union_Boundary  #105 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #117 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    Bound = _coconut.TypeAliasType("Bound", '(_coconut.typing.Tuple[Extended[_coconut_typevar_A_0], Boundary])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    Bound = _coconut_type_alias('Bound', '(_coconut.typing.Tuple[Extended[_coconut_typevar_A_0], Boundary])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #117 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #120 (line in Coconut source)
class AnyInterval(FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_1]):  #120 (line in Coconut source)
    """
    What Interval and IntegerInterval share, which is everything that can be
    done with their ends and a way to make another one from its ends.
    """  #124 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)

    if T.TYPE_CHECKING:  #127 (line in Coconut source)
        @property  #128 (line in Coconut source)
        def lower(self) -> Bound[_coconut_typevar_A_1]:  #129 (line in Coconut source)
            ...  #129 (line in Coconut source)


        @property  #131 (line in Coconut source)
        def upper(self) -> Bound[_coconut_typevar_A_1]:  #132 (line in Coconut source)
            ...  #132 (line in Coconut source)


        def __contains__(self, x: T.Any) -> bool:  #134 (line in Coconut source)
            ...  #134 (line in Coconut source)


    def _with(self, lower: (_coconut.typing.Tuple[T.Any, Boundary]), upper: (_coconut.typing.Tuple[T.Any, Boundary])) -> T.Self:  #136 (line in Coconut source)
        """An interval of the same type with these ends."""  #137 (line in Coconut source)
        raise NotImplementedError  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def _point(self, x: T.Any) -> AnyInterval[T.Any]:  #140 (line in Coconut source)
        """The interval of just x, for a plain value beside this one."""  #141 (line in Coconut source)
        return _coconut_tail_call_of(singleton)(x)  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def _real(self) -> Interval[_coconut_typevar_A_1]:  #144 (line in Coconut source)
        return _coconut_tail_call_of(interval)(self.lower, self.upper)  #144 (line in Coconut source)


    def _pickup(self) -> Maybe[_coconut_typevar_A_1]:  #146 (line in Coconut source)
        raise NotImplementedError  #147 (line in Coconut source)


    def _touches(self, other: AnyInterval[_coconut_typevar_A_1]) -> bool:  #149 (line in Coconut source)
        """Whether there's nothing between two intervals that have nothing in common, where one ends and the other starts."""  #150 (line in Coconut source)
        raise NotImplementedError  #151 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #153 (line in Coconut source)
        low, op, high = (  #154 (line in Coconut source)
            showPrec(6, self.lower[0]), _operator_of(self), showPrec(6, self.upper[0]))  #155 (line in Coconut source)
        shown = "empty" if null(self) else f"{low} {op} {high}"  #157 (line in Coconut source)
        return lambda rest: (f"({shown})" if d > 5 and not null(self) else shown) + rest  #158 (line in Coconut source)

    # As a lattice:


    @_coconut_tco  #162 (line in Coconut source)
    def __or__(self, other: T.Any) -> T.Self:  #162 (line in Coconut source)
        return _coconut_tail_call_of(hull)(self, other)  #162 (line in Coconut source)


    @_coconut_tco  #164 (line in Coconut source)
    def __and__(self, other: T.Any) -> T.Self:  #164 (line in Coconut source)
        return _coconut_tail_call_of(intersection)(self, other)  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __bottom__(self) -> T.Self:  #166 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(*_nothing)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __top__(self) -> T.Self:  #168 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(*_everything)  #168 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #172 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_combined)(self, other, lambda a, b: (  #172 (line in Coconut source)
            _sum(a.lower, b.lower), _sum(a.upper, b.upper)))  #173 (line in Coconut source)


    def __radd__(self, other: T.Any) -> T.Any:  #176 (line in Coconut source)
        return self + other  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_combined)(self, other, lambda a, b: (  #178 (line in Coconut source)
            _difference(a.lower, b.upper), _difference(a.upper, b.lower)))  #179 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> T.Any:  #182 (line in Coconut source)
        return self._point(other) - self  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #184 (line in Coconut source)
        return _coconut_tail_call_of(_combined)(  #184 (line in Coconut source)
            self,  #185 (line in Coconut source)
            other,  #186 (line in Coconut source)
            lambda a, b: _extremes(  #187 (line in Coconut source)
                [_product(x, y) for x in (a.lower, a.upper) for y in (b.lower, b.upper)]))  #188 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> T.Any:  #192 (line in Coconut source)
        return self * other  #192 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #194 (line in Coconut source)
        a, b = (x._real() for x in _alike(self, other))  #195 (line in Coconut source)
        return a * _recip(_one_like(a, b), b)  #196 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> T.Any:  #198 (line in Coconut source)
        return singleton(other) / self  #198 (line in Coconut source)


    @_coconut_tco  #200 (line in Coconut source)
    def __neg__(self) -> T.Self:  #200 (line in Coconut source)
        (low, in1), (high, in2) = self.lower, self.upper  #201 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((-high, in2), (-low, in1))  #202 (line in Coconut source)


    def __abs__(self) -> T.Self:  #204 (line in Coconut source)
        positive = self._with((0, Closed()), (inf, Open()))  #205 (line in Coconut source)
        return (self & positive) | (-self & positive)  #206 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __signum__(self) -> T.Self:  #208 (line in Coconut source)
        return _coconut_tail_call_of(_hulls_like)(  #208 (line in Coconut source)
            self, [  #209 (line in Coconut source)
                self._point(x)  #211 (line in Coconut source)
                for x, part in (  #212 (line in Coconut source)
                    (0, (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 0)),  #213 (line in Coconut source)
                    (1, (_coconut_op_U3c_U2e_U2e_U3c)(0, inf)),  #214 (line in Coconut source)
                    (-1, (_coconut_op_U3c_U2e_U2e_U3c)(NegInf(), 0)))  #215 (line in Coconut source)
                if not null(self._real() & part)])  #217 (line in Coconut source)


    if TYPE_CHECKING:  #221 (line in Coconut source)
        @_coconut_tco  #221 (line in Coconut source)
        def __pow__(self, power: T.Any) -> T.Any:  #221 (line in Coconut source)
            """
        i ** n for an int is the powers of what's in i (which is less than i * i
        has in it, if some of it is negative), and otherwise it's Haskell's (**),
        for floats.
        """  #221 (line in Coconut source)

            if null(self):  #228 (line in Coconut source)
                return self  #228 (line in Coconut source)
            if power == 0:  #229 (line in Coconut source)
                _coconut_case_self_0 = _coconut_sentinel  #229 (line in Coconut source)
                return _coconut_case_self_0._point(1)  #229 (line in Coconut source)
            _coconut_case_item_0 = power  #230 (line in Coconut source)
            if _coconut.bool():  #230 (line in Coconut source)
                _coconut_case_self_1 = _coconut_sentinel  #230 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, int)  #230 (line in Coconut source)
                _coconut_case_n_0 = _coconut_case_item_0  #230 (line in Coconut source)
                if _coconut_case_n_0 < 0:  #230 (line in Coconut source)
                    return 1 / _coconut_case_self_1**-_coconut_case_n_0  #230 (line in Coconut source)
            _coconut_case_item_1 = power  #231 (line in Coconut source)
            if _coconut.bool():  #231 (line in Coconut source)
                _coconut_case_self_2 = _coconut_sentinel  #231 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, int)  #231 (line in Coconut source)
                _coconut_case_n_1 = _coconut_case_item_1  #231 (line in Coconut source)
                if _coconut_case_n_1 % 2:  #231 (line in Coconut source)
                    return mapMonotonic(lambda x: x**_coconut_case_n_1, _coconut_case_self_2)  #231 (line in Coconut source)
            if _coconut.isinstance(power, int):  #232 (line in Coconut source)
                _coconut_case_self_3 = _coconut_case_n_2 = _coconut_sentinel  #232 (line in Coconut source)
                return mapMonotonic(lambda x: x**_coconut_case_n_2, abs(_coconut_case_self_3))  #232 (line in Coconut source)
            _coconut_case_self_4 = _coconut_sentinel  #233 (line in Coconut source)
            return _power(_coconut_case_self_4._real(), _alike(_coconut_case_self_4, power)[1]._real())  #233 (line in Coconut source)

    else:  #221 (line in Coconut source)
        @_coconut_tco  #221 (line in Coconut source)
        @_coconut_match_params('0 self, power', {"power": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #221 (line in Coconut source)
        def __pow__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)
            """
        i ** n for an int is the powers of what's in i (which is less than i * i
        has in it, if some of it is negative), and otherwise it's Haskell's (**),
        for floats.
        """  #221 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #221 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #221 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #221 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #221 (line in Coconut source)
            if not _coconut_match_check_0:  #228 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_0 = True  #228 (line in Coconut source)
                if _coconut_match_check_0:  #228 (line in Coconut source)
                    self = _coconut_match_set_name_self  #228 (line in Coconut source)
                    if null(self):  #228 (line in Coconut source)

                        return self  #228 (line in Coconut source)
                    else:  #228 (line in Coconut source)
                        _coconut_match_check_0 = False  #228 (line in Coconut source)

            if not _coconut_match_check_0:  #229 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                    if _coconut_match_args[1] == 0:  #229 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_args[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_0 = True  #229 (line in Coconut source)
                if _coconut_match_check_0:  #229 (line in Coconut source)
                    self = _coconut_match_set_name_self  #229 (line in Coconut source)

                    return _coconut_tail_call_of(self._point)(1)  #229 (line in Coconut source)

            if not _coconut_match_check_0:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #230 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #230 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #230 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, int):  #230 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_0 = True  #230 (line in Coconut source)
                if _coconut_match_check_0:  #230 (line in Coconut source)
                    self = _coconut_match_set_name_self  #230 (line in Coconut source)
                    n = _coconut_match_set_name_n  #230 (line in Coconut source)
                    if n < 0:  #230 (line in Coconut source)

                        return 1 / self**-n  #230 (line in Coconut source)
                    else:  #230 (line in Coconut source)
                        _coconut_match_check_0 = False  #230 (line in Coconut source)

            if not _coconut_match_check_0:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #231 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #231 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #231 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, int):  #231 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_0 = True  #231 (line in Coconut source)
                if _coconut_match_check_0:  #231 (line in Coconut source)
                    self = _coconut_match_set_name_self  #231 (line in Coconut source)
                    n = _coconut_match_set_name_n  #231 (line in Coconut source)
                    if n % 2:  #231 (line in Coconut source)

                        return _coconut_tail_call_of(mapMonotonic)(lambda x: x**n, self)  #231 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut_match_check_0 = False  #231 (line in Coconut source)

            if not _coconut_match_check_0:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #232 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #232 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_4  #232 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, int):  #232 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
                if _coconut_match_check_0:  #232 (line in Coconut source)
                    self = _coconut_match_set_name_self  #232 (line in Coconut source)
                    n = _coconut_match_set_name_n  #232 (line in Coconut source)

                    return _coconut_tail_call_of(mapMonotonic)(lambda x: x**n, abs(self))  #232 (line in Coconut source)

            if not _coconut_match_check_0:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("power" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #233 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("power")  #233 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #233 (line in Coconut source)
                    _coconut_match_set_name_power = _coconut_match_temp_7  #233 (line in Coconut source)
                    if not _coconut_match_kwargs:  #233 (line in Coconut source)
                        _coconut_match_check_0 = True  #233 (line in Coconut source)
                if _coconut_match_check_0:  #233 (line in Coconut source)
                    self = _coconut_match_set_name_self  #233 (line in Coconut source)
                    power = _coconut_match_set_name_power  #233 (line in Coconut source)

                    return _coconut_tail_call_of(_power)(self._real(), _alike(self, power)[1]._real())  #233 (line in Coconut source)


            if _coconut_match_check_0 is False:  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pow__', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




    def __rpow__(self, base: T.Any) -> T.Any:  #235 (line in Coconut source)
        return self._point(base)**self  #235 (line in Coconut source)

    # Floating's functions:


    def __exp__(self) -> Interval[float]:  #239 (line in Coconut source)
        return _increasing(exp, self) & ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))  #239 (line in Coconut source)


    @_coconut_tco  #241 (line in Coconut source)
    def __log__(self) -> Interval[float]:  #241 (line in Coconut source)
        positive = self._real() & ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))  #242 (line in Coconut source)
        if not null(positive):  #246 (line in Coconut source)
            return _coconut_tail_call_of(interval)(*(  #243 (line in Coconut source)
                (NegInf(), Open()) if end == 0 else (fmap(log, end), closed)  #244 (line in Coconut source)
                for end, closed in (positive.lower, positive.upper)))  #245 (line in Coconut source)
        return empty  #246 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def __sqrt__(self) -> Interval[float]:  #248 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(  #248 (line in Coconut source)
            sqrt, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)))  #249 (line in Coconut source)


    @_coconut_tco  #252 (line in Coconut source)
    def __sin__(self) -> Interval[float]:  #252 (line in Coconut source)
        return _coconut_tail_call_of(cos)(_math.pi / 2 - self._real())  #252 (line in Coconut source)


    @_coconut_tco  #254 (line in Coconut source)
    def __cos__(self) -> Interval[float]:  #254 (line in Coconut source)
        return _coconut_tail_call_of(_cos)(self._real())  #254 (line in Coconut source)


    @_coconut_tco  #256 (line in Coconut source)
    def __tan__(self) -> Interval[float]:  #256 (line in Coconut source)
        return _coconut_tail_call_of(_tan)(self._real())  #256 (line in Coconut source)


    @_coconut_tco  #258 (line in Coconut source)
    def __asin__(self) -> Interval[float]:  #258 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(  #258 (line in Coconut source)
            asin, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)))  #259 (line in Coconut source)


    @_coconut_tco  #262 (line in Coconut source)
    def __acos__(self) -> Interval[float]:  #262 (line in Coconut source)
        return _coconut_tail_call_of(mapAntiMonotonic)(  #262 (line in Coconut source)
            acos, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)))  #263 (line in Coconut source)


    @_coconut_tco  #266 (line in Coconut source)
    def __atan__(self) -> Interval[float]:  #266 (line in Coconut source)
        low, high = fmap(atan, self.lower[0]), fmap(atan, self.upper[0])  #267 (line in Coconut source)
        if not null(self):  #271 (line in Coconut source)
            return _coconut_tail_call_of(interval)(  #268 (line in Coconut source)
                (-_math.pi / 2, Closed()) if isInfinite(low) else (low, self.lower[1]),  #269 (line in Coconut source)
                (_math.pi / 2, Closed()) if isInfinite(high) else (high, self.upper[1]))  #270 (line in Coconut source)
        return empty  #271 (line in Coconut source)


    @_coconut_tco  #273 (line in Coconut source)
    def __sinh__(self) -> Interval[float]:  #273 (line in Coconut source)
        return _coconut_tail_call_of(_increasing)(sinh, self)  #273 (line in Coconut source)


    @_coconut_tco  #275 (line in Coconut source)
    def __cosh__(self) -> Interval[float]:  #275 (line in Coconut source)
        return _coconut_tail_call_of(_increasing)(cosh, abs(self))  #275 (line in Coconut source)


    def __tanh__(self) -> Interval[float]:  #277 (line in Coconut source)
        return mapMonotonic(tanh, self._real()) & ((_coconut_op_U3c_U2e_U2e_U3c)(-1, 1))  #277 (line in Coconut source)


    @_coconut_tco  #281 (line in Coconut source)
    def __asinh__(self) -> Interval[float]:  #281 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(asinh, self._real())  #281 (line in Coconut source)


    @_coconut_tco  #283 (line in Coconut source)
    def __acosh__(self) -> Interval[float]:  #283 (line in Coconut source)
        return _coconut_tail_call_of(mapMonotonic)(  #283 (line in Coconut source)
            acosh, self._real() & ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)))  #284 (line in Coconut source)


    @_coconut_tco  #287 (line in Coconut source)
    def __atanh__(self) -> Interval[float]:  #287 (line in Coconut source)
        inside = self._real() & ((_coconut_op_U3c_U2e_U2e_U3c)(-1, 1))  #288 (line in Coconut source)
        if not null(inside):  #292 (line in Coconut source)
            return _coconut_tail_call_of(interval)(*(  #289 (line in Coconut source)
                (end * inf, Open()) if abs(end) == 1 else (fmap(atanh, end), closed)  #290 (line in Coconut source)
                for end, closed in (inside.lower, inside.upper)))  #291 (line in Coconut source)
        return empty  #292 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #289 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #289 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #296 (line in Coconut source)
if TYPE_CHECKING:  #296 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.data_own.contains, _coconut.typing.Tuple['Bound[_coconut_typevar_A_2]', 'Bound[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #296 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #296 (line in Coconut source)
        def __new__(cls, lower: 'Bound[_coconut_typevar_A_2]', upper: 'Bound[_coconut_typevar_A_2]'):  #296 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def lower(self) -> 'Bound[_coconut_typevar_A_2]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def upper(self) -> 'Bound[_coconut_typevar_A_2]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.NamedTuple("Interval", [("lower", 'Bound[_coconut_typevar_A_2]'), ("upper", 'Bound[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #296 (line in Coconut source)
        __slots__ = ()  #296 (line in Coconut source)
@deriving(Ord)  #295 (line in Coconut source)
class Interval(_coconut_data_fields_Interval[_coconut_typevar_A_2], AnyInterval[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #296 (line in Coconut source)
    """
    An interval, made by interval, the operators, whole, empty, or singleton
    (rather than from this, which doesn't check its ends).
    """  #300 (line in Coconut source)

    # (tuple's come before a base class's)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #296 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        lower: Bound[_coconut_typevar_A_2]  #296 (line in Coconut source)
        upper: Bound[_coconut_typevar_A_2]  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)

    @_coconut_tco  #303 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #303 (line in Coconut source)
        return _coconut_tail_call_of(member)(x, self)  #303 (line in Coconut source)


    @_coconut_tco  #305 (line in Coconut source)
    def __repr__(self) -> str:  #305 (line in Coconut source)
        return _coconut_tail_call_of(_python)(self)  #305 (line in Coconut source)


    @_coconut_tco  #307 (line in Coconut source)
    def _with(self, lower: (_coconut.typing.Tuple[T.Any, Boundary]), upper: (_coconut.typing.Tuple[T.Any, Boundary])) -> T.Self:  #307 (line in Coconut source)
        return _coconut_tail_call_of(interval)(lower, upper)  # type: ignore  #308 (line in Coconut source)


    def _real(self) -> Interval[_coconut_typevar_A_2]:  #310 (line in Coconut source)
        return self  #310 (line in Coconut source)


    @staticmethod  #312 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Interval[T.Any], str])]:  #313 (line in Coconut source)
        return [(empty, rest) for token, rest in lex(s) if token == "empty"] or [  #314 (line in Coconut source)
            (i, rest) for i, rest in readsPrec(d, s) if (isinstance)(i, Interval)]  #315 (line in Coconut source)


    @_coconut_tco  #318 (line in Coconut source)
    def _pickup(self) -> Maybe[T.Any]:  #318 (line in Coconut source)
        (low, in1), (high, in2) = self.lower, self.upper  #319 (line in Coconut source)
        if null(self):  #320 (line in Coconut source)
            return _coconut_tail_call_of(Nothing)()  #321 (line in Coconut source)
        _coconut_case_match_to_0 = (low, high)  #322 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #323 (line in Coconut source)
        if TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #323 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #323 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #323 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #323 (line in Coconut source)
            x = _coconut_sentinel  #323 (line in Coconut source)
            y = _coconut_sentinel  #323 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #323 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_0[0]  #323 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_0[1]  #323 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_8, Finite)) and (_coconut.isinstance(_coconut_match_temp_9, Finite)):  #323 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #323 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10[0]  #323 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11[0]  #323 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #323 (line in Coconut source)
        if _coconut_case_match_check_0:  #323 (line in Coconut source)
            x = _coconut_match_set_name_x  #323 (line in Coconut source)
            y = _coconut_match_set_name_y  #323 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #323 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #323 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #323 (line in Coconut source)
            middle: T.Any = x if x == y else x + (y - x) / 2  # type: ignore  #324 (line in Coconut source)
            return _coconut_tail_call_of(Just)(middle)  #325 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #326 (line in Coconut source)
            if not TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #326 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #326 (line in Coconut source)
                if TYPE_CHECKING:  #326 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #326 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #326 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #326 (line in Coconut source)
                    x = _coconut_sentinel  #326 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #326 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Finite):  #326 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #326 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #326 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #326 (line in Coconut source)
                if _coconut_case_match_check_0:  #326 (line in Coconut source)
                    x = _coconut_match_set_name_x  #326 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #326 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #326 (line in Coconut source)
                return _coconut_tail_call_of(Just)(x if in1 == Closed() else x + 1)  # type: ignore  #327 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #328 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #328 (line in Coconut source)
                if TYPE_CHECKING:  #328 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #328 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0[0], _coconut.unhandled_data_type(Finite, 1)[0] or Finite)  #328 (line in Coconut source)
                    _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #328 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #328 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #328 (line in Coconut source)
                    y = _coconut_sentinel  #328 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #328 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_case_match_to_0[1]  #328 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Finite):  #328 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #328 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_15[0]  #328 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #328 (line in Coconut source)
                if _coconut_case_match_check_0:  #328 (line in Coconut source)
                    y = _coconut_match_set_name_y  #328 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #328 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #328 (line in Coconut source)
                return _coconut_tail_call_of(Just)(y if in2 == Closed() else y - 1)  # type: ignore  #329 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #330 (line in Coconut source)
            return _coconut_tail_call_of(Just)(0)  #331 (line in Coconut source)


    def _touches(self, other: AnyInterval[_coconut_typevar_A_2]) -> bool:  #333 (line in Coconut source)
        return any(  #333 (line in Coconut source)
            (x == y and Closed() in (in1, in2)  #334 (line in Coconut source)
            for (x, in1), (y, in2) in (  #335 (line in Coconut source)
                (self.lower, other.upper), (self.upper, other.lower))))  #336 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #333 (line in Coconut source)

_nothing: (_coconut.typing.Tuple[T.Any, T.Any]) = ((PosInf(), Open()), (NegInf(), Open()))  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #341 (line in Coconut source)
_everything: (_coconut.typing.Tuple[T.Any, T.Any]) = ((NegInf(), Open()), (PosInf(), Open()))  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)


# Making intervals:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def interval(  #348 (line in Coconut source)
    lower: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_3], _coconut_typevar_A_3], Boundary]),  #349 (line in Coconut source)
    upper: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_3], _coconut_typevar_A_3], Boundary])  #350 (line in Coconut source)
    ) -> Interval[_coconut_typevar_A_3]:  #351 (line in Coconut source)
    """
    interval :: Ord r
             => (Extended r, Boundary)  -- lower bound and whether it is included
             -> (Extended r, Boundary)  -- upper bound and whether it is included
             -> Interval r
    """  #357 (line in Coconut source)
    low, high = extended(lower[0]), extended(upper[0])  #358 (line in Coconut source)
    in1 = lower[1] if isFinite(low) else Open()  #359 (line in Coconut source)
    in2 = upper[1] if isFinite(high) else Open()  #360 (line in Coconut source)
    if low < high or (low == high and in1 == in2 == Closed()):  #363 (line in Coconut source)
        return _coconut_tail_call_of(Interval)((low, in1), (high, in2))  #362 (line in Coconut source)
    return empty  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #348 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def fromUnorderedBounds(  #368 (line in Coconut source)
    p: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_4], _coconut_typevar_A_4], Boundary]),  #369 (line in Coconut source)
    q: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[_coconut_typevar_A_4], _coconut_typevar_A_4], Boundary])  #370 (line in Coconut source)
    ) -> Interval[_coconut_typevar_A_4]:  #371 (line in Coconut source)
    """
    fromUnorderedBounds :: Ord r
                        => (Extended r, Boundary) -> (Extended r, Boundary) -> Interval r
    -- interval, for two ends in either order
    """  #376 (line in Coconut source)
    if extended(p[0]) <= extended(q[0]):  #377 (line in Coconut source)
        return _coconut_tail_call_of(interval)(p, q)  #377 (line in Coconut source)
    return _coconut_tail_call_of(interval)(q, p)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromUnorderedBounds)  #368 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #380 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def closed(low: _coconut.typing.Union[Extended[_coconut_typevar_A_5], _coconut_typevar_A_5], high: _coconut.typing.Union[Extended[_coconut_typevar_A_5], _coconut_typevar_A_5]) -> Interval[_coconut_typevar_A_5]:  #380 (line in Coconut source)
    """
    closed, (<=..<=) :: Ord r => Extended r -> Extended r -> Interval r
    -- [low, high]
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Closed()), (high, Closed()))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closed)  #380 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def closedOpen(low: _coconut.typing.Union[Extended[_coconut_typevar_A_6], _coconut_typevar_A_6], high: _coconut.typing.Union[Extended[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Interval[_coconut_typevar_A_6]:  #388 (line in Coconut source)
    """
    closedOpen, (<=..<) :: Ord r => Extended r -> Extended r -> Interval r
    -- [low, high)
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Closed()), (high, Open()))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closedOpen)  #388 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def openClosed(low: _coconut.typing.Union[Extended[_coconut_typevar_A_7], _coconut_typevar_A_7], high: _coconut.typing.Union[Extended[_coconut_typevar_A_7], _coconut_typevar_A_7]) -> Interval[_coconut_typevar_A_7]:  #396 (line in Coconut source)
    """
    openClosed, (<..<=) :: Ord r => Extended r -> Extended r -> Interval r
    -- (low, high]
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Open()), (high, Closed()))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClosed)  #396 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #404 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def open(low: _coconut.typing.Union[Extended[_coconut_typevar_A_8], _coconut_typevar_A_8], high: _coconut.typing.Union[Extended[_coconut_typevar_A_8], _coconut_typevar_A_8]) -> Interval[_coconut_typevar_A_8]:  #404 (line in Coconut source)
    """
    open, (<..<) :: Ord r => Extended r -> Extended r -> Interval r
    -- (low, high)
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(interval)((low, Open()), (high, Open()))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(open)  #404 (line in Coconut source)


_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d = closed  #412 (line in Coconut source)
_coconut_op_U3c_U3d_U2e_U2e_U3c = closedOpen  #413 (line in Coconut source)
_coconut_op_U3c_U2e_U2e_U3c_U3d = openClosed  #414 (line in Coconut source)
_coconut_op_U3c_U2e_U2e_U3c = open  #415 (line in Coconut source)


#: empty :: Ord r => Interval r
empty: Interval[T.Any] = Interval(*_nothing)  #419 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #419 (line in Coconut source)

#: whole :: Ord r => Interval r
whole: Interval[T.Any] = Interval(*_everything)  #422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def singleton(x: _coconut_typevar_A_9) -> Interval[_coconut_typevar_A_9]:  #425 (line in Coconut source)
    """
    singleton :: Ord r => r -> Interval r
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(x, x)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #425 (line in Coconut source)


def _operator_of(i: AnyInterval[T.Any]) -> str:  #432 (line in Coconut source)
    return f"<{('=' if i.lower[1] == Closed() else '')}..<{('=' if i.upper[1] == Closed() else '')}"  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator_of)  #432 (line in Coconut source)


readable_function(interval, 2)  #436 (line in Coconut source)
readable_infix_constructors.update({  #437 (line in Coconut source)
    "<=..<=": (5, closed),  #438 (line in Coconut source)
    "<=..<": (5, closedOpen),  #439 (line in Coconut source)
    "<..<=": (5, openClosed),  #440 (line in Coconut source)
    "<..<": (5, open)})  #441 (line in Coconut source)


def _python(i: AnyInterval[T.Any]) -> str:  #445 (line in Coconut source)
    """An interval as the operator that makes it from plain values."""  #446 (line in Coconut source)
    low, high = ("-inf" if x == NegInf() else "inf" if x == inf else repr(x.x) for x in (i.lower[0], i.upper[0]))  # type: ignore  #447 (line in Coconut source)
    return "empty" if null(i) else f"{low} {_operator_of(i)} {high}"  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python)  #445 (line in Coconut source)


def _alike(a: T.Any, b: T.Any) -> (_coconut.typing.Tuple[AnyInterval[T.Any], AnyInterval[T.Any]]):  #454 (line in Coconut source)
    """a and b as intervals of the same type, if either of them is one."""  #455 (line in Coconut source)
    x = a if (isinstance)(a, AnyInterval) else b._point(a)  #456 (line in Coconut source)
    y = b if (isinstance)(b, AnyInterval) else x._point(b)  #457 (line in Coconut source)
    return (x, y) if type(x) is type(y) else (x._real(), y._real())  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alike)  #454 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _combined(a: T.Any, b: T.Any, ends: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #461 (line in Coconut source)
    """The interval with the ends that ends gives for a and b, unless one of them is empty."""  #462 (line in Coconut source)
    x, y = _alike(a, b)  #463 (line in Coconut source)
    return _coconut_tail_call_of(x._with)(*(_nothing if null(x) or null(y) else ends(x, y)))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #461 (line in Coconut source)


def _sum(p: Bound[T.Any], q: Bound[T.Any]) -> Bound[T.Any]:  #467 (line in Coconut source)
    return (p[0] + q[0], min(p[1], q[1]))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum)  #467 (line in Coconut source)


def _difference(p: Bound[T.Any], q: Bound[T.Any]) -> Bound[T.Any]:  #472 (line in Coconut source)
    return (p[0] - q[0], min(p[1], q[1]))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_difference)  #472 (line in Coconut source)


if TYPE_CHECKING:  #477 (line in Coconut source)
    def _product(p: Bound[T.Any], q: Bound[T.Any]) -> Bound[T.Any]:  #477 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #477 (line in Coconut source)
            if _coconut.isinstance(p, _coconut.tuple) and _coconut.len(p) == 2:  #477 (line in Coconut source)
                if _coconut.isinstance(q, _coconut.tuple) and _coconut.len(q) == 2:  #477 (line in Coconut source)
                    pass  #477 (line in Coconut source)
                else:  #477 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(q, q if not _coconut.isinstance(q, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #477 (line in Coconut source)
            else:  #477 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(p, p if not _coconut.isinstance(p, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #477 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((p,)))  #479 (line in Coconut source)
        _coconut_case_item_2 = p  #479 (line in Coconut source)
        if _coconut.bool():  #479 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #479 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #479 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #479 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Closed)  #479 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #479 (line in Coconut source)
            _coconut_case_p_0 = _coconut_case_item_2  #479 (line in Coconut source)
            if _coconut_case_x_0 == 0:  #479 (line in Coconut source)
                return _coconut_case_p_0  #479 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((q,)))  #480 (line in Coconut source)
        _coconut_case_item_4 = q  #480 (line in Coconut source)
        if _coconut.bool():  #480 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #480 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #480 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #480 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Closed)  #480 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #480 (line in Coconut source)
            _coconut_case_q_0 = _coconut_case_item_4  #480 (line in Coconut source)
            if _coconut_case_y_0 == 0:  #480 (line in Coconut source)
                return _coconut_case_q_0  #480 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((p,)))  #481 (line in Coconut source)
        _coconut_case_item_6 = p  #481 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((q,)))  #481 (line in Coconut source)
        _coconut_case_item_7 = q  #481 (line in Coconut source)
        if _coconut.bool():  #481 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #481 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #481 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #481 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #481 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            in1 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            in2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
            return (_coconut_case_x_1 * _coconut_case_y_1, min(in1, in2))  #481 (line in Coconut source)


        raise _coconut.NotImplementedError  #477 (line in Coconut source)
else:  #477 (line in Coconut source)
    @_coconut_match_params('0 p, q', {"p": 'Bound[T.Any]', "q": 'Bound[T.Any]', "return": 'Bound[T.Any]'})  #477 (line in Coconut source)
    def _product(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #477 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #477 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #477 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #477 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #477 (line in Coconut source)
        if not _coconut_match_check_1:  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #479 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #479 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #479 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #479 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16[1]  #479 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Closed):  #479 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, Closed, 'Closed', 0)  #479 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #479 (line in Coconut source)
                            if not _coconut_match_kwargs:  #479 (line in Coconut source)
                                _coconut_match_check_1 = True  #479 (line in Coconut source)
            if _coconut_match_check_1:  #479 (line in Coconut source)
                p = _coconut_match_set_name_p  #479 (line in Coconut source)
                x = _coconut_match_set_name_x  #479 (line in Coconut source)
                if x == 0:  #479 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #479 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, Closed()) as p, _ if x == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #479 (line in Coconut source)

                    return p  #479 (line in Coconut source)
                else:  #479 (line in Coconut source)
                    _coconut_match_check_1 = False  #479 (line in Coconut source)

        if not _coconut_match_check_1:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #480 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #480 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_19  #480 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_19[0]  #480 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[1]  #480 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Closed):  #480 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Closed, 'Closed', 0)  #480 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #480 (line in Coconut source)
                            if not _coconut_match_kwargs:  #480 (line in Coconut source)
                                _coconut_match_check_1 = True  #480 (line in Coconut source)
            if _coconut_match_check_1:  #480 (line in Coconut source)
                q = _coconut_match_set_name_q  #480 (line in Coconut source)
                y = _coconut_match_set_name_y  #480 (line in Coconut source)
                if y == 0:  #480 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #480 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (y, Closed()) as q if y == 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)

                    return q  #480 (line in Coconut source)
                else:  #480 (line in Coconut source)
                    _coconut_match_check_1 = False  #480 (line in Coconut source)

        if not _coconut_match_check_1:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 2:  #481 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #481 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #481 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2) and ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #481 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22[0]  #481 (line in Coconut source)
                    _coconut_match_set_name_in1 = _coconut_match_temp_22[1]  #481 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_23[0]  #481 (line in Coconut source)
                    _coconut_match_set_name_in2 = _coconut_match_temp_23[1]  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_1 = True  #481 (line in Coconut source)
            if _coconut_match_check_1:  #481 (line in Coconut source)
                x = _coconut_match_set_name_x  #481 (line in Coconut source)
                in1 = _coconut_match_set_name_in1  #481 (line in Coconut source)
                y = _coconut_match_set_name_y  #481 (line in Coconut source)
                in2 = _coconut_match_set_name_in2  #481 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #481 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, in1), (y, in2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)

                return (x * y, min(in1, in2))  #481 (line in Coconut source)



        if _coconut_match_check_1 is False:  #477 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _product', _coconut_match_args, _coconut_match_kwargs)  #477 (line in Coconut source)




@_coconut_tco  #484 (line in Coconut source)
def _one_like(*intervals: Interval[T.Any]) -> T.Any:  #484 (line in Coconut source)
    """1, as a fraction if any of the ends are, so that what it's divided by gives one too."""  #485 (line in Coconut source)
    ends = [  #486 (line in Coconut source)
        x.x for i in intervals for x, _ in (i.lower, i.upper) if (isinstance)(x, Finite)]  #487 (line in Coconut source)
    if any(((isinstance)(x, _Fraction) for x in ends)):  #489 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(1)  #489 (line in Coconut source)
    return 1  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_like)  #484 (line in Coconut source)


if TYPE_CHECKING:  #492 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    def _recip(one: T.Any, i: Interval[T.Any]) -> Interval[T.Any]:  #492 (line in Coconut source)
        """The interval of one / x for all x in an interval."""  #492 (line in Coconut source)

        if null(i) or i == singleton(0):  #495 (line in Coconut source)
            return empty  #495 (line in Coconut source)
        _coconut_case_i_0 = _coconut_sentinel  #496 (line in Coconut source)
        if _coconut_case_i_0.lower[0] < 0 < _coconut_case_i_0.upper[0]:  #496 (line in Coconut source)
            return whole  #496 (line in Coconut source)
        _coconut_case_i_1 = _coconut_sentinel  #497 (line in Coconut source)
        return interval(*_extremes([  #497 (line in Coconut source)
            (infinity, Open()) if end[0] == 0 else (one / end[0], end[1])  #498 (line in Coconut source)
            for end, infinity in ((_coconut_case_i_1.lower, inf), (_coconut_case_i_1.upper, NegInf()))]))  #499 (line in Coconut source)


else:  #492 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    @_coconut_match_params('0 one, i', {"one": 'T.Any', "i": 'Interval[T.Any]', "return": 'Interval[T.Any]'})  #492 (line in Coconut source)
    def _recip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #492 (line in Coconut source)
        """The interval of one / x for all x in an interval."""  #492 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #492 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #492 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #492 (line in Coconut source)
        if not _coconut_match_check_2:  #495 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #495 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #495 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #495 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_24  #495 (line in Coconut source)
                if not _coconut_match_kwargs:  #495 (line in Coconut source)
                    _coconut_match_check_2 = True  #495 (line in Coconut source)
            if _coconut_match_check_2:  #495 (line in Coconut source)
                i = _coconut_match_set_name_i  #495 (line in Coconut source)
                if null(i) or i == singleton(0):  #495 (line in Coconut source)

                    return empty  #495 (line in Coconut source)
                else:  #495 (line in Coconut source)
                    _coconut_match_check_2 = False  #495 (line in Coconut source)

        if not _coconut_match_check_2:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #496 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_25  #496 (line in Coconut source)
                if not _coconut_match_kwargs:  #496 (line in Coconut source)
                    _coconut_match_check_2 = True  #496 (line in Coconut source)
            if _coconut_match_check_2:  #496 (line in Coconut source)
                i = _coconut_match_set_name_i  #496 (line in Coconut source)
                if i.lower[0] < 0 < i.upper[0]:  #496 (line in Coconut source)

                    return whole  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut_match_check_2 = False  #496 (line in Coconut source)

        if not _coconut_match_check_2:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one")  #497 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #497 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_26  #497 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_27  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_2 = True  #497 (line in Coconut source)
            if _coconut_match_check_2:  #497 (line in Coconut source)
                one = _coconut_match_set_name_one  #497 (line in Coconut source)
                i = _coconut_match_set_name_i  #497 (line in Coconut source)

                return _coconut_tail_call_of(interval)(*_extremes([  #497 (line in Coconut source)
                    (infinity, Open()) if end[0] == 0 else (one / end[0], end[1])  #498 (line in Coconut source)
                    for end, infinity in ((i.lower, inf), (i.upper, NegInf()))]))  #499 (line in Coconut source)



        if _coconut_match_check_2 is False:  #492 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recip', _coconut_match_args, _coconut_match_kwargs)  #492 (line in Coconut source)




def _low_order(p: Bound[T.Any]) -> (_coconut.typing.Tuple[Extended[T.Any], bool]):  #503 (line in Coconut source)
    """What lower ends are ordered by: a closed one is less than an open one."""  #504 (line in Coconut source)
    return (p[0], p[1] == Open())  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low_order)  #503 (line in Coconut source)


def _extremes(ends: _coconut.typing.Sequence[Bound[T.Any]]) -> (_coconut.typing.Tuple[Bound[T.Any], Bound[T.Any]]):  #508 (line in Coconut source)
    return (min(ends, key=_low_order), max(ends))  #509 (line in Coconut source)


# What's in them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #508 (line in Coconut source)


def null(i: AnyInterval[T.Any]) -> bool:  #516 (line in Coconut source)
    """
    null :: Ord r => Interval r -> Bool
    """  #519 (line in Coconut source)
    return i.lower[0] > i.upper[0]  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #516 (line in Coconut source)


def isSingleton(i: AnyInterval[T.Any]) -> bool:  #523 (line in Coconut source)
    """
    isSingleton :: Ord r => Interval r -> Bool
    """  #526 (line in Coconut source)
    return i.lower[0] == i.upper[0]  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSingleton)  #523 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #530 (line in Coconut source)

@_coconut_tco  #534 (line in Coconut source)
def extractSingleton(i: AnyInterval[_coconut_typevar_A_10]) -> Maybe[_coconut_typevar_A_10]:  #530 (line in Coconut source)
    """
    extractSingleton :: Ord r => Interval r -> Maybe r
    -- the only thing in it, if there's just one
    """  #534 (line in Coconut source)
    if isSingleton(i):  # type: ignore  #535 (line in Coconut source)
        return _coconut_tail_call_of(Just)(i.lower[0].x)  # type: ignore  #535 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  # type: ignore  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractSingleton)  #530 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #538 (line in Coconut source)

def member(x: _coconut_typevar_A_11, i: AnyInterval[_coconut_typevar_A_11]) -> bool:  #538 (line in Coconut source)
    """
    member :: Ord r => r -> Interval r -> Bool
    -- (also written x in i)
    """  #542 (line in Coconut source)
    (low, in1), (high, in2) = i.lower, i.upper  #543 (line in Coconut source)
    return (  #544 (line in Coconut source)
        (low < x or (in1 == Closed() and low == x))  #545 (line in Coconut source)
        and (high > x or (in2 == Closed() and high == x)))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #538 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #550 (line in Coconut source)

def notMember(x: _coconut_typevar_A_12, i: AnyInterval[_coconut_typevar_A_12]) -> bool:  #550 (line in Coconut source)
    """
    notMember :: Ord r => r -> Interval r -> Bool
    """  #553 (line in Coconut source)
    return not member(x, i)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #550 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #557 (line in Coconut source)

def isSubsetOf(i: AnyInterval[_coconut_typevar_A_13], j: AnyInterval[_coconut_typevar_A_13]) -> bool:  #557 (line in Coconut source)
    """
    isSubsetOf :: Ord r => Interval r -> Interval r -> Bool
    """  #560 (line in Coconut source)
    return _low_order(i.lower) >= _low_order(j.lower) and i.upper <= j.upper  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #557 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #564 (line in Coconut source)

@_coconut_tco  #567 (line in Coconut source)
def isProperSubsetOf(i: AnyInterval[_coconut_typevar_A_14], j: AnyInterval[_coconut_typevar_A_14]) -> bool:  #564 (line in Coconut source)
    """
    isProperSubsetOf :: Ord r => Interval r -> Interval r -> Bool
    """  #567 (line in Coconut source)
    if TYPE_CHECKING:  #568 (line in Coconut source)
        return i != j and isSubsetOf(i, j)  #568 (line in Coconut source)
    else:  #568 (line in Coconut source)
        _coconut_tail_operand_0 = i != j  #568 (line in Coconut source)
        if not _coconut_tail_operand_0:  #568 (line in Coconut source)
            return _coconut_tail_operand_0  #568 (line in Coconut source)
        return _coconut_tail_call_of(isSubsetOf)(i, j)  #568 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #564 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #571 (line in Coconut source)

@_coconut_tco  #575 (line in Coconut source)
def isConnected(i: AnyInterval[_coconut_typevar_A_15], j: AnyInterval[_coconut_typevar_A_15]) -> bool:  #571 (line in Coconut source)
    """
    isConnected :: Ord r => Interval r -> Interval r -> Bool
    -- whether their union is an interval
    """  #575 (line in Coconut source)
    if TYPE_CHECKING:  #576 (line in Coconut source)
        return null(i) or null(j) or someEQ(i, j) or i._touches(j)  #576 (line in Coconut source)
    else:  #576 (line in Coconut source)
        _coconut_tail_operand_1 = null(i)  #576 (line in Coconut source)
        if _coconut_tail_operand_1:  #576 (line in Coconut source)
            return _coconut_tail_operand_1  #576 (line in Coconut source)
        _coconut_tail_operand_1 = null(j)  #576 (line in Coconut source)
        if _coconut_tail_operand_1:  #576 (line in Coconut source)
            return _coconut_tail_operand_1  #576 (line in Coconut source)
        _coconut_tail_operand_1 = someEQ(i, j)  #576 (line in Coconut source)
        if _coconut_tail_operand_1:  #576 (line in Coconut source)
            return _coconut_tail_operand_1  #576 (line in Coconut source)
        return _coconut_tail_call_of(i._touches)(j)  #576 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConnected)  #571 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #579 (line in Coconut source)

def lowerBound(i: AnyInterval[_coconut_typevar_A_16]) -> Extended[_coconut_typevar_A_16]:  #579 (line in Coconut source)
    """
    lowerBound :: Interval r -> Extended r
    -- (of an empty one, it's PosInf)
    """  #583 (line in Coconut source)
    return i.lower[0]  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBound)  #579 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #587 (line in Coconut source)

def upperBound(i: AnyInterval[_coconut_typevar_A_17]) -> Extended[_coconut_typevar_A_17]:  #587 (line in Coconut source)
    """
    upperBound :: Interval r -> Extended r
    """  #590 (line in Coconut source)
    return i.upper[0]  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBound)  #587 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #594 (line in Coconut source)

def lowerBound_(i: AnyInterval[_coconut_typevar_A_18]) -> Bound[_coconut_typevar_A_18]:  #594 (line in Coconut source)
    """
    lowerBound' :: Interval r -> (Extended r, Boundary)
    -- the lower bound, and whether it's in the interval
    """  #598 (line in Coconut source)
    return i.lower  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBound_)  #594 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #602 (line in Coconut source)

def upperBound_(i: AnyInterval[_coconut_typevar_A_19]) -> Bound[_coconut_typevar_A_19]:  #602 (line in Coconut source)
    """
    upperBound' :: Interval r -> (Extended r, Boundary)
    """  #605 (line in Coconut source)
    return i.upper  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBound_)  #602 (line in Coconut source)


if TYPE_CHECKING:  #609 (line in Coconut source)
    def width(i: AnyInterval[T.Any]) -> T.Any:  #609 (line in Coconut source)
        """
    width :: (Num r, Ord r) => Interval r -> r
    -- upper bound minus lower bound, which is an error for an unbounded one
    """  #609 (line in Coconut source)

        if null(i):  #615 (line in Coconut source)
            return 0  #615 (line in Coconut source)
        _coconut_case_i_2 = _coconut_sentinel  #616 (line in Coconut source)
        _coconut_case_match_to_1 = (_coconut_case_i_2.lower[0], _coconut_case_i_2.upper[0])  #617 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #618 (line in Coconut source)
        if TYPE_CHECKING:  #618 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #618 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #618 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #618 (line in Coconut source)
            x = _coconut_sentinel  #618 (line in Coconut source)
            y = _coconut_sentinel  #618 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #618 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #618 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1[1]  #618 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_28, Finite)) and (_coconut.isinstance(_coconut_match_temp_29, Finite)):  #618 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #618 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30[0]  #618 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31[0]  #618 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #618 (line in Coconut source)
        if _coconut_case_match_check_1:  #618 (line in Coconut source)
            x = _coconut_match_set_name_x  #618 (line in Coconut source)
            y = _coconut_match_set_name_y  #618 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #618 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #618 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #618 (line in Coconut source)
            return y - x  #619 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #620 (line in Coconut source)
            raise ValueError("Data.Interval.width: unbounded interval")  #621 (line in Coconut source)



        return None  #616 (line in Coconut source)
else:  #609 (line in Coconut source)
    @_coconut_match_params('0 i', {"i": 'AnyInterval[T.Any]', "return": 'T.Any'})  #609 (line in Coconut source)
    def width(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #609 (line in Coconut source)
        """
    width :: (Num r, Ord r) => Interval r -> r
    -- upper bound minus lower bound, which is an error for an unbounded one
    """  #609 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #609 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #609 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #609 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #609 (line in Coconut source)
        if not _coconut_match_check_3:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #615 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_32  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_3 = True  #615 (line in Coconut source)
            if _coconut_match_check_3:  #615 (line in Coconut source)
                i = _coconut_match_set_name_i  #615 (line in Coconut source)
                if null(i):  #615 (line in Coconut source)

                    return 0  #615 (line in Coconut source)
                else:  #615 (line in Coconut source)
                    _coconut_match_check_3 = False  #615 (line in Coconut source)

        if not _coconut_match_check_3:  #616 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #616 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #616 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #616 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_33  #616 (line in Coconut source)
                if not _coconut_match_kwargs:  #616 (line in Coconut source)
                    _coconut_match_check_3 = True  #616 (line in Coconut source)
            if _coconut_match_check_3:  #616 (line in Coconut source)
                i = _coconut_match_set_name_i  #616 (line in Coconut source)

                _coconut_case_match_to_1 = (i.lower[0], i.upper[0])  #617 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #618 (line in Coconut source)
                if TYPE_CHECKING:  #618 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #618 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #618 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #618 (line in Coconut source)
                    x = _coconut_sentinel  #618 (line in Coconut source)
                    y = _coconut_sentinel  #618 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #618 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_case_match_to_1[0]  #618 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_case_match_to_1[1]  #618 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_28, Finite)) and (_coconut.isinstance(_coconut_match_temp_29, Finite)):  #618 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #618 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_30[0]  #618 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_31[0]  #618 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #618 (line in Coconut source)
                if _coconut_case_match_check_1:  #618 (line in Coconut source)
                    x = _coconut_match_set_name_x  #618 (line in Coconut source)
                    y = _coconut_match_set_name_y  #618 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #618 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Finite(x), Finite(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #618 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #618 (line in Coconut source)
                    return y - x  #619 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #620 (line in Coconut source)
                    raise ValueError("Data.Interval.width: unbounded interval")  #621 (line in Coconut source)



        if _coconut_match_check_3 is False:  #609 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def width', _coconut_match_args, _coconut_match_kwargs)  #609 (line in Coconut source)




_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #624 (line in Coconut source)

@_coconut_tco  #628 (line in Coconut source)
def pickup(i: AnyInterval[_coconut_typevar_A_20]) -> Maybe[_coconut_typevar_A_20]:  #624 (line in Coconut source)
    """
    pickup :: (Real r, Fractional r) => Interval r -> Maybe r
    -- something that's in it, if anything is
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(i._pickup)()  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickup)  #624 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def simplestRationalWithin(i: AnyInterval[T.Any]) -> Maybe[_Fraction]:  #632 (line in Coconut source)
    """
    simplestRationalWithin :: RealFrac r => Interval r -> Maybe Rational
    -- the fraction in it with the smallest denominator (and then the smallest
    --  numerator), if there's anything in it
    """  #637 (line in Coconut source)
    exact = mapMonotonic(_Fraction, i._real())  #638 (line in Coconut source)
    if null(i):  #640 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #640 (line in Coconut source)
    if i.lower[0] >= 0 and 0 not in i:  #641 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_simplest(exact))  #641 (line in Coconut source)
    if i.upper[0] <= 0 and 0 not in i:  #642 (line in Coconut source)
        return _coconut_tail_call_of(Just)(-_simplest(-exact))  #642 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_Fraction(0))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplestRationalWithin)  #632 (line in Coconut source)


def _simplest(i: Interval[_Fraction]) -> _Fraction:  #647 (line in Coconut source)
    """The simplest fraction in an interval of positive ones."""  #648 (line in Coconut source)
    whole_part = _Fraction(_math.floor(i.lower[0].x))  # type: ignore  #649 (line in Coconut source)
    return (  #650 (line in Coconut source)
        whole_part if whole_part in i  #651 (line in Coconut source)
        else whole_part + 1 if whole_part + 1 in i  #652 (line in Coconut source)
        else whole_part + 1 / _simplest(1 / (i - whole_part)))  #653 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplest)  #647 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", bound='AnyInterval[T.Any]', infer_variance=True)  #660 (line in Coconut source)

@_coconut_tco  #664 (line in Coconut source)
def intersection(i: _coconut_typevar_I_0, j: T.Any) -> _coconut_typevar_I_0:  #660 (line in Coconut source)
    """
    intersection :: Ord r => Interval r -> Interval r -> Interval r
    -- (also written i & j)
    """  #664 (line in Coconut source)
    a, b = _alike(i, j)  #665 (line in Coconut source)
    return _coconut_tail_call_of(a._with)(max(a.lower, b.lower, key=_low_order), min(a.upper, b.upper))  # type: ignore  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #660 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #669 (line in Coconut source)

def intersections(intervals: _coconut.typing.Iterable[Interval[_coconut_typevar_A_21]]) -> Interval[_coconut_typevar_A_21]:  #669 (line in Coconut source)
    """
    intersections :: Ord r => [Interval r] -> Interval r
    """  #672 (line in Coconut source)
    return reduce(intersection, intervals, whole)  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #669 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", bound='AnyInterval[T.Any]', infer_variance=True)  #676 (line in Coconut source)

@_coconut_tco  #680 (line in Coconut source)
def hull(i: _coconut_typevar_I_1, j: T.Any) -> _coconut_typevar_I_1:  #676 (line in Coconut source)
    """
    hull :: Ord r => Interval r -> Interval r -> Interval r
    -- the smallest interval that both of them are in (also written i | j)
    """  #680 (line in Coconut source)
    a, b = _alike(i, j)  #681 (line in Coconut source)
    return _coconut_tail_call_of(a._with)(min(a.lower, b.lower, key=_low_order), max(a.upper, b.upper))  # type: ignore  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hull)  #676 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #685 (line in Coconut source)

def hulls(intervals: _coconut.typing.Iterable[Interval[_coconut_typevar_A_22]]) -> Interval[_coconut_typevar_A_22]:  #685 (line in Coconut source)
    """
    hulls :: Ord r => [Interval r] -> Interval r
    """  #688 (line in Coconut source)
    return reduce(hull, intervals, empty)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hulls)  #685 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", bound='AnyInterval[T.Any]', infer_variance=True)  #692 (line in Coconut source)

def _hulls_like(i: _coconut_typevar_I_2, intervals: _coconut.typing.Iterable[T.Any]) -> _coconut_typevar_I_2:  #692 (line in Coconut source)
    """The hull of any number of intervals, which is of the same type as i if there are none."""  #693 (line in Coconut source)
    return reduce(hull, intervals, i._with(*_nothing))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hulls_like)  #692 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", bound='AnyInterval[T.Any]', infer_variance=True)  #697 (line in Coconut source)

@_coconut_tco  #701 (line in Coconut source)
def pointwiseMin(i: _coconut_typevar_I_3, j: T.Any) -> _coconut_typevar_I_3:  #697 (line in Coconut source)
    """
    pointwiseMin :: Ord r => Interval r -> Interval r -> Interval r
    -- the least of each thing in i and each one in j
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(i, j, lambda a, b: (  #702 (line in Coconut source)
        min(a.lower, b.lower, key=_low_order), min(a.upper, b.upper)))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointwiseMin)  #697 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", bound='AnyInterval[T.Any]', infer_variance=True)  #707 (line in Coconut source)

@_coconut_tco  #710 (line in Coconut source)
def pointwiseMax(i: _coconut_typevar_I_4, j: T.Any) -> _coconut_typevar_I_4:  #707 (line in Coconut source)
    """
    pointwiseMax :: Ord r => Interval r -> Interval r -> Interval r
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(_combined)(i, j, lambda a, b: (  #711 (line in Coconut source)
        max(a.lower, b.lower, key=_low_order), max(a.upper, b.upper)))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointwiseMax)  #707 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def mapMonotonic(func: _coconut.typing.Callable[[T.Any], T.Any], i: AnyInterval[T.Any]) -> T.Any:  #716 (line in Coconut source)
    """
    mapMonotonic :: (Ord a, Ord b) => (a -> b) -> Interval a -> Interval b
    -- for a function that's strictly increasing
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(i._with)(_mapped(func, i.lower), _mapped(func, i.upper))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMonotonic)  #716 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def mapAntiMonotonic(func: _coconut.typing.Callable[[T.Any], T.Any], i: AnyInterval[T.Any]) -> T.Any:  #724 (line in Coconut source)
    """
    mapAntiMonotonic :: (Ord a, Ord b) => (a -> b) -> Interval a -> Interval b
    -- for a function that's strictly decreasing
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(i._with)(*(  #729 (line in Coconut source)
        _nothing  #730 (line in Coconut source)
        if null(i)  #731 (line in Coconut source)
        else (_flipped(_mapped(func, i.upper)), _flipped(_mapped(func, i.lower)))))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAntiMonotonic)  #724 (line in Coconut source)


if TYPE_CHECKING:  #736 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], p: Bound[T.Any]) -> Bound[T.Any]:  #736 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #738 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((p,)))  #738 (line in Coconut source)
        if _coconut.isinstance(p, _coconut.abc.Sequence) and not _coconut.isinstance(p, (_coconut.str, _coconut.bytes)) and _coconut.len(p) == 2 and _coconut.bool():  #738 (line in Coconut source)
            _coconut_case_item_8 = p[0]  # pyright: ignore[reportGeneralTypeIssues]  #738 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Finite)  #738 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Finite)(_coconut_case_item_8))[0]  #738 (line in Coconut source)
            closed = p[1]  # pyright: ignore[reportGeneralTypeIssues]  #738 (line in Coconut source)
            return (extended(func(x)), closed)  #738 (line in Coconut source)
        _coconut_case_p_1 = _coconut_sentinel  #739 (line in Coconut source)
        return _coconut_case_p_1  #739 (line in Coconut source)


else:  #736 (line in Coconut source)
    @_coconut_match_params('0 func, p', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "p": 'Bound[T.Any]', "return": 'Bound[T.Any]'})  #736 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #736 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #736 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #736 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #736 (line in Coconut source)
        if not _coconut_match_check_4:  #738 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #738 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #738 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #738 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #738 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34[0]  #738 (line in Coconut source)
                    _coconut_match_set_name_closed = _coconut_match_temp_34[1]  #738 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Finite):  #738 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #738 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #738 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #738 (line in Coconut source)
                            if not _coconut_match_kwargs:  #738 (line in Coconut source)
                                _coconut_match_check_4 = True  #738 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #738 (line in Coconut source)
                            _coconut_match_check_4 = None  #738 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_35, Finite, 'Finite', 1, ())  #738 (line in Coconut source)
            if _coconut_match_check_4:  #738 (line in Coconut source)
                func = _coconut_match_set_name_func  #738 (line in Coconut source)
                x = _coconut_match_set_name_x  #738 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #738 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #738 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, (Finite(x), closed))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #738 (line in Coconut source)

                return (extended(func(x)), closed)  #738 (line in Coconut source)

        if not _coconut_match_check_4:  #739 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #739 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_37  #739 (line in Coconut source)
                if not _coconut_match_kwargs:  #739 (line in Coconut source)
                    _coconut_match_check_4 = True  #739 (line in Coconut source)
            if _coconut_match_check_4:  #739 (line in Coconut source)
                p = _coconut_match_set_name_p  #739 (line in Coconut source)

                return p  #739 (line in Coconut source)



        if not _coconut_match_check_4:  #736 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #736 (line in Coconut source)




def _flipped(p: Bound[T.Any]) -> Bound[T.Any]:  #742 (line in Coconut source)
    return p if isFinite(p[0]) else (-p[0], p[1])  #742 (line in Coconut source)


# Comparing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #742 (line in Coconut source)


def allLT(i: T.Any, j: T.Any) -> bool:  #748 (line in Coconut source)
    """
    allLT, (<!) :: Ord r => Interval r -> Interval r -> Bool
    -- whether x < y for all x in i and y in j. As in all of these, a plain
    --  value is an interval of just that.
    """  #753 (line in Coconut source)
    a, b = _alike(i, j)  #754 (line in Coconut source)
    (high, in1), (low, in2) = a.upper, b.lower  #755 (line in Coconut source)
    return high < low or (high == low and (isInfinite(high) or Open() in (in1, in2)))  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLT)  #748 (line in Coconut source)


def allLE(i: T.Any, j: T.Any) -> bool:  #759 (line in Coconut source)
    """
    allLE, (<=!) :: Ord r => Interval r -> Interval r -> Bool
    """  #762 (line in Coconut source)
    a, b = _alike(i, j)  #763 (line in Coconut source)
    return a.upper[0] <= b.lower[0]  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allLE)  #759 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def allEQ(i: T.Any, j: T.Any) -> bool:  #767 (line in Coconut source)
    """
    allEQ, (==!) :: Ord r => Interval r -> Interval r -> Bool
    """  #770 (line in Coconut source)
    if TYPE_CHECKING:  #771 (line in Coconut source)
        return allLE(i, j) and allGE(i, j)  #771 (line in Coconut source)
    else:  #771 (line in Coconut source)
        _coconut_tail_operand_2 = allLE(i, j)  #771 (line in Coconut source)
        if not _coconut_tail_operand_2:  #771 (line in Coconut source)
            return _coconut_tail_operand_2  #771 (line in Coconut source)
        return _coconut_tail_call_of(allGE)(i, j)  #771 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(allEQ)  #767 (line in Coconut source)


@_coconut_tco  #774 (line in Coconut source)
def allNE(i: T.Any, j: T.Any) -> bool:  #774 (line in Coconut source)
    """
    allNE, (/=!) :: Ord r => Interval r -> Interval r -> Bool
    """  #777 (line in Coconut source)
    return _coconut_tail_call_of(null)(intersection(*_alike(i, j)))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allNE)  #774 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def allGE(i: T.Any, j: T.Any) -> bool:  #781 (line in Coconut source)
    """
    allGE, (>=!) :: Ord r => Interval r -> Interval r -> Bool
    """  #784 (line in Coconut source)
    return _coconut_tail_call_of(allLE)(j, i)  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allGE)  #781 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def allGT(i: T.Any, j: T.Any) -> bool:  #788 (line in Coconut source)
    """
    allGT, (>!) :: Ord r => Interval r -> Interval r -> Bool
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(allLT)(j, i)  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allGT)  #788 (line in Coconut source)


def someLT(i: T.Any, j: T.Any) -> bool:  #795 (line in Coconut source)
    """
    someLT, (<?) :: Ord r => Interval r -> Interval r -> Bool
    -- whether x < y for some x in i and y in j
    """  #799 (line in Coconut source)
    a, b = _alike(i, j)  #800 (line in Coconut source)
    return a.lower[0] < b.upper[0]  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someLT)  #795 (line in Coconut source)


def someLE(i: T.Any, j: T.Any) -> bool:  #804 (line in Coconut source)
    """
    someLE, (<=?) :: Ord r => Interval r -> Interval r -> Bool
    """  #807 (line in Coconut source)
    a, b = _alike(i, j)  #808 (line in Coconut source)
    (low, in1), (high, in2) = a.lower, b.upper  #809 (line in Coconut source)
    return low < high or (low == high and in1 == in2 == Closed())  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someLE)  #804 (line in Coconut source)


def someEQ(i: T.Any, j: T.Any) -> bool:  #813 (line in Coconut source)
    """
    someEQ, (==?) :: Ord r => Interval r -> Interval r -> Bool
    """  #816 (line in Coconut source)
    return not allNE(i, j)  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someEQ)  #813 (line in Coconut source)


def someNE(i: T.Any, j: T.Any) -> bool:  #820 (line in Coconut source)
    """
    someNE, (/=?) :: Ord r => Interval r -> Interval r -> Bool
    """  #823 (line in Coconut source)
    a, b = _alike(i, j)  #824 (line in Coconut source)
    return not (null(a) or null(b) or (a == b and isSingleton(a)))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someNE)  #820 (line in Coconut source)


@_coconut_tco  #828 (line in Coconut source)
def someGE(i: T.Any, j: T.Any) -> bool:  #828 (line in Coconut source)
    """
    someGE, (>=?) :: Ord r => Interval r -> Interval r -> Bool
    """  #831 (line in Coconut source)
    return _coconut_tail_call_of(someLE)(j, i)  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someGE)  #828 (line in Coconut source)


@_coconut_tco  #835 (line in Coconut source)
def someGT(i: T.Any, j: T.Any) -> bool:  #835 (line in Coconut source)
    """
    someGT, (>?) :: Ord r => Interval r -> Interval r -> Bool
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(someLT)(j, i)  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someGT)  #835 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def findLT(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #842 (line in Coconut source)
    """
    findLT, (<??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    -- an x in i and a y in j with x < y, if there are any
    """  #846 (line in Coconut source)
    a, b = _alike(i, j)  #847 (line in Coconut source)
    if not someLT(a, b):  #848 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #849 (line in Coconut source)
    _coconut_case_match_to_2 = pickup(intersection(a, b))  #850 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #851 (line in Coconut source)
    if TYPE_CHECKING:  #851 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #851 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #851 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #851 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #851 (line in Coconut source)
            _coconut_case_match_check_2 = True  #851 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #851 (line in Coconut source)
        return _coconut_tail_call_of(_pair)(a, b)  #852 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #853 (line in Coconut source)
        if TYPE_CHECKING:  #853 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #853 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_sentinel  #853 (line in Coconut source)
            z = _coconut_sentinel  #853 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #853 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #853 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #853 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_39[0]  #853 (line in Coconut source)
                _coconut_case_match_check_2 = True  #853 (line in Coconut source)
        if _coconut_case_match_check_2:  #853 (line in Coconut source)
            z = _coconut_match_set_name_z  #853 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #853 (line in Coconut source)
            below = a & a._with((NegInf(), Open()), (z, Open()))  #854 (line in Coconut source)
            above = b & b._with((z, Open()), (inf, Open()))  #855 (line in Coconut source)
            if null(below):  #857 (line in Coconut source)
                return _coconut_tail_call_of(_pair)(a._point(z), above)  #857 (line in Coconut source)
            return _coconut_tail_call_of(_pair)(below, b._point(z))  #857 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #850 (line in Coconut source)
        if TYPE_CHECKING:  #850 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #850 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #850 (line in Coconut source)
                _coconut.match_already_handled()  #850 (line in Coconut source)
            else:  #850 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #850 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #850 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findLT)  #842 (line in Coconut source)


@_coconut_tco  #861 (line in Coconut source)
def findLE(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #861 (line in Coconut source)
    """
    findLE, (<=??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #864 (line in Coconut source)
    a, b = _alike(i, j)  #865 (line in Coconut source)
    if someEQ(a, b):  #866 (line in Coconut source)
        return _coconut_tail_call_of(findEQ)(a, b)  #866 (line in Coconut source)
    if allLE(a, b):  #866 (line in Coconut source)
        return _coconut_tail_call_of(_pair)(a, b)  #866 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findLE)  #861 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def findEQ(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #869 (line in Coconut source)
    """
    findEQ, (==??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda x: (x, x), pickup(intersection(*_alike(i, j))))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findEQ)  #869 (line in Coconut source)


@_coconut_tco  #876 (line in Coconut source)
def findNE(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #876 (line in Coconut source)
    """
    findNE, (/=??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #879 (line in Coconut source)
    if someLT(i, j):  #880 (line in Coconut source)
        return _coconut_tail_call_of(findLT)(i, j)  #880 (line in Coconut source)
    return _coconut_tail_call_of(findGT)(i, j)  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findNE)  #876 (line in Coconut source)


@_coconut_tco  #883 (line in Coconut source)
def findGE(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #883 (line in Coconut source)
    """
    findGE, (>=??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    -- an x in i and a y in j with x >= y
    """  #887 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(swap, findLE(j, i))  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findGE)  #883 (line in Coconut source)


@_coconut_tco  #891 (line in Coconut source)
def findGT(i: T.Any, j: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #891 (line in Coconut source)
    """
    findGT, (>??) :: (Real r, Fractional r) => Interval r -> Interval r -> Maybe (r, r)
    """  #894 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(swap, findLT(j, i))  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findGT)  #891 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def _pair(i: AnyInterval[T.Any], j: AnyInterval[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #898 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, y: (x, y), pickup(i), pickup(j))  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #898 (line in Coconut source)


_coconut_op_U3c_U21 = allLT  #902 (line in Coconut source)
_coconut_op_U3c_U3d_U21 = allLE  #903 (line in Coconut source)
_coconut_op_U3d_U3d_U21 = allEQ  #904 (line in Coconut source)
_coconut_op_U2f_U3d_U21 = allNE  #905 (line in Coconut source)
_coconut_op_U3e_U3d_U21 = allGE  #906 (line in Coconut source)
_coconut_op_U3e_U21 = allGT  #907 (line in Coconut source)
_coconut_op_U3c_U3f = someLT  #908 (line in Coconut source)
_coconut_op_U3c_U3d_U3f = someLE  #909 (line in Coconut source)
_coconut_op_U3d_U3d_U3f = someEQ  #910 (line in Coconut source)
_coconut_op_U2f_U3d_U3f = someNE  #911 (line in Coconut source)
_coconut_op_U3e_U3d_U3f = someGE  #912 (line in Coconut source)
_coconut_op_U3e_U3f = someGT  #913 (line in Coconut source)
_coconut_op_U3c_U3f_U3f = findLT  #914 (line in Coconut source)
_coconut_op_U3c_U3d_U3f_U3f = findLE  #915 (line in Coconut source)
_coconut_op_U3d_U3d_U3f_U3f = findEQ  #916 (line in Coconut source)
_coconut_op_U2f_U3d_U3f_U3f = findNE  #917 (line in Coconut source)
_coconut_op_U3e_U3d_U3f_U3f = findGE  #918 (line in Coconut source)
_coconut_op_U3e_U3f_U3f = findGT  #919 (line in Coconut source)


@_coconut_tco  #922 (line in Coconut source)
def relate(i: AnyInterval[T.Any], j: AnyInterval[T.Any]) -> Relation:  #922 (line in Coconut source)
    """
    relate :: Ord r => Interval r -> Interval r -> Relation
    -- how two intervals that aren't empty lie to each other (see
    --  Data.IntervalRelation)
    """  #927 (line in Coconut source)
    _coconut_case_match_to_3 = (isSubsetOf(i, j), isSubsetOf(j, i))  #928 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #929 (line in Coconut source)
    if TYPE_CHECKING:  #929 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #929 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #929 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] is True) and (_coconut_case_match_to_3[1] is True):  #929 (line in Coconut source)
        _coconut_case_match_check_3 = True  #929 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #929 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #929 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #929 (line in Coconut source)
        return _coconut_tail_call_of(Equal)()  #929 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #930 (line in Coconut source)
        if not TYPE_CHECKING:  #930 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence)) else -1  #930 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #930 (line in Coconut source)
            if TYPE_CHECKING:  #930 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #930 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #930 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] is True) and (_coconut_case_match_to_3[1] is False):  #930 (line in Coconut source)
                _coconut_case_match_check_3 = True  #930 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #930 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #930 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #930 (line in Coconut source)
            if i.lower == j.lower:  #931 (line in Coconut source)
                return _coconut_tail_call_of(Starts)()  #931 (line in Coconut source)
            if i.upper == j.upper:  #932 (line in Coconut source)
                return _coconut_tail_call_of(Finishes)()  #932 (line in Coconut source)
            return _coconut_tail_call_of(During)()  #933 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #935 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #935 (line in Coconut source)
            if TYPE_CHECKING:  #935 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #935 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #935 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2) and (_coconut_case_match_to_3[0] is False) and (_coconut_case_match_to_3[1] is True):  #935 (line in Coconut source)
                _coconut_case_match_check_3 = True  #935 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #935 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #935 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #935 (line in Coconut source)
            if i.lower == j.lower:  #936 (line in Coconut source)
                return _coconut_tail_call_of(StartedBy)()  #936 (line in Coconut source)
            if i.upper == j.upper:  #937 (line in Coconut source)
                return _coconut_tail_call_of(FinishedBy)()  #937 (line in Coconut source)
            return _coconut_tail_call_of(Contains)()  #938 (line in Coconut source)
    if someEQ(i, j):  #941 (line in Coconut source)
        if i.upper <= j.upper:  #941 (line in Coconut source)
            return _coconut_tail_call_of(Overlaps)()  #941 (line in Coconut source)
        return _coconut_tail_call_of(OverlappedBy)()  #941 (line in Coconut source)
    if i.upper <= j.upper:  #942 (line in Coconut source)
        if isConnected(i, j):  #942 (line in Coconut source)
            return _coconut_tail_call_of(JustBefore)()  #942 (line in Coconut source)
        return _coconut_tail_call_of(Before)()  #942 (line in Coconut source)
    if isConnected(i, j):  #943 (line in Coconut source)
        return _coconut_tail_call_of(JustAfter)()  #943 (line in Coconut source)
    return _coconut_tail_call_of(After)()  #943 (line in Coconut source)


# Functions of floats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relate)  #922 (line in Coconut source)


@_coconut_tco  #950 (line in Coconut source)
def _increasing(func: _coconut.typing.Callable[[float], float], i: AnyInterval[T.Any]) -> Interval[float]:  #950 (line in Coconut source)
    """mapMonotonic, for a function that gets too big for a float."""  #951 (line in Coconut source)

    @_coconut_tco  #953 (line in Coconut source)
    def safely(x: T.Any) -> float:  #953 (line in Coconut source)
        try:  #954 (line in Coconut source)
            return func(x)  #955 (line in Coconut source)
        except OverflowError:  #956 (line in Coconut source)
            return _coconut_tail_call_of(_math.copysign)(_math.inf, x)  #957 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safely, None, lambda: {"T": lambda: T, "float": lambda: float})  #953 (line in Coconut source)


    return _coconut_tail_call_of(mapMonotonic)(safely, i._real())  #959 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increasing)  #950 (line in Coconut source)


@_coconut_tco  #962 (line in Coconut source)
def _power(a: Interval[T.Any], b: Interval[T.Any]) -> Interval[T.Any]:  #962 (line in Coconut source)
    """
    a ** b: for negative numbers, only the powers that are integers are real ones.
    """  #965 (line in Coconut source)
    negative = a & ((_coconut_op_U3c_U2e_U2e_U3c)(NegInf(), 0))  #966 (line in Coconut source)
    return _coconut_tail_call_of(hulls)([  #967 (line in Coconut source)
        exp(log(a) * b),  #968 (line in Coconut source)
        _integral_powers(negative, b & ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))),  #969 (line in Coconut source)
        _integral_powers(1 / negative, -(b & ((_coconut_op_U3c_U2e_U2e_U3c)(NegInf(), 0)))),  #970 (line in Coconut source)
        *([singleton(1),] if 0 in b else []),  #971 (line in Coconut source)
        *([singleton(0),] if 0 in a and b.upper[0] > 0 else [])])  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #962 (line in Coconut source)


def _integral_powers(a: Interval[T.Any], b: Interval[T.Any]) -> Interval[T.Any]:  #976 (line in Coconut source)
    """The powers of negative numbers by the integers in an interval of positive ones."""  #977 (line in Coconut source)
    if null(a) or null(b):  #978 (line in Coconut source)
        return empty  #979 (line in Coconut source)
    least = _math.floor(b.lower[0].x)  # type: ignore  #980 (line in Coconut source)
    low = least if least in b else least + 1  #981 (line in Coconut source)
    _coconut_case_match_to_4 = b.upper[0]  #982 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #983 (line in Coconut source)
    if TYPE_CHECKING:  #983 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #983 (line in Coconut source)
        x = _coconut_sentinel  #983 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Finite):  #983 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_4, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #983 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #983 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #983 (line in Coconut source)
            _coconut_case_match_check_4 = True  #983 (line in Coconut source)
    if _coconut_case_match_check_4:  #983 (line in Coconut source)
        x = _coconut_match_set_name_x  #983 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #983 (line in Coconut source)
        most = _math.ceil(x)  #984 (line in Coconut source)
        high = most if most in b else most - 1  #985 (line in Coconut source)
        return (  #986 (line in Coconut source)
            empty if low > high  #987 (line in Coconut source)
            else a**low if low == high  #988 (line in Coconut source)
            else (a**low) | (a**(low + 1)) if a.lower[0] >= -1  #989 (line in Coconut source)
            else (a**high) | (a**(high - 1)))  #990 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #992 (line in Coconut source)
        return (a**low) | (a**(low + 1)) if a.lower[0] >= -1 else whole  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral_powers)  #976 (line in Coconut source)


@_coconut_tco  #996 (line in Coconut source)
def _cos(i: Interval[T.Any]) -> Interval[float]:  #996 (line in Coconut source)
    if null(i):  #997 (line in Coconut source)
        return empty  #998 (line in Coconut source)
    _coconut_case_match_to_5 = (i.lower, i.upper)  #999 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1000 (line in Coconut source)
    if TYPE_CHECKING:  #1000 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #1000 (line in Coconut source)
        _coconut_match_set_name_low = _coconut_sentinel  #1000 (line in Coconut source)
        _coconut_match_set_name_in1 = _coconut_sentinel  #1000 (line in Coconut source)
        _coconut_match_set_name_high = _coconut_sentinel  #1000 (line in Coconut source)
        _coconut_match_set_name_in2 = _coconut_sentinel  #1000 (line in Coconut source)
        low = _coconut_sentinel  #1000 (line in Coconut source)
        in1 = _coconut_sentinel  #1000 (line in Coconut source)
        high = _coconut_sentinel  #1000 (line in Coconut source)
        in2 = _coconut_sentinel  #1000 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #1000 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_case_match_to_5[0]  #1000 (line in Coconut source)
        _coconut_match_temp_42 = _coconut_case_match_to_5[1]  #1000 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2) and ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #1000 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_temp_41[0]  #1000 (line in Coconut source)
            _coconut_match_set_name_in1 = _coconut_match_temp_41[1]  #1000 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_temp_42[0]  #1000 (line in Coconut source)
            _coconut_match_set_name_in2 = _coconut_match_temp_42[1]  #1000 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_43, Finite)) and (_coconut.isinstance(_coconut_match_temp_44, Finite)):  #1000 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1000 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1000 (line in Coconut source)
                if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #1000 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_45[0]  #1000 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_46[0]  #1000 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #1000 (line in Coconut source)
    if _coconut_case_match_check_5:  #1000 (line in Coconut source)
        low = _coconut_match_set_name_low  #1000 (line in Coconut source)
        in1 = _coconut_match_set_name_in1  #1000 (line in Coconut source)
        high = _coconut_match_set_name_high  #1000 (line in Coconut source)
        in2 = _coconut_match_set_name_in2  #1000 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #1000 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((Finite(low), in1), (Finite(high), in2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1000 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1000 (line in Coconut source)
        turn = 2 * _math.pi  #1001 (line in Coconut source)
        cos1, cos2 = cos(low), cos(high)  #1002 (line in Coconut source)
        # whether each end is in the half of a turn where cos goes down
        down1, down2 = (  #1004 (line in Coconut source)
            ((x / turn) % 1, closed) < (1 / 2, Closed())  #1005 (line in Coconut source)
            for x, closed in ((low, in1), (high, in2)))  #1006 (line in Coconut source)
        if high - low >= turn:  #1008 (line in Coconut source)
            all_open = high - low == turn and in1 == in2 == Open()  #1009 (line in Coconut source)
            if all_open and cos1 == -1:  #1011 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3c_U2e_U2e_U3c_U3d))(-1, 1)  #1011 (line in Coconut source)
            if all_open and cos1 == 1:  #1012 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c))(-1, 1)  #1012 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1,  #1012 (line in Coconut source)
                1)  #1013 (line in Coconut source)
        highest = max((cos1, in1), (cos2, in2))  #1015 (line in Coconut source)
        lowest = min((cos1, in1), (cos2, in2), key=_low_order)  #1016 (line in Coconut source)
        if down1 and down2:  #1019 (line in Coconut source)
            if cos1 >= cos2:  #1018 (line in Coconut source)
                return _coconut_tail_call_of(interval)((cos2, in2), (cos1, in1))  #1018 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1, 1)  #1018 (line in Coconut source)
        if down1:  #1020 (line in Coconut source)
            return _coconut_tail_call_of(interval)((-1, Closed()), highest)  #1020 (line in Coconut source)
        if down2:  #1021 (line in Coconut source)
            return _coconut_tail_call_of(interval)(lowest, (1, Closed()))  #1021 (line in Coconut source)
        if cos1 > cos2:  #1022 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1, 1)  #1022 (line in Coconut source)
        return _coconut_tail_call_of(interval)((cos1, in1), (cos2, in2))  #1023 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1025 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(-1, 1)  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cos)  #996 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def _tan(i: Interval[T.Any]) -> Interval[float]:  #1029 (line in Coconut source)
    if null(i):  #1030 (line in Coconut source)
        return empty  #1031 (line in Coconut source)
    _coconut_case_match_to_6 = (i.lower, i.upper)  #1032 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1033 (line in Coconut source)
    if TYPE_CHECKING:  #1033 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_6,)))  #1033 (line in Coconut source)
        _coconut_match_set_name_low = _coconut_sentinel  #1033 (line in Coconut source)
        _coconut_match_set_name_in1 = _coconut_sentinel  #1033 (line in Coconut source)
        _coconut_match_set_name_high = _coconut_sentinel  #1033 (line in Coconut source)
        _coconut_match_set_name_in2 = _coconut_sentinel  #1033 (line in Coconut source)
        low = _coconut_sentinel  #1033 (line in Coconut source)
        in1 = _coconut_sentinel  #1033 (line in Coconut source)
        high = _coconut_sentinel  #1033 (line in Coconut source)
        in2 = _coconut_sentinel  #1033 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_6) == 2):  #1033 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_case_match_to_6[0]  #1033 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_case_match_to_6[1]  #1033 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2) and ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #1033 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_temp_47[0]  #1033 (line in Coconut source)
            _coconut_match_set_name_in1 = _coconut_match_temp_47[1]  #1033 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_temp_48[0]  #1033 (line in Coconut source)
            _coconut_match_set_name_in2 = _coconut_match_temp_48[1]  #1033 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_49, Finite)) and (_coconut.isinstance(_coconut_match_temp_50, Finite)):  #1033 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1033 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #1033 (line in Coconut source)
                if (_coconut_match_temp_51 is not None) and (_coconut_match_temp_52 is not None):  #1033 (line in Coconut source)
                    _coconut_match_set_name_low = _coconut_match_temp_51[0]  #1033 (line in Coconut source)
                    _coconut_match_set_name_high = _coconut_match_temp_52[0]  #1033 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #1033 (line in Coconut source)
    if _coconut_case_match_check_6:  #1033 (line in Coconut source)
        low = _coconut_match_set_name_low  #1033 (line in Coconut source)
        in1 = _coconut_match_set_name_in1  #1033 (line in Coconut source)
        high = _coconut_match_set_name_high  #1033 (line in Coconut source)
        in2 = _coconut_match_set_name_in2  #1033 (line in Coconut source)
    if _coconut_case_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #1033 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((Finite(low), in1), (Finite(high), in2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1033 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1033 (line in Coconut source)
        if high - low < _math.pi and tan(low) <= tan(high):  #1036 (line in Coconut source)
            return _coconut_tail_call_of(interval)((tan(low), in1), (tan(high), in2))  #1035 (line in Coconut source)
        return whole  #1037 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1039 (line in Coconut source)
        return whole  #1040 (line in Coconut source)


# Beside maps and sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tan)  #1029 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #1046 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #1046 (line in Coconut source)

@_coconut_tco  #1052 (line in Coconut source)
def restrictMapKeysToInterval(  #1046 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0],  #1047 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_0]  #1048 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #1049 (line in Coconut source)
    """
    restrictMapKeysToInterval :: Ord k => Map k a -> Interval k -> Map k a
    """  #1052 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in m.items() if member(k, i)})  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictMapKeysToInterval)  #1046 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #1056 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #1056 (line in Coconut source)

@_coconut_tco  #1062 (line in Coconut source)
def withoutMapKeysFromInterval(  #1056 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_1],  #1057 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]  #1058 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #1059 (line in Coconut source)
    """
    withoutMapKeysFromInterval :: Ord k => Interval k -> Map k a -> Map k a
    """  #1062 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in m.items() if not member(k, i)})  #1063 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutMapKeysFromInterval)  #1056 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #1066 (line in Coconut source)

def intersectionSetAndInterval(  #1066 (line in Coconut source)
    xs: T.AbstractSet[_coconut_typevar_K_2],  #1067 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_2]  #1068 (line in Coconut source)
    ) -> frozenset[_coconut_typevar_K_2]:  #1069 (line in Coconut source)
    """
    intersectionSetAndInterval :: Ord k => Set k -> Interval k -> Set k
    """  #1072 (line in Coconut source)
    return frozenset((x for x in xs if member(x, i)))  #1073 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionSetAndInterval)  #1066 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #1076 (line in Coconut source)

def differenceSetAndInterval(  #1076 (line in Coconut source)
    xs: T.AbstractSet[_coconut_typevar_K_3],  #1077 (line in Coconut source)
    i: AnyInterval[_coconut_typevar_K_3]  #1078 (line in Coconut source)
    ) -> frozenset[_coconut_typevar_K_3]:  #1079 (line in Coconut source)
    """
    differenceSetAndInterval :: Ord k => Set k -> Interval k -> Set k
    """  #1082 (line in Coconut source)
    return frozenset((x for x in xs if not member(x, i)))  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceSetAndInterval)  #1076 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d", "_coconut_op_U3c_U3d_U2e_U2e_U3c", "_coconut_op_U3c_U2e_U2e_U3c_U3d", "_coconut_op_U3c_U2e_U2e_U3c", "_coconut_op_U3c_U21", "_coconut_op_U3c_U3d_U21", "_coconut_op_U3d_U3d_U21", "_coconut_op_U2f_U3d_U21", "_coconut_op_U3e_U3d_U21", "_coconut_op_U3e_U21", "_coconut_op_U3c_U3f", "_coconut_op_U3c_U3d_U3f", "_coconut_op_U3d_U3d_U3f", "_coconut_op_U2f_U3d_U3f", "_coconut_op_U3e_U3d_U3f", "_coconut_op_U3e_U3f", "_coconut_op_U3c_U3f_U3f", "_coconut_op_U3c_U3d_U3f_U3f", "_coconut_op_U3d_U3d_U3f_U3f", "_coconut_op_U2f_U3d_U3f_U3f", "_coconut_op_U3e_U3d_U3f_U3f", "_coconut_op_U3e_U3f_U3f",  #1086 (line in Coconut source)
    "Extended",  #1109 (line in Coconut source)
    "Finite",  #1110 (line in Coconut source)
    "inf",  #1111 (line in Coconut source)
    "isFinite",  #1112 (line in Coconut source)
    "isInfinite",  #1113 (line in Coconut source)
    "NegInf",  #1114 (line in Coconut source)
    "PosInf",  #1115 (line in Coconut source)
    "toRealFloat",  #1116 (line in Coconut source)
    "fromRealFloat",  #1117 (line in Coconut source)
    "extended",  #1118 (line in Coconut source)
    "Boundary",  #1119 (line in Coconut source)
    "Open",  #1120 (line in Coconut source)
    "Closed",  #1121 (line in Coconut source)
    "Bound",  #1122 (line in Coconut source)
    "AnyInterval",  #1123 (line in Coconut source)
    "Interval",  #1124 (line in Coconut source)
    "interval",  #1125 (line in Coconut source)
    "fromUnorderedBounds",  #1126 (line in Coconut source)
    "closed",  #1127 (line in Coconut source)
    "closedOpen",  #1128 (line in Coconut source)
    "openClosed",  #1129 (line in Coconut source)
    "open",  #1130 (line in Coconut source)
    "empty",  #1131 (line in Coconut source)
    "whole",  #1132 (line in Coconut source)
    "singleton",  #1133 (line in Coconut source)
    "null",  #1134 (line in Coconut source)
    "isSingleton",  #1135 (line in Coconut source)
    "extractSingleton",  #1136 (line in Coconut source)
    "member",  #1137 (line in Coconut source)
    "notMember",  #1138 (line in Coconut source)
    "isSubsetOf",  #1139 (line in Coconut source)
    "isProperSubsetOf",  #1140 (line in Coconut source)
    "isConnected",  #1141 (line in Coconut source)
    "lowerBound",  #1142 (line in Coconut source)
    "upperBound",  #1143 (line in Coconut source)
    "lowerBound_",  #1144 (line in Coconut source)
    "upperBound_",  #1145 (line in Coconut source)
    "width",  #1146 (line in Coconut source)
    "pickup",  #1147 (line in Coconut source)
    "simplestRationalWithin",  #1148 (line in Coconut source)
    "intersection",  #1149 (line in Coconut source)
    "intersections",  #1150 (line in Coconut source)
    "hull",  #1151 (line in Coconut source)
    "hulls",  #1152 (line in Coconut source)
    "pointwiseMin",  #1153 (line in Coconut source)
    "pointwiseMax",  #1154 (line in Coconut source)
    "mapMonotonic",  #1155 (line in Coconut source)
    "mapAntiMonotonic",  #1156 (line in Coconut source)
    "allLT",  #1157 (line in Coconut source)
    "allLE",  #1158 (line in Coconut source)
    "allEQ",  #1159 (line in Coconut source)
    "allNE",  #1160 (line in Coconut source)
    "allGE",  #1161 (line in Coconut source)
    "allGT",  #1162 (line in Coconut source)
    "someLT",  #1163 (line in Coconut source)
    "someLE",  #1164 (line in Coconut source)
    "someEQ",  #1165 (line in Coconut source)
    "someNE",  #1166 (line in Coconut source)
    "someGE",  #1167 (line in Coconut source)
    "someGT",  #1168 (line in Coconut source)
    "findLT",  #1169 (line in Coconut source)
    "findLE",  #1170 (line in Coconut source)
    "findEQ",  #1171 (line in Coconut source)
    "findNE",  #1172 (line in Coconut source)
    "findGE",  #1173 (line in Coconut source)
    "findGT",  #1174 (line in Coconut source)
    "relate",  #1175 (line in Coconut source)
    "restrictMapKeysToInterval",  #1176 (line in Coconut source)
    "withoutMapKeysFromInterval",  #1177 (line in Coconut source)
    "intersectionSetAndInterval",  #1178 (line in Coconut source)
    "differenceSetAndInterval"]  #1179 (line in Coconut source)
