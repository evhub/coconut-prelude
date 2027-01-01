#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a76a826

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Machine/Process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Process: machines with one input, which go together with ~>.

    from prelude.Data.Machine import operator ~>

    source(range(10**9)) ~> filtered(even) ~> mapping((+)$(1)) ~> taking(3) |> run == [1, 3, 5]

Each one does what it needs to for the next output of the last one, and no more.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import mempty  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.instances import noInstance  #14 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #18 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #19 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #19 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #20 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #20 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #20 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #20 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #20 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #20 (line in Coconut source)
from prelude.Data.Machine.Type import force  #20 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #20 (line in Coconut source)
from prelude.Text.Read import readMaybe  #30 (line in Coconut source)

#: type Process a b = Machine (Is a) b
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    Process = _coconut.TypeAliasType("Process", 'MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Process = _coconut_type_alias('Process', 'MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0,))  #33 (line in Coconut source)

#: type ProcessT m a b = MachineT m (Is a) b
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    ProcessT = _coconut.TypeAliasType("ProcessT", 'MachineT[Is[_coconut_typevar_A_1], _coconut_typevar_B_1]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    ProcessT = _coconut_type_alias('ProcessT', 'MachineT[Is[_coconut_typevar_A_1], _coconut_typevar_B_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1,))  #35 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'MachineT[T.Any, T.Any]', _coconut.globals())  #36 (line in Coconut source)



@_coconut_tco  #39 (line in Coconut source)
def _asking(  #39 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], _P],  #40 (line in Coconut source)
    otherwise: _P=stopped  #41 (line in Coconut source)
    ) -> _P:  #42 (line in Coconut source)
    return _coconut_tail_call_of(Await)(func, Refl, otherwise)  #42 (line in Coconut source)


# Putting them together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #39 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def feedTo(ma: MachineT[_coconut_typevar_K_0, _coconut_typevar_A_2], mp: MachineT[Is[_coconut_typevar_A_2], _coconut_typevar_B_2]) -> MachineT[_coconut_typevar_K_0, _coconut_typevar_B_2]:  #48 (line in Coconut source)
    """
    (~>) :: Monad m => MachineT m k b -> ProcessT m b c -> MachineT m k c
    -- gives everything that a machine gives to a process
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: _feed(mp, ma))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedTo)  #48 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def feedFrom(mp: MachineT[Is[_coconut_typevar_A_3], _coconut_typevar_B_3], ma: MachineT[_coconut_typevar_K_1, _coconut_typevar_A_3]) -> MachineT[_coconut_typevar_K_1, _coconut_typevar_B_3]:  #56 (line in Coconut source)
    """
    (<~) :: Monad m => ProcessT m b c -> MachineT m k b -> MachineT m k c
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(ma, mp)  #60 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedFrom)  #56 (line in Coconut source)


