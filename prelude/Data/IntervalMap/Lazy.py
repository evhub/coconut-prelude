#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8aa385f2

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Data/IntervalMap/Lazy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IntervalMap.Lazy (from the data-interval package): maps from numbers, or
whatever else has an order, that have the same value for all of an interval.
Import it qualified:

    import prelude.Data.IntervalMap.Lazy as IntervalMap
    from prelude.Data.Interval import inf, operator <=..<
    from prelude.Data.Map import operator !, operator !?

    rates = IntervalMap.fromList([(0 <=..< 100, 0.1), (100 <=..< inf, 0.2)])
    rates ! 50, rates !? 150                            # 0.1, Just(0.2)
    IntervalMap.insert(50 <=..< 120, 0.15, rates)       # three intervals

An interval that's inserted takes the place of what was there before, and cuts
the intervals that it overlaps. Data.IntervalMap.Strict is the same, since values
here always are. (Data.IntervalMap.FingerTree is another package's maps, which
can have several values for the same place.)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #23 (line in Coconut source)
from prelude.base.show import showPrec  #24 (line in Coconut source)
from prelude.base.types import error  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Nothing  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.Data.Maybe import mapMaybe  #26 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  # NOQA (re-exported)  #27 (line in Coconut source)
import prelude.Data.Interval as I  #28 (line in Coconut source)
from prelude.Data import IntervalSet  #29 (line in Coconut source)
from prelude.Data.Interval import Interval  #30 (line in Coconut source)
from prelude.Data.Interval import _low_order  #30 (line in Coconut source)
from prelude.Data.IntervalSet import _beyond  #31 (line in Coconut source)
from prelude.Data.IntervalSet import _everything  #31 (line in Coconut source)
from prelude.Data.IntervalSet import _starting_by  #31 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_IntervalMap(_coconut.typing.Tuple['T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_0], _coconut_typevar_A_0]), ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('entries',)  #34 (line in Coconut source)
        def __new__(cls, entries: 'T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_0], _coconut_typevar_A_0]), ...]'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def entries(self) -> 'T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_0], _coconut_typevar_A_0]), ...]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_IntervalMap(_coconut.typing.NamedTuple("IntervalMap", [("entries", 'T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_0], _coconut_typevar_A_0]), ...]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class IntervalMap(_coconut_data_fields_IntervalMap[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
    """
    data IntervalMap r a
    -- made by fromList, singleton, whole, or empty; its field is its
    --  intervals and their values, in order. As a Functor and so on, it holds
    --  its values.
    """  #40 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('entries',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        entries: T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_0], _coconut_typevar_A_0]), ...]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #42 (line in Coconut source)
    def __contains__(self, k: T.Any) -> bool:  #42 (line in Coconut source)
        return _coconut_tail_call_of(member)(k, self)  #42 (line in Coconut source)


    def __at__(self, k: _coconut_typevar_K_0) -> _coconut_typevar_A_0:  #44 (line in Coconut source)
        _coconut_case_match_to_0 = lookup(k, self)  #45 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #46 (line in Coconut source)
            x = _coconut_sentinel  #46 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #46 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #46 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #46 (line in Coconut source)
                _coconut_case_match_check_0 = True  #46 (line in Coconut source)
        if _coconut_case_match_check_0:  #46 (line in Coconut source)
            x = _coconut_match_set_name_x  #46 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
            return x  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #48 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #48 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
                error("IntervalMap.!: given key is not an element in the map")  #49 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #45 (line in Coconut source)
                    _coconut.match_already_handled()  #45 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #45 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #45 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __atMaybe__(self, k: _coconut_typevar_K_0) -> Maybe[_coconut_typevar_A_0]:  #51 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(k, self)  #51 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #53 (line in Coconut source)
        shown = "fromList " + showPrec(11, [*self.entries,])  #54 (line in Coconut source)
        return lambda rest: (f"({shown})" if d > 10 else shown) + rest  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return f"fromList({[*self.entries,]!r})"  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> IntervalMap[T.Any, T.Any]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __mappend__(  #62 (line in Coconut source)
        self, other: IntervalMap[_coconut_typevar_K_0, _coconut_typevar_B_0]) -> IntervalMap[_coconut_typevar_K_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(union)(  #62 (line in Coconut source)
            self, other)  #63 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __mempty__() -> IntervalMap[T.Any, T.Any]:  #67 (line in Coconut source)
        return empty  #67 (line in Coconut source)


    def __fmap__(  #69 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> IntervalMap[_coconut_typevar_K_0, _coconut_typevar_B_1]:  #70 (line in Coconut source)
        return IntervalMap(  #69 (line in Coconut source)
            tuple(((i, func(x)) for i, x in self.entries)))  #70 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(elems)(self)  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(tuple, (IntervalMap, 0, False)),  #78 (line in Coconut source)
            traverse(  #76 (line in Coconut source)
            lambda entry: fmap(lambda x: (entry[0], x), func(entry[1])), [*self.entries,]))  #77 (line in Coconut source)


# Making maps:


#: empty :: Ord k => IntervalMap k a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #76 (line in Coconut source)

empty: IntervalMap[T.Any, T.Any] = IntervalMap(())  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def whole(x: _coconut_typevar_A_1) -> IntervalMap[T.Any, _coconut_typevar_A_1]:  #88 (line in Coconut source)
    """
    whole :: Ord k => a -> IntervalMap k a
    -- which has x for everything
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(I.whole, x)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whole)  #88 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #96 (line in Coconut source)

def singleton(i: Interval[_coconut_typevar_K_1], x: _coconut_typevar_A_2) -> IntervalMap[_coconut_typevar_K_1, _coconut_typevar_A_2]:  #96 (line in Coconut source)
    """
    singleton :: Ord k => Interval k -> a -> IntervalMap k a
    """  #99 (line in Coconut source)
    return IntervalMap(() if I.null(i) else ((i, x),))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #96 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #103 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_2], _coconut_typevar_A_3])]) -> IntervalMap[_coconut_typevar_K_2, _coconut_typevar_A_3]:  #103 (line in Coconut source)
    """
    fromList :: Ord k => [(Interval k, a)] -> IntervalMap k a
    -- where intervals overlap, the last one wins
    """  #107 (line in Coconut source)
    return reduce(lambda m, entry: insert(entry[0], entry[1], m), items, empty)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #103 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #111 (line in Coconut source)

def fromListWith(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_3], _coconut_typevar_A_4])]) -> IntervalMap[_coconut_typevar_K_3, _coconut_typevar_A_4]:  #111 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> [(Interval k, a)] -> IntervalMap k a
    """  #114 (line in Coconut source)
    return reduce(lambda m, entry: insertWith(func, entry[0], entry[1], m), items, empty)  #115 (line in Coconut source)


# Looking into them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #111 (line in Coconut source)


def null(m: IntervalMap[T.Any, T.Any]) -> bool:  #121 (line in Coconut source)
    """
    null :: Ord k => IntervalMap k a -> Bool
    """  #124 (line in Coconut source)
    return not m.entries  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #121 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #128 (line in Coconut source)

def _entry_at(end: I.Bound[_coconut_typevar_K_4], m: IntervalMap[_coconut_typevar_K_4, _coconut_typevar_A_5]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_4], _coconut_typevar_A_5])]:  #128 (line in Coconut source)
    """The last entry that starts at the latest with this lower end."""  #129 (line in Coconut source)
    found = _starting_by(end, m.entries, _coconut.operator.itemgetter((0)))  #130 (line in Coconut source)
    return m.entries[found - 1] if found else None  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry_at)  #128 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def lookup(k: _coconut_typevar_K_5, m: IntervalMap[_coconut_typevar_K_5, _coconut_typevar_A_6]) -> Maybe[_coconut_typevar_A_6]:  #134 (line in Coconut source)
    """
    lookup :: Ord k => k -> IntervalMap k a -> Maybe a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(lookupInterval)(I.singleton(k), m)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #134 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def lookupInterval(i: Interval[_coconut_typevar_K_6], m: IntervalMap[_coconut_typevar_K_6, _coconut_typevar_A_7]) -> Maybe[_coconut_typevar_A_7]:  #141 (line in Coconut source)
    """
    lookupInterval i m is the value of the interval that all of i is in, if there
    is one (which the Haskell package keeps to itself)
    """  #145 (line in Coconut source)
    entry = _entry_at(i.lower, m)  #146 (line in Coconut source)
    if entry is not None and I.isSubsetOf(i, entry[0]):  #147 (line in Coconut source)
        return _coconut_tail_call_of(Just)(entry[1])  #147 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInterval)  #141 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def findWithDefault(default: _coconut_typevar_A_8, k: _coconut_typevar_K_7, m: IntervalMap[_coconut_typevar_K_7, _coconut_typevar_A_8]) -> _coconut_typevar_A_8:  #150 (line in Coconut source)
    """
    findWithDefault :: Ord k => a -> k -> IntervalMap k a -> a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(default, lambda x: x, lookup(k, m))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #150 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #157 (line in Coconut source)

