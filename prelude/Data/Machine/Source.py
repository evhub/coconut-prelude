#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ab8bb3a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Machine/Source.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Source: machines that never ask for an input.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.enum import enumFromTo  #7 (line in Coconut source)
from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #10 (line in Coconut source)
from prelude.Data.Machine.Process import _giving  #11 (line in Coconut source)
from prelude.Data.Machine.Process import feedTo  #11 (line in Coconut source)
from prelude.Data.Machine.Process import taking  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #12 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #12 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #12 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #12 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #12 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #12 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #12 (line in Coconut source)

#: type Source b = forall k. Machine k b
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    Source = _coconut.TypeAliasType("Source", 'MachineT[T.Any, _coconut_typevar_B_0]', type_params=(_coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Source = _coconut_type_alias('Source', 'MachineT[T.Any, _coconut_typevar_B_0]', _coconut.globals(), None, None, (_coconut_typevar_B_0,))  #23 (line in Coconut source)

#: type SourceT m b = forall k. MachineT m k b
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    SourceT = _coconut.TypeAliasType("SourceT", 'MachineT[T.Any, _coconut_typevar_B_1]', type_params=(_coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    SourceT = _coconut_type_alias('SourceT', 'MachineT[T.Any, _coconut_typevar_B_1]', _coconut.globals(), None, None, (_coconut_typevar_B_1,))  #25 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def source(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> MachineT[T.Any, _coconut_typevar_A_0]:  #28 (line in Coconut source)
    """
    source :: Foldable f => f b -> Source b
    -- gives everything in a container, or in any iterable, which can be infinite
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(_giving)(toList(xs), stopped)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(source)  #28 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def repeated(x: _coconut_typevar_A_1) -> MachineT[T.Any, _coconut_typevar_A_1]:  #36 (line in Coconut source)
    """
    repeated :: o -> Source o
    -- gives x again and again
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(Yield)(x, Later(lambda: repeated(x)))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeated)  #36 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def cycled(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> MachineT[T.Any, _coconut_typevar_A_2]:  #44 (line in Coconut source)
    """
    cycled :: Foldable f => f b -> Source b
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(source)(cycle(list(toList(xs))))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycled)  #44 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def cap(p: MachineT[Is[_coconut_typevar_A_3], _coconut_typevar_B_2], s: MachineT[T.Any, _coconut_typevar_A_3]) -> MachineT[T.Any, _coconut_typevar_B_2]:  #51 (line in Coconut source)
    """
    cap :: Process a b -> Source a -> Source b
    -- a source from a process and what to give it
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(s, p)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cap)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def plug(m: MachineT[T.Any, T.Any]) -> MachineT[T.Any, T.Any]:  #59 (line in Coconut source)
    """
    plug :: Monad m => MachineT m k o -> SourceT m o
    -- a machine that doesn't get any input
    """  #63 (line in Coconut source)
    _coconut_case_match_to_0 = m  #64 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #65 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #65 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #65 (line in Coconut source)
        x = _coconut.unmatched  #65 (line in Coconut source)
        rest = _coconut.unmatched  #65 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #65 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #65 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #65 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #65 (line in Coconut source)
            _coconut_case_match_check_0 = True  #65 (line in Coconut source)
    if _coconut_case_match_check_0:  #65 (line in Coconut source)
        x = _coconut_match_set_name_x  #65 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: plug(rest)))  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #67 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #67 (line in Coconut source)
            otherwise = _coconut.unmatched  #67 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #67 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #67 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #67 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_1[2]  #67 (line in Coconut source)
                _coconut_case_match_check_0 = True  #67 (line in Coconut source)
        if _coconut_case_match_check_0:  #67 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #67 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
            return _coconut_tail_call_of(plug)(otherwise)  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #69 (line in Coconut source)
            get = _coconut.unmatched  #69 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Later if TYPE_CHECKING or _coconut_type(Later) is _coconut_type else _coconut_checkable(Later)):  #69 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Later, 'Later', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #69 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_2[0]  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
        if _coconut_case_match_check_0:  #69 (line in Coconut source)
            get = _coconut_match_set_name_get  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: plug(get()))  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #71 (line in Coconut source)
            action = _coconut.unmatched  #71 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #71 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #71 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_3[0]  #71 (line in Coconut source)
                _coconut_case_match_check_0 = True  #71 (line in Coconut source)
        if _coconut_case_match_check_0:  #71 (line in Coconut source)
            action = _coconut_match_set_name_action  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, plug)  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        return stopped  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plug)  #59 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def iterated(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_A_4], x: _coconut_typevar_A_4) -> MachineT[T.Any, _coconut_typevar_A_4]:  #77 (line in Coconut source)
    """
    iterated :: (a -> a) -> a -> Source a
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(Yield)(x, Later(lambda: iterated(func, func(x))))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterated)  #77 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def replicated(n: int, x: _coconut_typevar_A_5) -> MachineT[T.Any, _coconut_typevar_A_5]:  #84 (line in Coconut source)
    """
    replicated :: Int -> a -> Source a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(repeated(x), taking(n))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicated)  #84 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def enumerateFromTo(start: _coconut_typevar_A_6, end: _coconut_typevar_A_6) -> MachineT[T.Any, _coconut_typevar_A_6]:  #91 (line in Coconut source)
    """
    enumerateFromTo :: Enum a => a -> a -> Source a
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(source)(enumFromTo(start, end))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerateFromTo)  #91 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_R_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_R_0])]], seed: _coconut_typevar_R_0) -> MachineT[T.Any, _coconut_typevar_A_7]:  #98 (line in Coconut source)
    """
    unfold :: (r -> Maybe (a, r)) -> r -> Source a
    """  #101 (line in Coconut source)
    def _coconut_lambda_builder_0():  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Yield(x, unfold(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
        else:  #102 (line in Coconut source)
            @_coconut_tco  #102 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #102 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #102 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #102 (line in Coconut source)
                    x = _coconut.unmatched  #104 (line in Coconut source)
                    after = _coconut.unmatched  #104 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #102 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, after))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #102 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #102 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, after))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4[0]  #102 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_4[1]  #102 (line in Coconut source)
                if _coconut_match_kwargs:  #102 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, after))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                after = _coconut_match_set_name_after  #102 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #102 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(x, unfold(func, after))  #104 (line in Coconut source)

        return _coconut_lambda_0  #102 (line in Coconut source)
    return _coconut_tail_call_of(Later)(  #102 (line in Coconut source)
        lambda: maybe(  #103 (line in Coconut source)
            stopped, (((lambda _coconut_lambda_arg_0: ([(Yield(x, unfold(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0())), func(seed)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #98 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def unfoldT(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> MachineT[T.Any, T.Any]:  #109 (line in Coconut source)
    """
    unfoldT :: Monad m => (r -> m (Maybe (a, r))) -> r -> SourceT m a
    """  #112 (line in Coconut source)
    def _coconut_lambda_builder_1():  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(Yield(x, unfoldT(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #116 (line in Coconut source)
        else:  #113 (line in Coconut source)
            @_coconut_tco  #113 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #113 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #113 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #113 (line in Coconut source)
                    x = _coconut.unmatched  #116 (line in Coconut source)
                    after = _coconut.unmatched  #116 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #113 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, after))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #113 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #113 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, after))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5[0]  #113 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_5[1]  #113 (line in Coconut source)
                if _coconut_match_kwargs:  #113 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, after))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                after = _coconut_match_set_name_after  #113 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(x, unfoldT(func, after))  #116 (line in Coconut source)

        return _coconut_lambda_1  #113 (line in Coconut source)
    return _coconut_tail_call_of(Later)(  #113 (line in Coconut source)
        lambda: acting(  #114 (line in Coconut source)
            func(seed),  #115 (line in Coconut source)
            _coconut_lambda_partial(maybe, stopped, (((lambda _coconut_lambda_arg_0: ([(Yield(x, unfoldT(func, after))) for [x, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1())))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldT)  #109 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "source",  #122 (line in Coconut source)
    "repeated",  #123 (line in Coconut source)
    "cycled",  #124 (line in Coconut source)
    "cap",  #125 (line in Coconut source)
    "plug",  #126 (line in Coconut source)
    "iterated",  #127 (line in Coconut source)
    "replicated",  #128 (line in Coconut source)
    "enumerateFromTo",  #129 (line in Coconut source)
    "unfold",  #130 (line in Coconut source)
    "unfoldT",  #131 (line in Coconut source)
    "Source",  #132 (line in Coconut source)
    "SourceT"]  #133 (line in Coconut source)