_coconut_op_U7e_U3e = feedTo  #66 (line in Coconut source)
_coconut_op_U3c_U7e = feedFrom  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _feed(mp: _P, ma: _P) -> _P:  #70 (line in Coconut source)
    _coconut_case_match_to_0 = force(mp)  #71 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #72 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #72 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #72 (line in Coconut source)
        x = _coconut.unmatched  #72 (line in Coconut source)
        rest = _coconut.unmatched  #72 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #72 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #72 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #72 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #72 (line in Coconut source)
            _coconut_case_match_check_0 = True  #72 (line in Coconut source)
    if _coconut_case_match_check_0:  #72 (line in Coconut source)
        x = _coconut_match_set_name_x  #72 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _feed(rest, ma)))  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #74 (line in Coconut source)
            action = _coconut.unmatched  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #74 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            action = _coconut_match_set_name_action  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(_feed, {1: ma}, 2, ()))  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #76 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #76 (line in Coconut source)
            waiting = _coconut.unmatched  #76 (line in Coconut source)
            func = _coconut.unmatched  #76 (line in Coconut source)
            otherwise = _coconut.unmatched  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #76 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #76 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2[0]  #76 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_2[2]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #76 (line in Coconut source)
            func = _coconut_match_set_name_func  #76 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            _coconut_case_match_to_1 = force(ma)  #77 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #78 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #78 (line in Coconut source)
                _coconut_match_set_name_more = _coconut.unmatched  #78 (line in Coconut source)
                y = _coconut.unmatched  #78 (line in Coconut source)
                more = _coconut.unmatched  #78 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #78 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_3[1]  #78 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_1:  #78 (line in Coconut source)
                y = _coconut_match_set_name_y  #78 (line in Coconut source)
                more = _coconut_match_set_name_more  #78 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #78 (line in Coconut source)
                return _coconut_tail_call_of(_feed)(func(y), more)  #79 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #80 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut.unmatched  #80 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut.unmatched  #80 (line in Coconut source)
                    _coconut_match_set_name_or_else = _coconut.unmatched  #80 (line in Coconut source)
                    use = _coconut.unmatched  #80 (line in Coconut source)
                    request = _coconut.unmatched  #80 (line in Coconut source)
                    or_else = _coconut.unmatched  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #80 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_4[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_4[1]  #80 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_4[2]  #80 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_case_match_check_1:  #80 (line in Coconut source)
                    use = _coconut_match_set_name_use  #80 (line in Coconut source)
                    request = _coconut_match_set_name_request  #80 (line in Coconut source)
                    or_else = _coconut_match_set_name_or_else  #80 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #80 (line in Coconut source)
                    return _coconut_tail_call_of(Await)(  #81 (line in Coconut source)
                        lambda x: _feed(waiting, use(x)),  #82 (line in Coconut source)
                        request,  #83 (line in Coconut source)
                        Later(lambda: _feed(waiting, or_else)))  #84 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #86 (line in Coconut source)
                    _coconut_match_set_name_source_action = _coconut.unmatched  #86 (line in Coconut source)
                    source_action = _coconut.unmatched  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_source_action = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #86 (line in Coconut source)
                if _coconut_case_match_check_1:  #86 (line in Coconut source)
                    source_action = _coconut_match_set_name_source_action  #86 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #86 (line in Coconut source)
                    return _coconut_tail_call_of(acting)(source_action, _coconut_partial(_feed, waiting))  #87 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #88 (line in Coconut source)
                return _coconut_tail_call_of(_feed)(otherwise, stopped)  #89 (line in Coconut source)
        else:  #90 (line in Coconut source)
            return stopped  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #70 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def supply(xs: _coconut.typing.Iterable[_coconut_typevar_A_4], m: MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_B_4]) -> MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_B_4]:  #94 (line in Coconut source)
    """
    supply :: (Foldable f, Monad m) => f a -> ProcessT m a b -> ProcessT m a b
    -- a process that has been given some of its inputs
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: _supply(tuple(toList(xs)), 0, m))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supply)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _supply(xs: T.Tuple[T.Any, ...], i: int, m: _P) -> _P:  #102 (line in Coconut source)
    if i == len(xs):  #103 (line in Coconut source)
        return m  #104 (line in Coconut source)
    _coconut_case_match_to_2 = force(m)  #105 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #106 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #106 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #106 (line in Coconut source)
        x = _coconut.unmatched  #106 (line in Coconut source)
        rest = _coconut.unmatched  #106 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #106 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #106 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #106 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #106 (line in Coconut source)
            _coconut_case_match_check_2 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_2:  #106 (line in Coconut source)
        x = _coconut_match_set_name_x  #106 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #106 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #106 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _supply(xs, i, rest)))  #107 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #108 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #108 (line in Coconut source)
            func = _coconut.unmatched  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #108 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Await, 'Await', 3)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #108 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7[0]  #108 (line in Coconut source)
                _coconut_case_match_check_2 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_2:  #108 (line in Coconut source)
            func = _coconut_match_set_name_func  #108 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of(_supply)(xs, i + 1, func(xs[i]))  #109 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #110 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #110 (line in Coconut source)
            action = _coconut.unmatched  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #110 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #110 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_8[0]  #110 (line in Coconut source)
                _coconut_case_match_check_2 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_2:  #110 (line in Coconut source)
            action = _coconut_match_set_name_action  #110 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #110 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_supply, xs, i))  #111 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #112 (line in Coconut source)
        return stopped  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_supply)  #102 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def process(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: _P) -> _P:  #116 (line in Coconut source)
    """
    process :: Monad m => (forall a. k a -> i -> a) -> MachineT m k o -> ProcessT m i o
    -- a process from any machine, given what to make of an input for a request
    """  #120 (line in Coconut source)
    _coconut_case_match_to_3 = m  #121 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #122 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #122 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #122 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #122 (line in Coconut source)
        x = _coconut.unmatched  #122 (line in Coconut source)
        rest = _coconut.unmatched  #122 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #122 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_3, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #122 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #122 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #122 (line in Coconut source)
            _coconut_case_match_check_3 = True  #122 (line in Coconut source)
    if _coconut_case_match_check_3:  #122 (line in Coconut source)
        x = _coconut_match_set_name_x  #122 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #122 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #122 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: process(func, rest)))  #123 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #124 (line in Coconut source)
            _coconut_match_set_name_use = _coconut.unmatched  #124 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #124 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #124 (line in Coconut source)
            use = _coconut.unmatched  #124 (line in Coconut source)
            request = _coconut.unmatched  #124 (line in Coconut source)
            otherwise = _coconut.unmatched  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #124 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_3, Await, 'Await', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #124 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_10[0]  #124 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_10[1]  #124 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_10[2]  #124 (line in Coconut source)
                _coconut_case_match_check_3 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_3:  #124 (line in Coconut source)
            use = _coconut_match_set_name_use  #124 (line in Coconut source)
            request = _coconut_match_set_name_request  #124 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #124 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #124 (line in Coconut source)
            return _coconut_tail_call_of(_asking)(  #125 (line in Coconut source)
                (lambda x: process(func, use(func(request, x)))),  #126 (line in Coconut source)
                Later(lambda: process(func, otherwise)))  #127 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #129 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #129 (line in Coconut source)
            get = _coconut.unmatched  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Later if TYPE_CHECKING or _coconut_type(Later) is _coconut_type else _coconut_checkable(Later)):  #129 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, Later, 'Later', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #129 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_11[0]  #129 (line in Coconut source)
                _coconut_case_match_check_3 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_3:  #129 (line in Coconut source)
            get = _coconut_match_set_name_get  #129 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #129 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: process(func, get()))  #130 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #131 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #131 (line in Coconut source)
            action = _coconut.unmatched  #131 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #131 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #131 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_12[0]  #131 (line in Coconut source)
                _coconut_case_match_check_3 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_3:  #131 (line in Coconut source)
            action = _coconut_match_set_name_action  #131 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #131 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(process, func))  #132 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            assert not _coconut.isinstance(m, (_coconut.unhandled_data_type(Yield, 2)[0] or Yield, _coconut.unhandled_data_type(Await, 3)[0] or Await, _coconut.unhandled_data_type(Later, 1)[0] or Later, _coconut.unhandled_data_type(Acting, 1)[0] or Acting))  #133 (line in Coconut source)
        return m  #134 (line in Coconut source)


# Processes:


#: echo :: Process a a
#: -- gives its inputs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(process)  #116 (line in Coconut source)


echo: MachineT[Is[T.Any], T.Any] = _asking(lambda x: Yield(x, Later(lambda: echo)))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def mapping(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_5]) -> MachineT[Is[_coconut_typevar_A_5], _coconut_typevar_B_5]:  #145 (line in Coconut source)
    """
    mapping :: Category k => (a -> b) -> Machine (k a) b
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(func(x), Later(lambda: mapping(func))))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapping)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def autoM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[Is[T.Any], T.Any]:  #152 (line in Coconut source)
    """
    autoM :: (Category k, Monad m) => (a -> m b) -> MachineT m (k a) b
    -- does an action for each input, and gives its result
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(  #157 (line in Coconut source)
        lambda x: acting(  #158 (line in Coconut source)
            func(x), lambda y: Yield(y, Later(lambda: autoM(func)))))  #159 (line in Coconut source)


#: traversing :: (Category k, Monad m) => (a -> m b) -> MachineT m (k a) b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoM)  #152 (line in Coconut source)


traversing = autoM  #165 (line in Coconut source)
#: sequencing :: (Category k, Monad m) => MachineT m (k (m a)) a
#: -- does each action that it's given
sequencing: MachineT[Is[T.Any], T.Any] = autoM(ident)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def filtered(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any]) -> MachineT[Is[_coconut_typevar_A_6], _coconut_typevar_A_6]:  #171 (line in Coconut source)
    """
    filtered :: (a -> Bool) -> Process a a
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, Later(lambda: filtered(pred))) if pred(x) else filtered(pred))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filtered)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def taking(n: int) -> MachineT[Is[T.Any], T.Any]:  #178 (line in Coconut source)
    """
    taking :: Int -> Process a a
    -- gives the first n, and stops without asking for another
    """  #182 (line in Coconut source)
    if n <= 0:  #183 (line in Coconut source)
        return stopped  #183 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, Later(lambda: taking(n - 1))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def dropping(n: int) -> MachineT[Is[T.Any], T.Any]:  #186 (line in Coconut source)
    """
    dropping :: Int -> Process a a
    """  #189 (line in Coconut source)
    if n <= 0:  #190 (line in Coconut source)
        return echo  #190 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda _: dropping(n - 1))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropping)  #186 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def takingWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Any]) -> MachineT[Is[_coconut_typevar_A_7], _coconut_typevar_A_7]:  #193 (line in Coconut source)
    """
    takingWhile :: (a -> Bool) -> Process a a
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, Later(lambda: takingWhile(pred))) if pred(x) else stopped)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takingWhile)  #193 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def droppingWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], T.Any]) -> MachineT[Is[_coconut_typevar_A_8], _coconut_typevar_A_8]:  #200 (line in Coconut source)
    """
    droppingWhile :: (a -> Bool) -> Process a a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: droppingWhile(pred) if pred(x) else Yield(x, echo))  #204 (line in Coconut source)