def member(k: _coconut_typevar_K_8, m: IntervalMap[_coconut_typevar_K_8, T.Any]) -> bool:  #157 (line in Coconut source)
    """
    member :: Ord k => k -> IntervalMap k a -> Bool
    -- (also written k in m)
    """  #161 (line in Coconut source)
    return bool(lookup(k, m) != Nothing())  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #157 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #165 (line in Coconut source)

def notMember(k: _coconut_typevar_K_9, m: IntervalMap[_coconut_typevar_K_9, T.Any]) -> bool:  #165 (line in Coconut source)
    """
    notMember :: Ord k => k -> IntervalMap k a -> Bool
    """  #168 (line in Coconut source)
    return not member(k, m)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #165 (line in Coconut source)


_coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def span(m: IntervalMap[_coconut_typevar_K_10, T.Any]) -> Interval[_coconut_typevar_K_10]:  #172 (line in Coconut source)
    """
    span :: Ord k => IntervalMap k a -> Interval k
    -- the smallest interval that all of the keys are in
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(IntervalSet.span)(keysSet(m))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #172 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #180 (line in Coconut source)

def elems(m: IntervalMap[T.Any, _coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #180 (line in Coconut source)
    """
    elems :: IntervalMap k a -> [a]
    """  #183 (line in Coconut source)
    return [x for _, x in m.entries]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #180 (line in Coconut source)


_coconut_typevar_K_11 = _coconut.typing.TypeVar("_coconut_typevar_K_11", infer_variance=True)  #187 (line in Coconut source)

def keys(m: IntervalMap[_coconut_typevar_K_11, T.Any]) -> T.List[Interval[_coconut_typevar_K_11]]:  #187 (line in Coconut source)
    """
    keys :: IntervalMap k a -> [Interval k]
    """  #190 (line in Coconut source)
    return [i for i, _ in m.entries]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #187 (line in Coconut source)


_coconut_typevar_K_12 = _coconut.typing.TypeVar("_coconut_typevar_K_12", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def keysSet(m: IntervalMap[_coconut_typevar_K_12, T.Any]) -> IntervalSet.IntervalSet[_coconut_typevar_K_12]:  #194 (line in Coconut source)
    """
    keysSet :: Ord k => IntervalMap k a -> IntervalSet k
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(IntervalSet.fromAscList)(keys(m))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #194 (line in Coconut source)


