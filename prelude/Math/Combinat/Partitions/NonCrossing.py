#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2ac2987

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/Combinat/Partitions/NonCrossing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Partitions.NonCrossing: ways to divide points on a circle into
sets, so that the polygons that they're the corners of don't cross.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import itertools as _itertools  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import countDyckPaths  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import countPeakingDyckPaths  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import DownStep  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import dyckPaths  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import isDyckPath  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import LatticePath  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import peakingDyckPaths  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import randomDyckPath  #11 (line in Coconut source)
from prelude.Math.Combinat.LatticePaths import UpStep  #11 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Set import SetPartition  #22 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Set import Sets  #22 (line in Coconut source)


@deriving(Ord, Read)  #25 (line in Coconut source)
class NonCrossing(_coconut.NamedTuple("NonCrossing", [("sets", 'Sets')])):  #26 (line in Coconut source)
    """
    newtype NonCrossing = NonCrossing [[Int]]
    -- each set in decreasing order, and the sets by their greatest elements
    """  #30 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('sets',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        sets: Sets  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sets,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    def __numberOfParts__(self) -> int:  #31 (line in Coconut source)
        return len(self.sets)  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sets',))  #31 (line in Coconut source)

def fromNonCrossing(p: NonCrossing) -> Sets:  #34 (line in Coconut source)
    """
    fromNonCrossing :: NonCrossing -> [[Int]]
    """  #37 (line in Coconut source)
    return p.sets  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNonCrossing)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def toNonCrossingMaybe(sets: _coconut.typing.Iterable[_coconut.typing.Iterable[int]]) -> Maybe[NonCrossing]:  #41 (line in Coconut source)
    """
    toNonCrossingMaybe :: [[Int]] -> Maybe NonCrossing
    """  #44 (line in Coconut source)
    _coconut_where_found_0 = NonCrossing(  #50 (line in Coconut source)
        tuple(sorted((tuple(sorted(part, reverse=True)) for part in sets))))  #51 (line in Coconut source)
    _coconut_where_path_0 = nonCrossingPartitionToDyckPath(_coconut_where_found_0)  #53 (line in Coconut source)


    if (all(_coconut_where_found_0.sets)  #46 (line in Coconut source)
        and isDyckPath(_coconut_where_path_0)  #47 (line in Coconut source)
        and dyckPathToNonCrossingPartition(_coconut_where_path_0) == _coconut_where_found_0):  #48 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0)  #45 (line in Coconut source)
    return nothing  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonCrossingMaybe)  #41 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def toNonCrossing(sets: _coconut.typing.Iterable[_coconut.typing.Iterable[int]]) -> NonCrossing:  #56 (line in Coconut source)
    """
    toNonCrossing :: [[Int]] -> NonCrossing
    """  #59 (line in Coconut source)
    _coconut_case_match_to_0 = toNonCrossingMaybe(sets)  #60 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #61 (line in Coconut source)
        p = _coconut.unmatched  #61 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #61 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #61 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #61 (line in Coconut source)
            _coconut_case_match_check_0 = True  #61 (line in Coconut source)
    if _coconut_case_match_check_0:  #61 (line in Coconut source)
        p = _coconut_match_set_name_p  #61 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
        return p  #61 (line in Coconut source)
    return _coconut_tail_call_of(error)("toNonCrossing: not a non-crossing partition")  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonCrossing)  #56 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def setPartitionToNonCrossing(p: SetPartition) -> Maybe[NonCrossing]:  #65 (line in Coconut source)
    """
    setPartitionToNonCrossing :: SetPartition -> Maybe NonCrossing
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(toNonCrossingMaybe)(p.sets)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPartitionToNonCrossing)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def dyckPathToNonCrossingPartition(path: LatticePath) -> NonCrossing:  #72 (line in Coconut source)
    """
    dyckPathToNonCrossingPartition :: LatticePath -> NonCrossing
    -- whose sets are the steps up at the other ends of the steps down after each peak
    """  #76 (line in Coconut source)
    _coconut_where_runs_0 = (  #80 (line in Coconut source)
        [len(list(run)) for _, run in _itertools.groupby(path)]  #81 (line in Coconut source)
        if isDyckPath(path)  #82 (line in Coconut source)
        else [])  #83 (line in Coconut source)
    _coconut_where___0, _coconut_where___0, _coconut_where_parts_0 = reduce(_take_part, groupsof(2, _coconut_where_runs_0), (0, (), ()))  #85 (line in Coconut source)


    if isDyckPath(path):  #77 (line in Coconut source)
        return _coconut_tail_call_of(NonCrossing)(_coconut_where_parts_0)  #77 (line in Coconut source)
    return _coconut_tail_call_of(error)("dyckPathToNonCrossingPartition: the input was not a Dyck path")  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dyckPathToNonCrossingPartition)  #72 (line in Coconut source)


@_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #88 (line in Coconut source)
def _take_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_match_set_name_total = _coconut.unmatched  #88 (line in Coconut source)
        _coconut_match_set_name_open_ = _coconut.unmatched  #88 (line in Coconut source)
        _coconut_match_set_name_parts = _coconut.unmatched  #88 (line in Coconut source)
        _coconut_match_set_name_up = _coconut.unmatched  #88 (line in Coconut source)
        _coconut_match_set_name_down = _coconut.unmatched  #88 (line in Coconut source)
        total = _coconut.unmatched  #89 (line in Coconut source)
        open_ = _coconut.unmatched  #89 (line in Coconut source)
        parts = _coconut.unmatched  #89 (line in Coconut source)
        up = _coconut.unmatched  #89 (line in Coconut source)
        down = _coconut.unmatched  #89 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
    if not (_coconut_match_args_len == 2):  #88 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _take_part((total, open_, parts), (up, down))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
    _coconut_match_temp_1 = _coconut_match_args[0]  #88 (line in Coconut source)
    _coconut_match_temp_2 = _coconut_match_args[1]  #88 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #88 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _take_part((total, open_, parts), (up, down))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #88 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _take_part((total, open_, parts), (up, down))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
    _coconut_match_set_name_total = _coconut_match_temp_1[0]  #88 (line in Coconut source)
    _coconut_match_set_name_open_ = _coconut_match_temp_1[1]  #88 (line in Coconut source)
    _coconut_match_set_name_parts = _coconut_match_temp_1[2]  #88 (line in Coconut source)
    _coconut_match_set_name_up = _coconut_match_temp_2[0]  #88 (line in Coconut source)
    _coconut_match_set_name_down = _coconut_match_temp_2[1]  #88 (line in Coconut source)
    if _coconut_match_kwargs:  #88 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _take_part((total, open_, parts), (up, down))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
    total = _coconut_match_set_name_total  #88 (line in Coconut source)
    open_ = _coconut_match_set_name_open_  #88 (line in Coconut source)
    parts = _coconut_match_set_name_parts  #88 (line in Coconut source)
    up = _coconut_match_set_name_up  #88 (line in Coconut source)
    down = _coconut_match_set_name_down  #88 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #88 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _take_part((total, open_, parts), (up, down))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)

    _coconut_where_now_0 = (*open_, *range(total + 1, total + up + 1))  #91 (line in Coconut source)


    return (total + up, _coconut_where_now_0[:len(_coconut_where_now_0) - down], (*parts, _coconut_where_now_0[len(_coconut_where_now_0) - down:][::-1]))  #89 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_match_signature(_take_part)  # type: ignore  #88 (line in Coconut source)
    def _take_part(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #88 (line in Coconut source)


def nonCrossingPartitionToDyckPath(p: NonCrossing) -> LatticePath:  #94 (line in Coconut source)
    """
    nonCrossingPartitionToDyckPath :: NonCrossing -> LatticePath
    """  #97 (line in Coconut source)
    return tuple(  #98 (line in Coconut source)
        (step  #99 (line in Coconut source)
        for (before,), part in zip(((0,), *(part[:1] for part in p.sets)), p.sets)  #100 (line in Coconut source)
        for step in (UpStep(),) * (part[0] - before) + (DownStep(),) * len(part)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonCrossingPartitionToDyckPath)  #94 (line in Coconut source)


def nonCrossingPartitions(n: int) -> T.List[NonCrossing]:  #105 (line in Coconut source)
    """
    nonCrossingPartitions :: Int -> [NonCrossing]
    """  #108 (line in Coconut source)
    return (  #109 (line in Coconut source)
        (list)(  #113 (line in Coconut source)
        (map)(dyckPathToNonCrossingPartition,  #112 (line in Coconut source)
        (dyckPaths)(n))))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonCrossingPartitions)  #105 (line in Coconut source)


def nonCrossingPartitionsWithKParts(k: int, n: int) -> T.List[NonCrossing]:  #117 (line in Coconut source)
    """
    nonCrossingPartitionsWithKParts :: Int -> Int -> [NonCrossing]
    """  #120 (line in Coconut source)
    return (  #121 (line in Coconut source)
        (list)(  #124 (line in Coconut source)
        (map)(dyckPathToNonCrossingPartition,  #123 (line in Coconut source)
        peakingDyckPaths(k, n))))  #122 (line in Coconut source)


# countNonCrossingPartitions :: Int -> Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonCrossingPartitionsWithKParts)  #117 (line in Coconut source)


countNonCrossingPartitions = countDyckPaths  #129 (line in Coconut source)


# countNonCrossingPartitionsWithKParts :: Int -> Int -> Integer
countNonCrossingPartitionsWithKParts = countPeakingDyckPaths  #133 (line in Coconut source)


def randomNonCrossingPartition(n: int, g: T.Any) -> (_coconut.typing.Tuple[NonCrossing, T.Any]):  #136 (line in Coconut source)
    """
    randomNonCrossingPartition :: RandomGen g => Int -> g -> (NonCrossing, g)
    """  #139 (line in Coconut source)
    _coconut_where_path_1, _coconut_where_rest_0 = randomDyckPath(n, g)  #141 (line in Coconut source)


    return (dyckPathToNonCrossingPartition(_coconut_where_path_1), _coconut_where_rest_0)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomNonCrossingPartition)  #136 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "NonCrossing",  #145 (line in Coconut source)
    "fromNonCrossing",  #146 (line in Coconut source)
    "toNonCrossing",  #147 (line in Coconut source)
    "toNonCrossingMaybe",  #148 (line in Coconut source)
    "setPartitionToNonCrossing",  #149 (line in Coconut source)
    "dyckPathToNonCrossingPartition",  #150 (line in Coconut source)
    "nonCrossingPartitionToDyckPath",  #151 (line in Coconut source)
    "nonCrossingPartitions",  #152 (line in Coconut source)
    "nonCrossingPartitionsWithKParts",  #153 (line in Coconut source)
    "countNonCrossingPartitions",  #154 (line in Coconut source)
    "countNonCrossingPartitionsWithKParts",  #155 (line in Coconut source)
    "randomNonCrossingPartition"]  #156 (line in Coconut source)