#: takingJusts :: Process (Maybe a) a
#: -- until there's a Nothing
if not TYPE_CHECKING: _coconut_lazy_annotate_def(droppingWhile)  #200 (line in Coconut source)


takingJusts: MachineT[Is[Maybe[T.Any]], T.Any] = _asking(  #209 (line in Coconut source)
    _coconut_lambda_partial(maybe, stopped, lambda x: Yield(x, Later(lambda: takingJusts))))  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def buffered(n: int) -> MachineT[Is[T.Any], T.List[T.Any]]:  #214 (line in Coconut source)
    """
    buffered :: Int -> Process a [a]
    -- lists of n inputs, the last of which can be shorter
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: _buffering(n, (x,)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buffered)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _buffering(n: int, got: T.Tuple[T.Any, ...]) -> _P:  #222 (line in Coconut source)
    if len(got) >= n:  #223 (line in Coconut source)
        return _coconut_tail_call_of(Yield)([*got,], Later(lambda: buffered(n)))  #223 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(  #224 (line in Coconut source)
            (lambda x: _buffering(n, (*got, x))), Later(lambda: Yield([*got,], stopped)))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_buffering)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def prepended(xs: T.Any) -> MachineT[Is[T.Any], T.Any]:  #230 (line in Coconut source)
    """
    prepended :: Foldable f => f a -> Process a a
    -- gives these before its inputs
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_giving)(toList(xs), echo)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepended)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _giving(xs: T.Any, after: _P) -> _P:  #238 (line in Coconut source)
    """Gives everything in xs (which is only looked at as far as it's needed), and then goes on with another machine."""  #239 (line in Coconut source)
    _coconut_where_end_0 = object()  #241 (line in Coconut source)

    @_coconut_tco  #243 (line in Coconut source)
    def _coconut_where__next_of_0(it: T.Iterator[T.Any]) -> _P:  #243 (line in Coconut source)
        return _coconut_tail_call_of(Later)(  #243 (line in Coconut source)
            memoize(1)(lambda: _coconut_where__given_0(next(it, _coconut_where_end_0), it)))  #244 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__next_of_0, None, lambda: {"T": lambda: T, "_P": lambda: _P})  #243 (line in Coconut source)


    @_coconut_tco  #247 (line in Coconut source)
    def _coconut_where__given_0(x: T.Any, it: T.Iterator[T.Any]) -> _P:  #247 (line in Coconut source)
        if x is _coconut_where_end_0:  #248 (line in Coconut source)
            return after  #248 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, _coconut_where__next_of_0(it))  #248 (line in Coconut source)


    #: asParts :: Foldable f => Process (f a) a
    #: -- everything that's in each input
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__given_0, None, lambda: {"T": lambda: T, "_P": lambda: _P})  #247 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where__next_of_0)(iter(xs))  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_giving)  #238 (line in Coconut source)