_coconut_typevar_K_13 = _coconut.typing.TypeVar("_coconut_typevar_K_13", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #201 (line in Coconut source)

def assocs(m: IntervalMap[_coconut_typevar_K_13, _coconut_typevar_A_10]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_13], _coconut_typevar_A_10])]:  #201 (line in Coconut source)
    """
    assocs :: IntervalMap k a -> [(Interval k, a)]
    """  #204 (line in Coconut source)
    return [*m.entries,]  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assocs)  #201 (line in Coconut source)


toList = assocs  #208 (line in Coconut source)
toAscList = assocs  #209 (line in Coconut source)


_coconut_typevar_K_14 = _coconut.typing.TypeVar("_coconut_typevar_K_14", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #212 (line in Coconut source)

def toDescList(m: IntervalMap[_coconut_typevar_K_14, _coconut_typevar_A_11]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_14], _coconut_typevar_A_11])]:  #212 (line in Coconut source)
    """
    toDescList :: IntervalMap k a -> [(Interval k, a)]
    """  #215 (line in Coconut source)
    return [*reversed(m.entries),]  #216 (line in Coconut source)


# Changing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #212 (line in Coconut source)


_coconut_typevar_K_15 = _coconut.typing.TypeVar("_coconut_typevar_K_15", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #222 (line in Coconut source)

def split(  #222 (line in Coconut source)
    i: Interval[_coconut_typevar_K_15],  #223 (line in Coconut source)
    m: IntervalMap[_coconut_typevar_K_15, _coconut_typevar_A_12]) -> (  #224 (line in Coconut source)
    _coconut.typing.Tuple[IntervalMap[_coconut_typevar_K_15, _coconut_typevar_A_12], IntervalMap[_coconut_typevar_K_15, _coconut_typevar_A_12], IntervalMap[_coconut_typevar_K_15, _coconut_typevar_A_12]]):  #225 (line in Coconut source)
    """
    split :: Ord k => Interval k -> IntervalMap k a
          -> (IntervalMap k a, IntervalMap k a, IntervalMap k a)
    -- what's before i, in it, and after it, with the intervals that are in more
    --  than one of these cut
    """  #231 (line in Coconut source)
    first = max(0, _starting_by(i.lower, m.entries, _coconut.operator.itemgetter((0))) - 1)  #232 (line in Coconut source)
    last = _starting_by((i.upper[0], I.Closed()), m.entries, _coconut.operator.itemgetter((0)))  #233 (line in Coconut source)
    before = I.interval(_everything[0], _beyond(i.lower))  #234 (line in Coconut source)
    after = I.interval(_beyond(i.upper), _everything[1])  #235 (line in Coconut source)
    return (empty, empty, m) if I.null(i) else (  #236 (line in Coconut source)
        IntervalMap(m.entries[:first] + _within(before, m.entries[first:last])),  #237 (line in Coconut source)
        IntervalMap(_within(i, m.entries[first:last])),  #238 (line in Coconut source)
        IntervalMap(_within(after, m.entries[first:last]) + m.entries[last:]))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #222 (line in Coconut source)


_coconut_typevar_K_16 = _coconut.typing.TypeVar("_coconut_typevar_K_16", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #243 (line in Coconut source)

def _within(  #243 (line in Coconut source)
    i: Interval[_coconut_typevar_K_16],  #244 (line in Coconut source)
    entries: T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_16], _coconut_typevar_A_13]), ...]  #245 (line in Coconut source)
    ) -> T.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_K_16], _coconut_typevar_A_13]), ...]:  #246 (line in Coconut source)
    """The parts of the entries that are in i."""  #247 (line in Coconut source)
    return tuple(  #248 (line in Coconut source)
        ((both, x) for j, x in entries for both in (i & j,) if not I.null(both)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #243 (line in Coconut source)


_coconut_typevar_K_17 = _coconut.typing.TypeVar("_coconut_typevar_K_17", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def insert(i: Interval[_coconut_typevar_K_17], x: _coconut_typevar_A_14, m: IntervalMap[_coconut_typevar_K_17, _coconut_typevar_A_14]) -> IntervalMap[_coconut_typevar_K_17, _coconut_typevar_A_14]:  #253 (line in Coconut source)
    """
    insert :: Ord k => Interval k -> a -> IntervalMap k a -> IntervalMap k a
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(alter)(const(Just(x)), i, delete(i, m))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #253 (line in Coconut source)


_coconut_typevar_K_18 = _coconut.typing.TypeVar("_coconut_typevar_K_18", infer_variance=True)  #260 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def insertWith(  #260 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], _coconut_typevar_A_15],  #261 (line in Coconut source)
    i: Interval[_coconut_typevar_K_18],  #262 (line in Coconut source)
    x: _coconut_typevar_A_15,  #263 (line in Coconut source)
    m: IntervalMap[_coconut_typevar_K_18, _coconut_typevar_A_15]  #264 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_18, _coconut_typevar_A_15]:  #265 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> Interval k -> a -> IntervalMap k a -> IntervalMap k a
    -- func(x, old) for the parts of i that have a value already, and x for
    --  the rest of it
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(alter)(lambda old: Just(maybe(x, lambda y: func(x, y), old)), i, m)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #260 (line in Coconut source)


_coconut_typevar_K_19 = _coconut.typing.TypeVar("_coconut_typevar_K_19", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def delete(i: Interval[_coconut_typevar_K_19], m: IntervalMap[_coconut_typevar_K_19, _coconut_typevar_A_16]) -> IntervalMap[_coconut_typevar_K_19, _coconut_typevar_A_16]:  #274 (line in Coconut source)
    """
    delete :: Ord k => Interval k -> IntervalMap k a -> IntervalMap k a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(alter)(const(Nothing()), i, m)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #274 (line in Coconut source)


_coconut_typevar_K_20 = _coconut.typing.TypeVar("_coconut_typevar_K_20", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def adjust(  #281 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_17], _coconut_typevar_A_17],  #282 (line in Coconut source)
    i: Interval[_coconut_typevar_K_20],  #283 (line in Coconut source)
    m: IntervalMap[_coconut_typevar_K_20, _coconut_typevar_A_17]  #284 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_20, _coconut_typevar_A_17]:  #285 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> Interval k -> IntervalMap k a -> IntervalMap k a
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(update)(lambda x: Just(func(x)), i, m)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #281 (line in Coconut source)


_coconut_typevar_K_21 = _coconut.typing.TypeVar("_coconut_typevar_K_21", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def update(  #292 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_18], Maybe[_coconut_typevar_A_18]],  #293 (line in Coconut source)
    i: Interval[_coconut_typevar_K_21],  #294 (line in Coconut source)
    m: IntervalMap[_coconut_typevar_K_21, _coconut_typevar_A_18]  #295 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_21, _coconut_typevar_A_18]:  #296 (line in Coconut source)
    """
    update :: Ord k => (a -> Maybe a) -> Interval k -> IntervalMap k a -> IntervalMap k a
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(alter)(lambda old: maybe(Nothing(), func, old), i, m)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #292 (line in Coconut source)


_coconut_typevar_K_22 = _coconut.typing.TypeVar("_coconut_typevar_K_22", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #303 (line in Coconut source)

def alter(  #303 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_19]], Maybe[_coconut_typevar_A_19]],  #304 (line in Coconut source)
    i: Interval[_coconut_typevar_K_22],  #305 (line in Coconut source)
    m: IntervalMap[_coconut_typevar_K_22, _coconut_typevar_A_19]  #306 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_22, _coconut_typevar_A_19]:  #307 (line in Coconut source)
    """
    alter :: Ord k => (Maybe a -> Maybe a) -> Interval k -> IntervalMap k a -> IntervalMap k a
    -- func of the value of each interval in i, and of Nothing for the parts of
    --  i that don't have one
    """  #312 (line in Coconut source)
    if I.null(i):  #313 (line in Coconut source)
        return m  #314 (line in Coconut source)
    before, inside, after = split(i, m)  #315 (line in Coconut source)
    changed = [  #316 (line in Coconut source)
        (j, y)  #317 (line in Coconut source)
        for j, x in inside.entries  #318 (line in Coconut source)
        for y in mapMaybe(func, [Just(x),])]  #319 (line in Coconut source)
    gaps = IntervalSet.difference(IntervalSet.singleton(i), keysSet(inside)).intervals  #321 (line in Coconut source)
    added = [(j, y) for y in mapMaybe(func, [Nothing(),] if gaps else []) for j in gaps]  #322 (line in Coconut source)
    return IntervalMap(  #323 (line in Coconut source)
        before.entries  #324 (line in Coconut source)
        + tuple(sorted(changed + added, key=lambda entry: _low_order(entry[0].lower)))  #325 (line in Coconut source)
        + after.entries)  #326 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #303 (line in Coconut source)


_coconut_typevar_K_23 = _coconut.typing.TypeVar("_coconut_typevar_K_23", infer_variance=True)  #333 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #333 (line in Coconut source)

def union(m1: IntervalMap[_coconut_typevar_K_23, _coconut_typevar_A_20], m2: IntervalMap[_coconut_typevar_K_23, _coconut_typevar_A_20]) -> IntervalMap[_coconut_typevar_K_23, _coconut_typevar_A_20]:  #333 (line in Coconut source)
    """
    union :: Ord k => IntervalMap k a -> IntervalMap k a -> IntervalMap k a
    -- with m1's values where both of them have one
    """  #337 (line in Coconut source)
    return reduce(lambda m, entry: insert(entry[0], entry[1], m), m1.entries, m2)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #333 (line in Coconut source)


_coconut_typevar_K_24 = _coconut.typing.TypeVar("_coconut_typevar_K_24", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #341 (line in Coconut source)

def unionWith(  #341 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], _coconut_typevar_A_21],  #342 (line in Coconut source)
    m1: IntervalMap[_coconut_typevar_K_24, _coconut_typevar_A_21],  #343 (line in Coconut source)
    m2: IntervalMap[_coconut_typevar_K_24, _coconut_typevar_A_21]  #344 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_24, _coconut_typevar_A_21]:  #345 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> IntervalMap k a -> IntervalMap k a -> IntervalMap k a
    """  #348 (line in Coconut source)
    return reduce(lambda m, entry: insertWith(func, entry[0], entry[1], m), m1.entries, m2)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #341 (line in Coconut source)


_coconut_typevar_K_25 = _coconut.typing.TypeVar("_coconut_typevar_K_25", infer_variance=True)  #352 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #352 (line in Coconut source)

def unions(maps: _coconut.typing.Iterable[IntervalMap[_coconut_typevar_K_25, _coconut_typevar_A_22]]) -> IntervalMap[_coconut_typevar_K_25, _coconut_typevar_A_22]:  #352 (line in Coconut source)
    """
    unions :: Ord k => [IntervalMap k a] -> IntervalMap k a
    """  #355 (line in Coconut source)
    return reduce(union, maps, empty)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #352 (line in Coconut source)


_coconut_typevar_K_26 = _coconut.typing.TypeVar("_coconut_typevar_K_26", infer_variance=True)  #359 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #359 (line in Coconut source)

def unionsWith(  #359 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_23, _coconut_typevar_A_23], _coconut_typevar_A_23],  #360 (line in Coconut source)
    maps: _coconut.typing.Iterable[IntervalMap[_coconut_typevar_K_26, _coconut_typevar_A_23]]  #361 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_26, _coconut_typevar_A_23]:  #362 (line in Coconut source)
    """
    unionsWith :: Ord k => (a -> a -> a) -> [IntervalMap k a] -> IntervalMap k a
    """  #365 (line in Coconut source)
    return reduce(_coconut_partial(unionWith, func), maps, empty)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #359 (line in Coconut source)


_coconut_typevar_K_27 = _coconut.typing.TypeVar("_coconut_typevar_K_27", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #369 (line in Coconut source)

def difference(  #369 (line in Coconut source)
    m1: IntervalMap[_coconut_typevar_K_27, _coconut_typevar_A_24],  #370 (line in Coconut source)
    m2: IntervalMap[_coconut_typevar_K_27, T.Any]  #371 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_27, _coconut_typevar_A_24]:  #372 (line in Coconut source)
    """
    difference, (\\\\) :: Ord k => IntervalMap k a -> IntervalMap k b -> IntervalMap k a
    """  #375 (line in Coconut source)
    return reduce(lambda m, i: delete(i, m), IntervalSet.toList(keysSet(m2)), m1)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #369 (line in Coconut source)


_coconut_typevar_K_28 = _coconut.typing.TypeVar("_coconut_typevar_K_28", infer_variance=True)  #379 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def intersection(  #379 (line in Coconut source)
    m1: IntervalMap[_coconut_typevar_K_28, _coconut_typevar_A_25],  #380 (line in Coconut source)
    m2: IntervalMap[_coconut_typevar_K_28, T.Any]  #381 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_28, _coconut_typevar_A_25]:  #382 (line in Coconut source)
    """
    intersection :: Ord k => IntervalMap k a -> IntervalMap k a -> IntervalMap k a
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(intersectionWith)(lambda x, _: x, m1, m2)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #379 (line in Coconut source)


_coconut_typevar_K_29 = _coconut.typing.TypeVar("_coconut_typevar_K_29", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #389 (line in Coconut source)

def intersectionWith(  #389 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_26, _coconut_typevar_B_2], _coconut_typevar_C_0],  #390 (line in Coconut source)
    m1: IntervalMap[_coconut_typevar_K_29, _coconut_typevar_A_26],  #391 (line in Coconut source)
    m2: IntervalMap[_coconut_typevar_K_29, _coconut_typevar_B_2]  #392 (line in Coconut source)
    ) -> IntervalMap[_coconut_typevar_K_29, _coconut_typevar_C_0]:  #393 (line in Coconut source)
    """
    intersectionWith :: Ord k => (a -> b -> c) -> IntervalMap k a -> IntervalMap k b -> IntervalMap k c
    """  #396 (line in Coconut source)
    return IntervalMap(tuple(  #397 (line in Coconut source)
        ((j, func(x, y))  #398 (line in Coconut source)
        for i, x in m1.entries  #399 (line in Coconut source)
        for j, y in split(i, m2)[1].entries)))  #400 (line in Coconut source)


# Their values and intervals:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #389 (line in Coconut source)


_coconut_typevar_K_30 = _coconut.typing.TypeVar("_coconut_typevar_K_30", infer_variance=True)  #407 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #407 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #407 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_27], _coconut_typevar_B_3], m: IntervalMap[_coconut_typevar_K_30, _coconut_typevar_A_27]) -> IntervalMap[_coconut_typevar_K_30, _coconut_typevar_B_3]:  #407 (line in Coconut source)
    """
    map :: (a -> b) -> IntervalMap k a -> IntervalMap k b
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, m)  # type: ignore  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #407 (line in Coconut source)


_coconut_typevar_K_31 = _coconut.typing.TypeVar("_coconut_typevar_K_31", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def mapKeysMonotonic(func: _coconut.typing.Callable[[_coconut_typevar_K_31], _coconut_typevar_L_0], m: IntervalMap[_coconut_typevar_K_31, _coconut_typevar_A_28]) -> IntervalMap[_coconut_typevar_L_0, _coconut_typevar_A_28]:  #414 (line in Coconut source)
    """
    mapKeysMonotonic :: (Ord k1, Ord k2) => (k1 -> k2) -> IntervalMap k1 a -> IntervalMap k2 a
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(((I.mapMonotonic(func, i), x) for i, x in m.entries))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysMonotonic)  #414 (line in Coconut source)


_coconut_typevar_K_32 = _coconut.typing.TypeVar("_coconut_typevar_K_32", infer_variance=True)  #421 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #421 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_29], bool], m: IntervalMap[_coconut_typevar_K_32, _coconut_typevar_A_29]) -> IntervalMap[_coconut_typevar_K_32, _coconut_typevar_A_29]:  #421 (line in Coconut source)
    """
    filter :: Ord k => (a -> Bool) -> IntervalMap k a -> IntervalMap k a
    """  #424 (line in Coconut source)
    return IntervalMap(tuple(((i, x) for i, x in m.entries if pred(x))))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #421 (line in Coconut source)


_coconut_typevar_K_33 = _coconut.typing.TypeVar("_coconut_typevar_K_33", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def isSubmapOf(m1: IntervalMap[_coconut_typevar_K_33, _coconut_typevar_A_30], m2: IntervalMap[_coconut_typevar_K_33, _coconut_typevar_A_30]) -> bool:  #428 (line in Coconut source)
    """
    isSubmapOf :: (Ord k, Eq a) => IntervalMap k a -> IntervalMap k a -> Bool
    -- whether each interval of m1 is in one of m2's, with the same value
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(isSubmapOfBy)((_coconut.operator.eq), m1, m2)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOf)  #428 (line in Coconut source)


_coconut_typevar_K_34 = _coconut.typing.TypeVar("_coconut_typevar_K_34", infer_variance=True)  #436 (line in Coconut source)
_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #436 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #436 (line in Coconut source)

def isSubmapOfBy(  #436 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_B_4], bool],  #437 (line in Coconut source)
    m1: IntervalMap[_coconut_typevar_K_34, _coconut_typevar_A_31],  #438 (line in Coconut source)
    m2: IntervalMap[_coconut_typevar_K_34, _coconut_typevar_B_4]  #439 (line in Coconut source)
    ) -> bool:  #440 (line in Coconut source)
    """
    isSubmapOfBy :: Ord k => (a -> b -> Bool) -> IntervalMap k a -> IntervalMap k b -> Bool
    """  #443 (line in Coconut source)
    return all((maybe(False, lambda y: func(x, y), lookupInterval(i, m2)) for i, x in m1.entries))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOfBy)  #436 (line in Coconut source)


_coconut_typevar_K_35 = _coconut.typing.TypeVar("_coconut_typevar_K_35", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #447 (line in Coconut source)
def isProperSubmapOf(m1: IntervalMap[_coconut_typevar_K_35, _coconut_typevar_A_32], m2: IntervalMap[_coconut_typevar_K_35, _coconut_typevar_A_32]) -> bool:  #447 (line in Coconut source)
    """
    isProperSubmapOf :: (Ord k, Eq a) => IntervalMap k a -> IntervalMap k a -> Bool
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(isProperSubmapOfBy)((_coconut.operator.eq), m1, m2)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOf)  #447 (line in Coconut source)


_coconut_typevar_K_36 = _coconut.typing.TypeVar("_coconut_typevar_K_36", infer_variance=True)  #454 (line in Coconut source)
_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #454 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def isProperSubmapOfBy(  #454 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_33, _coconut_typevar_B_5], bool],  #455 (line in Coconut source)
    m1: IntervalMap[_coconut_typevar_K_36, _coconut_typevar_A_33],  #456 (line in Coconut source)
    m2: IntervalMap[_coconut_typevar_K_36, _coconut_typevar_B_5]  #457 (line in Coconut source)
    ) -> bool:  #458 (line in Coconut source)
    """
    isProperSubmapOfBy :: Ord k => (a -> b -> Bool) -> IntervalMap k a -> IntervalMap k b -> Bool
    -- (whose intervals also have to be fewer things than m2's)
    """  #462 (line in Coconut source)
    if TYPE_CHECKING:  #463 (line in Coconut source)
        return isSubmapOfBy(func, m1, m2) and IntervalSet.isProperSubsetOf(keysSet(m1), keysSet(m2))  #463 (line in Coconut source)
    else:  #463 (line in Coconut source)
        _coconut_tail_operand_0 = isSubmapOfBy(func, m1, m2)  #463 (line in Coconut source)
        if not _coconut_tail_operand_0:  #463 (line in Coconut source)
            return _coconut_tail_operand_0  #463 (line in Coconut source)
        return _coconut_tail_call_of(IntervalSet.isProperSubsetOf)(keysSet(m1), keysSet(m2))  #463 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOfBy)  #454 (line in Coconut source)


__all__ = ["_coconut_op_U21", "_coconut_op_U21_U3f",  #466 (line in Coconut source)
    "IntervalMap",  #469 (line in Coconut source)
    "empty",  #470 (line in Coconut source)
    "whole",  #471 (line in Coconut source)
    "singleton",  #472 (line in Coconut source)
    "fromList",  #473 (line in Coconut source)
    "fromListWith",  #474 (line in Coconut source)
    "null",  #475 (line in Coconut source)
    "lookup",  #476 (line in Coconut source)
    "lookupInterval",  #477 (line in Coconut source)
    "findWithDefault",  #478 (line in Coconut source)
    "member",  #479 (line in Coconut source)
    "notMember",  #480 (line in Coconut source)
    "span",  #481 (line in Coconut source)
    "elems",  #482 (line in Coconut source)
    "keys",  #483 (line in Coconut source)
    "keysSet",  #484 (line in Coconut source)
    "assocs",  #485 (line in Coconut source)
    "toList",  #486 (line in Coconut source)
    "toAscList",  #487 (line in Coconut source)
    "toDescList",  #488 (line in Coconut source)
    "split",  #489 (line in Coconut source)
    "insert",  #490 (line in Coconut source)
    "insertWith",  #491 (line in Coconut source)
    "delete",  #492 (line in Coconut source)
    "adjust",  #493 (line in Coconut source)
    "update",  #494 (line in Coconut source)
    "alter",  #495 (line in Coconut source)
    "union",  #496 (line in Coconut source)
    "unionWith",  #497 (line in Coconut source)
    "unions",  #498 (line in Coconut source)
    "unionsWith",  #499 (line in Coconut source)
    "difference",  #500 (line in Coconut source)
    "intersection",  #501 (line in Coconut source)
    "intersectionWith",  #502 (line in Coconut source)
    "map",  #503 (line in Coconut source)
    "mapKeysMonotonic",  #504 (line in Coconut source)
    "filter",  #505 (line in Coconut source)
    "isSubmapOf",  #506 (line in Coconut source)
    "isSubmapOfBy",  #507 (line in Coconut source)
    "isProperSubmapOf",  #508 (line in Coconut source)
    "isProperSubmapOfBy"]  #509 (line in Coconut source)