asParts: MachineT[Is[T.Any], T.Any] = _asking(lambda xs: _giving(toList(xs), asParts))  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)
#: flattened :: Foldable f => Process (f a) a
flattened = asParts  #256 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def sinkPart_(split: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], m: _P) -> _P:  #259 (line in Coconut source)
    """
    sinkPart_ :: Monad m => (a -> (b, c)) -> ProcessT m c Void -> ProcessT m a b
    -- gives a part of each input, and the other part to a process that doesn't
    --  give anything itself
    """  #264 (line in Coconut source)
    _coconut_case_match_to_4 = force(m)  #265 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #266 (line in Coconut source)
    if TYPE_CHECKING:  #266 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #266 (line in Coconut source)
        _coconut_match_set_name_func = _coconut.unmatched  #266 (line in Coconut source)
        _coconut_match_set_name_otherwise = _coconut.unmatched  #266 (line in Coconut source)
        func = _coconut.unmatched  #266 (line in Coconut source)
        otherwise = _coconut.unmatched  #266 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #266 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_4, Await, 'Await', 3)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #266 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_13[0]  #266 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_match_temp_13[2]  #266 (line in Coconut source)
            _coconut_case_match_check_4 = True  #266 (line in Coconut source)
    if _coconut_case_match_check_4:  #266 (line in Coconut source)
        func = _coconut_match_set_name_func  #266 (line in Coconut source)
        otherwise = _coconut_match_set_name_otherwise  #266 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #266 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #267 (line in Coconut source)
            else:  #267 (line in Coconut source)
                try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #267 (line in Coconut source)
                except _coconut.NameError: pass  #267 (line in Coconut source)
            @_coconut_tco  #267 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #267 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
                if TYPE_CHECKING:  #267 (line in Coconut source)
                    _coconut_match_set_name_keep = _coconut.unmatched  #267 (line in Coconut source)
                    _coconut_match_set_name_sink = _coconut.unmatched  #267 (line in Coconut source)
                    keep = _coconut.unmatched  #267 (line in Coconut source)
                    sink = _coconut.unmatched  #267 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #267 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((keep, sink))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #267 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #267 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((keep, sink))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
                _coconut_match_set_name_keep = _coconut_match_temp_14[0]  #267 (line in Coconut source)
                _coconut_match_set_name_sink = _coconut_match_temp_14[1]  #267 (line in Coconut source)
                if _coconut_match_kwargs:  #267 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((keep, sink))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
                keep = _coconut_match_set_name_keep  #267 (line in Coconut source)
                sink = _coconut_match_set_name_sink  #267 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #267 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((keep, sink))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(  #270 (line in Coconut source)
                                keep, Later(lambda: sinkPart_(split, func(sink))))  #271 (line in Coconut source)

            return _coconut_lambda_0  #267 (line in Coconut source)
        return _coconut_tail_call_of(_asking)(  #267 (line in Coconut source)
                (lambda x: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, )))  #269 (line in Coconut source)
                )(split(x))),  #273 (line in Coconut source)
            Later(lambda: sinkPart_(split, otherwise)))  #275 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #277 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #277 (line in Coconut source)
            action = _coconut.unmatched  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #277 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_4, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_15[0]  #277 (line in Coconut source)
                _coconut_case_match_check_4 = True  #277 (line in Coconut source)
        if _coconut_case_match_check_4:  #277 (line in Coconut source)
            action = _coconut_match_set_name_action  #277 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #277 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(sinkPart_, split))  #278 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #279 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #279 (line in Coconut source)
            x = _coconut.unmatched  #279 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #279 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_4, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #279 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #279 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16[0]  #279 (line in Coconut source)
                _coconut_case_match_check_4 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_4:  #279 (line in Coconut source)
            x = _coconut_match_set_name_x  #279 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #279 (line in Coconut source)
            raise TypeError(  #280 (line in Coconut source)
                f"sinkPart_'s process gave {x!r}, but it can't give anything")  #281 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #283 (line in Coconut source)
        return stopped  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkPart_)  #259 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def scan(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_A_9], x: _coconut_typevar_A_9) -> MachineT[Is[_coconut_typevar_B_6], _coconut_typevar_A_9]:  #287 (line in Coconut source)
    """
    scan :: Category k => (a -> b -> a) -> a -> Machine (k b) a
    -- x, and what it has become after each input
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(Yield)(x, _asking(lambda y: scan(func, func(x, y))))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #287 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def scan1(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_A_10], _coconut_typevar_A_10]) -> MachineT[Is[_coconut_typevar_A_10], _coconut_typevar_A_10]:  #295 (line in Coconut source)
    """
    scan1 :: Category k => (a -> a -> a) -> Machine (k a) a
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(_coconut_builtin_partial(scan, func))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan1)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def scanMap(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[Is[T.Any], T.Any]:  #302 (line in Coconut source)
    """
    scanMap :: (Category k, Monoid b) => (a -> b) -> Machine (k a) b
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(scan)(lambda x, y: (mappend)(x, func(y)), mempty)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanMap)  #302 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #309 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_7], _coconut_typevar_A_11], x: _coconut_typevar_A_11) -> MachineT[Is[_coconut_typevar_B_7], _coconut_typevar_A_11]:  #309 (line in Coconut source)
    """
    fold :: Category k => (a -> b -> a) -> a -> Machine (k b) a
    -- gives one thing, once there aren't any more inputs
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(_asking)((lambda y: fold(func, func(x, y))), Later(lambda: Yield(x, stopped)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #309 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def fold1(func: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], _coconut_typevar_A_12]) -> MachineT[Is[_coconut_typevar_A_12], _coconut_typevar_A_12]:  #317 (line in Coconut source)
    """
    fold1 :: Category k => (a -> a -> a) -> Machine (k a) a
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(_coconut_partial(fold, func))  #321 (line in Coconut source)


#: final :: Category k => Machine (k a) a
#: -- the last input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1)  #317 (line in Coconut source)


final: MachineT[Is[T.Any], T.Any] = fold1(lambda _, x: x)  #326 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def finalOr(x: _coconut_typevar_A_13) -> MachineT[Is[_coconut_typevar_A_13], _coconut_typevar_A_13]:  #329 (line in Coconut source)
    """
    finalOr :: Category k => a -> Machine (k a) a
    -- the last input, or x if there wasn't one
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(fold)((lambda _, y: y), x)  #334 (line in Coconut source)


#: largest :: (Category k, Ord a) => Machine (k a) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalOr)  #329 (line in Coconut source)


largest: MachineT[Is[T.Any], T.Any] = fold1(max)  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)
#: smallest :: (Category k, Ord a) => Machine (k a) a
smallest: MachineT[Is[T.Any], T.Any] = fold1(min)  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_14) -> MachineT[Is[_coconut_typevar_A_14], _coconut_typevar_A_14]:  #343 (line in Coconut source)
    """
    intersperse :: Category k => a -> Machine (k a) a
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, _separated(sep)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #343 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _separated(sep: T.Any) -> _P:  #350 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(  #350 (line in Coconut source)
        lambda x: Yield(sep, Yield(x, Later(lambda: _separated(sep)))))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #350 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def reading(tp: T.Type[_coconut_typevar_A_15]) -> MachineT[Is[str], _coconut_typevar_A_15]:  #355 (line in Coconut source)
    """
    reading :: (Category k, Read a) => Machine (k String) a
    -- reads each input as a tp, and stops at one that isn't
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(  #360 (line in Coconut source)
        lambda s: maybe(  #361 (line in Coconut source)
            stopped, lambda x: Yield(x, Later(lambda: reading(tp))), readMaybe(s, tp)))  #362 (line in Coconut source)


#: showing :: (Category k, Show a) => Machine (k a) String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reading)  #355 (line in Coconut source)


showing: MachineT[Is[T.Any], str] = mapping(show)  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def strippingPrefix(prefix: _P, m: _P) -> _P:  #371 (line in Coconut source)
    """
    strippingPrefix :: (Eq b, Monad m) => MachineT m (k a) b -> MachineT m (k a) b -> MachineT m (k a) b
    -- what a machine gives after the outputs of the first one, or nothing if it
    --  doesn't start with them
    """  #376 (line in Coconut source)
    _coconut_case_match_to_5 = force(prefix)  #377 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #378 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #378 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #378 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #378 (line in Coconut source)
        x = _coconut.unmatched  #378 (line in Coconut source)
        rest = _coconut.unmatched  #378 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #378 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_5, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #378 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #378 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_17[1]  #378 (line in Coconut source)
            _coconut_case_match_check_5 = True  #378 (line in Coconut source)
    if _coconut_case_match_check_5:  #378 (line in Coconut source)
        x = _coconut_match_set_name_x  #378 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #378 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #378 (line in Coconut source)
        return _coconut_tail_call_of(_verify)(x, rest, m)  #379 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #380 (line in Coconut source)
        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #380 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #380 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #380 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #380 (line in Coconut source)
            func = _coconut.unmatched  #380 (line in Coconut source)
            request = _coconut.unmatched  #380 (line in Coconut source)
            otherwise = _coconut.unmatched  #380 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #380 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_5, Await, 'Await', 3)  # type: _coconut_matched_fields  #380 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #380 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18[0]  #380 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_18[1]  #380 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_18[2]  #380 (line in Coconut source)
                _coconut_case_match_check_5 = True  #380 (line in Coconut source)
        if _coconut_case_match_check_5:  #380 (line in Coconut source)
            func = _coconut_match_set_name_func  #380 (line in Coconut source)
            request = _coconut_match_set_name_request  #380 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #380 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #380 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #381 (line in Coconut source)
                lambda x: strippingPrefix(func(x), m),  #382 (line in Coconut source)
                request,  #383 (line in Coconut source)
                Later(lambda: strippingPrefix(otherwise, m)))  #384 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #386 (line in Coconut source)
        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #386 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #386 (line in Coconut source)
            action = _coconut.unmatched  #386 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #386 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_5, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #386 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #386 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_19[0]  #386 (line in Coconut source)
                _coconut_case_match_check_5 = True  #386 (line in Coconut source)
        if _coconut_case_match_check_5:  #386 (line in Coconut source)
            action = _coconut_match_set_name_action  #386 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #386 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(strippingPrefix, {1: m}, 2, ()))  #387 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #388 (line in Coconut source)
        return m  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strippingPrefix)  #371 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _verify(x: T.Any, rest: _P, m: _P) -> _P:  #392 (line in Coconut source)
    _coconut_case_match_to_6 = force(m)  #393 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #394 (line in Coconut source)
    if TYPE_CHECKING:  #394 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #394 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #394 (line in Coconut source)
        _coconut_match_set_name_m_rest = _coconut.unmatched  #394 (line in Coconut source)
        y = _coconut.unmatched  #394 (line in Coconut source)
        m_rest = _coconut.unmatched  #394 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #394 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_6, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #394 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #394 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_20[0]  #394 (line in Coconut source)
            _coconut_match_set_name_m_rest = _coconut_match_temp_20[1]  #394 (line in Coconut source)
            _coconut_case_match_check_6 = True  #394 (line in Coconut source)
    if _coconut_case_match_check_6:  #394 (line in Coconut source)
        y = _coconut_match_set_name_y  #394 (line in Coconut source)
        m_rest = _coconut_match_set_name_m_rest  #394 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #394 (line in Coconut source)
        if x == y:  #395 (line in Coconut source)
            return _coconut_tail_call_of(strippingPrefix)(rest, m_rest)  #395 (line in Coconut source)
        return stopped  #395 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #396 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #396 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #396 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #396 (line in Coconut source)
            func = _coconut.unmatched  #396 (line in Coconut source)
            request = _coconut.unmatched  #396 (line in Coconut source)
            otherwise = _coconut.unmatched  #396 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #396 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_6, Await, 'Await', 3)  # type: _coconut_matched_fields  #396 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #396 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21[0]  #396 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_21[1]  #396 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_21[2]  #396 (line in Coconut source)
                _coconut_case_match_check_6 = True  #396 (line in Coconut source)
        if _coconut_case_match_check_6:  #396 (line in Coconut source)
            func = _coconut_match_set_name_func  #396 (line in Coconut source)
            request = _coconut_match_set_name_request  #396 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #396 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #396 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #397 (line in Coconut source)
                lambda y: _verify(x, rest, func(y)),  #398 (line in Coconut source)
                request,  #399 (line in Coconut source)
                Later(lambda: _verify(x, rest, otherwise)))  #400 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #402 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #402 (line in Coconut source)
            action = _coconut.unmatched  #402 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #402 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_6, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #402 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_22[0]  #402 (line in Coconut source)
                _coconut_case_match_check_6 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_6:  #402 (line in Coconut source)
            action = _coconut_match_set_name_action  #402 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #402 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_verify, x, rest))  #403 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #404 (line in Coconut source)
        return stopped  #405 (line in Coconut source)


# Other things that are processes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verify)  #392 (line in Coconut source)


if TYPE_CHECKING:  #411 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    def auto(x: T.Any) -> MachineT[Is[T.Any], T.Any]:  #411 (line in Coconut source)
        """
    class Automaton k where
        auto :: k a b -> Process a b
    -- the process that's like a function, a Mealy, or a Moore. For a type of your
    --  own, define an __auto__ method.
    """  #411 (line in Coconut source)

        _coconut_case_x_0 = x  #419 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__auto__"):  #419 (line in Coconut source)
            return method(_coconut_case_x_0, "__auto__")()  #419 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Is, _coconut.typing.cast(Is, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #420 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #420 (line in Coconut source)
            return echo  #420 (line in Coconut source)
        func = _coconut_sentinel  #421 (line in Coconut source)
        if callable(func):  #421 (line in Coconut source)
            return mapping(func)  #421 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #422 (line in Coconut source)
        return noInstance("Automaton", _coconut_case_x_1)  #422 (line in Coconut source)


else:  #411 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MachineT[Is[T.Any], T.Any]'})  #411 (line in Coconut source)
    def auto(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)
        """
    class Automaton k where
        auto :: k a b -> Process a b
    -- the process that's like a function, a Mealy, or a Moore. For a type of your
    --  own, define an __auto__ method.
    """  #411 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #411 (line in Coconut source)
        if not _coconut_match_check_0:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #419 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #419 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #419 (line in Coconut source)
                if not _coconut_match_kwargs:  #419 (line in Coconut source)
                    _coconut_match_check_0 = True  #419 (line in Coconut source)
            if _coconut_match_check_0:  #419 (line in Coconut source)
                x = _coconut_match_set_name_x  #419 (line in Coconut source)
                if (defines)(x, "__auto__"):  #419 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__auto__"))()  #419 (line in Coconut source)
                else:  #419 (line in Coconut source)
                    _coconut_match_check_0 = False  #419 (line in Coconut source)

        if not _coconut_match_check_0:  #420 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #420 (line in Coconut source)
            if _coconut_match_args_len == 1:  #420 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Is):  #420 (line in Coconut source)
                    if not _coconut_match_kwargs:  #420 (line in Coconut source)
                        _coconut_match_check_0 = True  #420 (line in Coconut source)
            if _coconut_match_check_0:  #420 (line in Coconut source)

                return echo  #420 (line in Coconut source)

        if not _coconut_match_check_0:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #421 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_24  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_0 = True  #421 (line in Coconut source)
            if _coconut_match_check_0:  #421 (line in Coconut source)
                func = _coconut_match_set_name_func  #421 (line in Coconut source)
                if callable(func):  #421 (line in Coconut source)

                    return _coconut_tail_call_of(mapping)(func)  #421 (line in Coconut source)
                else:  #421 (line in Coconut source)
                    _coconut_match_check_0 = False  #421 (line in Coconut source)

        if not _coconut_match_check_0:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #422 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_0 = True  #422 (line in Coconut source)
            if _coconut_match_check_0:  #422 (line in Coconut source)
                x = _coconut_match_set_name_x  #422 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Automaton", x)  #422 (line in Coconut source)



        if _coconut_match_check_0 is False:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def auto', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)




if TYPE_CHECKING:  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def autoT(x: T.Any) -> MachineT[Is[T.Any], T.Any]:  #425 (line in Coconut source)
        """
    class AutomatonM x where
        autoT :: Monad m => x m a b -> ProcessT m a b
    -- the process that's like a Kleisli, a MealyT, or a MooreT. For a type of
    --  your own, define an __autoT__ method.
    """  #425 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Kleisli, 'Kleisli', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_x_2 = x  #433 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__autoT__"):  #433 (line in Coconut source)
            return method(_coconut_case_x_2, "__autoT__")()  #433 (line in Coconut source)
        if _coconut.isinstance(x, Kleisli):  #434 (line in Coconut source)
            func = _coconut_sentinel  #434 (line in Coconut source)
            return autoM(func)  #434 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #435 (line in Coconut source)
        return noInstance("AutomatonM", _coconut_case_x_3)  #435 (line in Coconut source)


else:  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MachineT[Is[T.Any], T.Any]'})  #425 (line in Coconut source)
    def autoT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #425 (line in Coconut source)
        """
    class AutomatonM x where
        autoT :: Monad m => x m a b -> ProcessT m a b
    -- the process that's like a Kleisli, a MealyT, or a MooreT. For a type of
    --  your own, define an __autoT__ method.
    """  #425 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #425 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #425 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #425 (line in Coconut source)
        if not _coconut_match_check_1:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #433 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #433 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #433 (line in Coconut source)
                if not _coconut_match_kwargs:  #433 (line in Coconut source)
                    _coconut_match_check_1 = True  #433 (line in Coconut source)
            if _coconut_match_check_1:  #433 (line in Coconut source)
                x = _coconut_match_set_name_x  #433 (line in Coconut source)
                if (defines)(x, "__autoT__"):  #433 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__autoT__"))()  #433 (line in Coconut source)
                else:  #433 (line in Coconut source)
                    _coconut_match_check_1 = False  #433 (line in Coconut source)

        if not _coconut_match_check_1:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Kleisli if TYPE_CHECKING or _coconut_type(Kleisli) is _coconut_type else _coconut_checkable(Kleisli)):  #434 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Kleisli, 'Kleisli', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_28[0]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_1 = True  #434 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #434 (line in Coconut source)
                        _coconut_match_check_1 = None  #434 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Kleisli, 'Kleisli', 1, ())  #434 (line in Coconut source)
            if _coconut_match_check_1:  #434 (line in Coconut source)
                func = _coconut_match_set_name_func  #434 (line in Coconut source)

                return _coconut_tail_call_of(autoM)(func)  #434 (line in Coconut source)

        if not _coconut_match_check_1:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #435 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_1 = True  #435 (line in Coconut source)
            if _coconut_match_check_1:  #435 (line in Coconut source)
                x = _coconut_match_set_name_x  #435 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("AutomatonM", x)  #435 (line in Coconut source)



        if not _coconut_match_check_1:  #425 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def autoT', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #425 (line in Coconut source)




__all__ = ["_coconut_op_U7e_U3e", "_coconut_op_U3c_U7e",  #438 (line in Coconut source)
    "feedTo",  #441 (line in Coconut source)
    "feedFrom",  #442 (line in Coconut source)
    "supply",  #443 (line in Coconut source)
    "process",  #444 (line in Coconut source)
    "echo",  #445 (line in Coconut source)
    "mapping",  #446 (line in Coconut source)
    "autoM",  #447 (line in Coconut source)
    "traversing",  #448 (line in Coconut source)
    "sequencing",  #449 (line in Coconut source)
    "filtered",  #450 (line in Coconut source)
    "taking",  #451 (line in Coconut source)
    "dropping",  #452 (line in Coconut source)
    "takingWhile",  #453 (line in Coconut source)
    "droppingWhile",  #454 (line in Coconut source)
    "takingJusts",  #455 (line in Coconut source)
    "buffered",  #456 (line in Coconut source)
    "prepended",  #457 (line in Coconut source)
    "asParts",  #458 (line in Coconut source)
    "flattened",  #459 (line in Coconut source)
    "sinkPart_",  #460 (line in Coconut source)
    "scan",  #461 (line in Coconut source)
    "scan1",  #462 (line in Coconut source)
    "scanMap",  #463 (line in Coconut source)
    "fold",  #464 (line in Coconut source)
    "fold1",  #465 (line in Coconut source)
    "final",  #466 (line in Coconut source)
    "finalOr",  #467 (line in Coconut source)
    "largest",  #468 (line in Coconut source)
    "smallest",  #469 (line in Coconut source)
    "intersperse",  #470 (line in Coconut source)
    "reading",  #471 (line in Coconut source)
    "showing",  #472 (line in Coconut source)
    "strippingPrefix",  #473 (line in Coconut source)
    "auto",  #474 (line in Coconut source)
    "autoT",  #475 (line in Coconut source)
    "Process",  #476 (line in Coconut source)
    "ProcessT"]  #477 (line in Coconut source)
