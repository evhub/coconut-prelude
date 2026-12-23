#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3081906

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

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
from prelude.Text.Read import readMaybe  #21 (line in Coconut source)

#: type Process a b = Machine (Is a) b
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    Process = _coconut.TypeAliasType("Process", 'MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Process = _coconut_type_alias('Process', 'MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0,))  #24 (line in Coconut source)

#: type ProcessT m a b = MachineT m (Is a) b
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    ProcessT = _coconut.TypeAliasType("ProcessT", 'MachineT[Is[_coconut_typevar_A_1], _coconut_typevar_B_1]', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    ProcessT = _coconut_type_alias('ProcessT', 'MachineT[Is[_coconut_typevar_A_1], _coconut_typevar_B_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1,))  #26 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'MachineT[T.Any, T.Any]', _coconut.globals())  #27 (line in Coconut source)



@_coconut_tco  #30 (line in Coconut source)
def _asking(func: _coconut.typing.Callable[[T.Any], _P], otherwise: _P=stopped) -> _P:  #30 (line in Coconut source)
    return _coconut_tail_call_of(Await)(func, Refl, otherwise)  #30 (line in Coconut source)


# Putting them together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #30 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def feedTo(ma: MachineT[_coconut_typevar_K_0, _coconut_typevar_A_2], mp: MachineT[Is[_coconut_typevar_A_2], _coconut_typevar_B_2]) -> MachineT[_coconut_typevar_K_0, _coconut_typevar_B_2]:  #36 (line in Coconut source)
    """
    (~>) :: Monad m => MachineT m k b -> ProcessT m b c -> MachineT m k c
    -- gives everything that a machine gives to a process
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: _feed(mp, ma))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedTo)  #36 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def feedFrom(mp: MachineT[Is[_coconut_typevar_A_3], _coconut_typevar_B_3], ma: MachineT[_coconut_typevar_K_1, _coconut_typevar_A_3]) -> MachineT[_coconut_typevar_K_1, _coconut_typevar_B_3]:  #44 (line in Coconut source)
    """
    (<~) :: Monad m => ProcessT m b c -> MachineT m k b -> MachineT m k c
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(ma, mp)  #48 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedFrom)  #44 (line in Coconut source)


_coconut_op_U7e_U3e = feedTo  #54 (line in Coconut source)
_coconut_op_U3c_U7e = feedFrom  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _feed(mp: _P, ma: _P) -> _P:  #58 (line in Coconut source)
    _coconut_case_match_to_0 = force(mp)  #59 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #60 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #60 (line in Coconut source)
        x = _coconut_sentinel  #60 (line in Coconut source)
        rest = _coconut_sentinel  #60 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #60 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #60 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #60 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #60 (line in Coconut source)
            _coconut_case_match_check_0 = True  #60 (line in Coconut source)
    if _coconut_case_match_check_0:  #60 (line in Coconut source)
        x = _coconut_match_set_name_x  #60 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _feed(rest, ma)))  #61 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #62 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #62 (line in Coconut source)
            action = _coconut_sentinel  #62 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #62 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_1[0]  #62 (line in Coconut source)
                _coconut_case_match_check_0 = True  #62 (line in Coconut source)
        if _coconut_case_match_check_0:  #62 (line in Coconut source)
            action = _coconut_match_set_name_action  #62 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(_feed, {1: ma}, 2, ()))  #63 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #64 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #64 (line in Coconut source)
            waiting = _coconut_sentinel  #64 (line in Coconut source)
            func = _coconut_sentinel  #64 (line in Coconut source)
            otherwise = _coconut_sentinel  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #64 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_case_match_to_0  #64 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2[0]  #64 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_2[2]  #64 (line in Coconut source)
                _coconut_case_match_check_0 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_0:  #64 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #64 (line in Coconut source)
            func = _coconut_match_set_name_func  #64 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            _coconut_case_match_to_1 = force(ma)  #65 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #66 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #66 (line in Coconut source)
                y = _coconut_sentinel  #66 (line in Coconut source)
                more = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #66 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #66 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #66 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_3[1]  #66 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_1:  #66 (line in Coconut source)
                y = _coconut_match_set_name_y  #66 (line in Coconut source)
                more = _coconut_match_set_name_more  #66 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #66 (line in Coconut source)
                return _coconut_tail_call_of(_feed)(func(y), more)  #67 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #68 (line in Coconut source)
                if TYPE_CHECKING:  #68 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #68 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_sentinel  #68 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_sentinel  #68 (line in Coconut source)
                    _coconut_match_set_name_or_else = _coconut_sentinel  #68 (line in Coconut source)
                    use = _coconut_sentinel  #68 (line in Coconut source)
                    request = _coconut_sentinel  #68 (line in Coconut source)
                    or_else = _coconut_sentinel  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Await):  #68 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_use = _coconut_match_temp_4[0]  #68 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_4[1]  #68 (line in Coconut source)
                        _coconut_match_set_name_or_else = _coconut_match_temp_4[2]  #68 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #68 (line in Coconut source)
                if _coconut_case_match_check_1:  #68 (line in Coconut source)
                    use = _coconut_match_set_name_use  #68 (line in Coconut source)
                    request = _coconut_match_set_name_request  #68 (line in Coconut source)
                    or_else = _coconut_match_set_name_or_else  #68 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #68 (line in Coconut source)
                    return _coconut_tail_call_of(Await)(lambda x: _feed(waiting, use(x)), request, Later(lambda: _feed(waiting, or_else)))  #69 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #70 (line in Coconut source)
                    _coconut_match_set_name_source_action = _coconut_sentinel  #70 (line in Coconut source)
                    source_action = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #70 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_source_action = _coconut_match_temp_5[0]  #70 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #70 (line in Coconut source)
                if _coconut_case_match_check_1:  #70 (line in Coconut source)
                    source_action = _coconut_match_set_name_source_action  #70 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #70 (line in Coconut source)
                    return _coconut_tail_call_of(acting)(source_action, _coconut_partial(_feed, waiting))  #71 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #72 (line in Coconut source)
                return _coconut_tail_call_of(_feed)(otherwise, stopped)  #73 (line in Coconut source)
        else:  #74 (line in Coconut source)
            return stopped  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #58 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def supply(xs: _coconut.typing.Iterable[_coconut_typevar_A_4], m: MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_B_4]) -> MachineT[Is[_coconut_typevar_A_4], _coconut_typevar_B_4]:  #78 (line in Coconut source)
    """
    supply :: (Foldable f, Monad m) => f a -> ProcessT m a b -> ProcessT m a b
    -- a process that has been given some of its inputs
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: _supply(tuple(toList(xs)), 0, m))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supply)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _supply(xs: T.Tuple[T.Any, ...], i: int, m: _P) -> _P:  #86 (line in Coconut source)
    if i == len(xs):  #87 (line in Coconut source)
        return m  #88 (line in Coconut source)
    _coconut_case_match_to_2 = force(m)  #89 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #90 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #90 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #90 (line in Coconut source)
        x = _coconut_sentinel  #90 (line in Coconut source)
        rest = _coconut_sentinel  #90 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Yield):  #90 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #90 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #90 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #90 (line in Coconut source)
            _coconut_case_match_check_2 = True  #90 (line in Coconut source)
    if _coconut_case_match_check_2:  #90 (line in Coconut source)
        x = _coconut_match_set_name_x  #90 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #90 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #90 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _supply(xs, i, rest)))  #91 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #92 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #92 (line in Coconut source)
            func = _coconut_sentinel  #92 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await):  #92 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Await, 'Await', 3)  # type: _coconut_matched_fields  #92 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #92 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7[0]  #92 (line in Coconut source)
                _coconut_case_match_check_2 = True  #92 (line in Coconut source)
        if _coconut_case_match_check_2:  #92 (line in Coconut source)
            func = _coconut_match_set_name_func  #92 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #92 (line in Coconut source)
            return _coconut_tail_call_of(_supply)(xs, i + 1, func(xs[i]))  #93 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #94 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #94 (line in Coconut source)
            action = _coconut_sentinel  #94 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting):  #94 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #94 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_8[0]  #94 (line in Coconut source)
                _coconut_case_match_check_2 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_2:  #94 (line in Coconut source)
            action = _coconut_match_set_name_action  #94 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #94 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_supply, xs, i))  #95 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #96 (line in Coconut source)
        return stopped  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_supply)  #86 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def process(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: _P) -> _P:  #100 (line in Coconut source)
    """
    process :: Monad m => (forall a. k a -> i -> a) -> MachineT m k o -> ProcessT m i o
    -- a process from any machine, given what to make of an input for a request
    """  #104 (line in Coconut source)
    _coconut_case_match_to_3 = m  #105 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #106 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #106 (line in Coconut source)
        x = _coconut_sentinel  #106 (line in Coconut source)
        rest = _coconut_sentinel  #106 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Yield):  #106 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_3, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #106 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #106 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #106 (line in Coconut source)
            _coconut_case_match_check_3 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_3:  #106 (line in Coconut source)
        x = _coconut_match_set_name_x  #106 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #106 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #106 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: process(func, rest)))  #107 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #108 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #108 (line in Coconut source)
            use = _coconut_sentinel  #108 (line in Coconut source)
            request = _coconut_sentinel  #108 (line in Coconut source)
            otherwise = _coconut_sentinel  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Await):  #108 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_3, Await, 'Await', 3)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #108 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_10[0]  #108 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_10[1]  #108 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_10[2]  #108 (line in Coconut source)
                _coconut_case_match_check_3 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_3:  #108 (line in Coconut source)
            use = _coconut_match_set_name_use  #108 (line in Coconut source)
            request = _coconut_match_set_name_request  #108 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #108 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of(_asking)((lambda x: process(func, use(func(request, x)))), Later(lambda: process(func, otherwise)))  #109 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #110 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #110 (line in Coconut source)
            get = _coconut_sentinel  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Later):  #110 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, Later, 'Later', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #110 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_11[0]  #110 (line in Coconut source)
                _coconut_case_match_check_3 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_3:  #110 (line in Coconut source)
            get = _coconut_match_set_name_get  #110 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #110 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: process(func, get()))  #111 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #112 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #112 (line in Coconut source)
            action = _coconut_sentinel  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Acting):  #112 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_12[0]  #112 (line in Coconut source)
                _coconut_case_match_check_3 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_3:  #112 (line in Coconut source)
            action = _coconut_match_set_name_action  #112 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #112 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(process, func))  #113 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            try: assert not _coconut.isinstance(m, (_coconut.unhandled_data_type(Yield, 2)[0] or Yield, _coconut.unhandled_data_type(Await, 3)[0] or Await, _coconut.unhandled_data_type(Later, 1)[0] or Later, _coconut.unhandled_data_type(Acting, 1)[0] or Acting))  #114 (line in Coconut source)
            finally: pass  #114 (line in Coconut source)
        return m  #115 (line in Coconut source)


# Processes:


#: echo :: Process a a
#: -- gives its inputs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(process)  #100 (line in Coconut source)


echo: MachineT[Is[T.Any], T.Any] = _asking(lambda x: Yield(x, Later(lambda: echo)))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def mapping(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_5]) -> MachineT[Is[_coconut_typevar_A_5], _coconut_typevar_B_5]:  #126 (line in Coconut source)
    """
    mapping :: Category k => (a -> b) -> Machine (k a) b
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(func(x), Later(lambda: mapping(func))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapping)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def autoM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[Is[T.Any], T.Any]:  #133 (line in Coconut source)
    """
    autoM :: (Category k, Monad m) => (a -> m b) -> MachineT m (k a) b
    -- does an action for each input, and gives its result
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: acting(func(x), lambda y: Yield(y, Later(lambda: autoM(func)))))  #138 (line in Coconut source)


#: traversing :: (Category k, Monad m) => (a -> m b) -> MachineT m (k a) b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoM)  #133 (line in Coconut source)


traversing = autoM  #142 (line in Coconut source)
#: sequencing :: (Category k, Monad m) => MachineT m (k (m a)) a
#: -- does each action that it's given
sequencing: MachineT[Is[T.Any], T.Any] = autoM(ident)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def filtered(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any]) -> MachineT[Is[_coconut_typevar_A_6], _coconut_typevar_A_6]:  #148 (line in Coconut source)
    """
    filtered :: (a -> Bool) -> Process a a
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, Later(lambda: filtered(pred))) if pred(x) else filtered(pred))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filtered)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def taking(n: int) -> MachineT[Is[T.Any], T.Any]:  #155 (line in Coconut source)
    """
    taking :: Int -> Process a a
    -- gives the first n, and stops without asking for another
    """  #159 (line in Coconut source)
    if n <= 0:  #160 (line in Coconut source)
        return stopped  #160 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, Later(lambda: taking(n - 1))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def dropping(n: int) -> MachineT[Is[T.Any], T.Any]:  #163 (line in Coconut source)
    """
    dropping :: Int -> Process a a
    """  #166 (line in Coconut source)
    if n <= 0:  #167 (line in Coconut source)
        return echo  #167 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda _: dropping(n - 1))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropping)  #163 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def takingWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Any]) -> MachineT[Is[_coconut_typevar_A_7], _coconut_typevar_A_7]:  #170 (line in Coconut source)
    """
    takingWhile :: (a -> Bool) -> Process a a
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, Later(lambda: takingWhile(pred))) if pred(x) else stopped)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takingWhile)  #170 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def droppingWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], T.Any]) -> MachineT[Is[_coconut_typevar_A_8], _coconut_typevar_A_8]:  #177 (line in Coconut source)
    """
    droppingWhile :: (a -> Bool) -> Process a a
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: droppingWhile(pred) if pred(x) else Yield(x, echo))  #181 (line in Coconut source)


#: takingJusts :: Process (Maybe a) a
#: -- until there's a Nothing
if not TYPE_CHECKING: _coconut_lazy_annotate_def(droppingWhile)  #177 (line in Coconut source)


takingJusts: MachineT[Is[Maybe[T.Any]], T.Any] = _asking(_coconut_lambda_partial(maybe, stopped, lambda x: Yield(x, Later(lambda: takingJusts))))  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def buffered(n: int) -> MachineT[Is[T.Any], T.List[T.Any]]:  #189 (line in Coconut source)
    """
    buffered :: Int -> Process a [a]
    -- lists of n inputs, the last of which can be shorter
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: _buffering(n, (x,)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buffered)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _buffering(n: int, got: T.Tuple[T.Any, ...]) -> _P:  #197 (line in Coconut source)
    if len(got) >= n:  #199 (line in Coconut source)
        return _coconut_tail_call_of(Yield)([*got,], Later(lambda: buffered(n)))  #199 (line in Coconut source)
    return _coconut_tail_call_of(_asking)((lambda x: _buffering(n, (*got, x))), Later(lambda: Yield([*got,], stopped)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_buffering)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def prepended(xs: T.Any) -> MachineT[Is[T.Any], T.Any]:  #204 (line in Coconut source)
    """
    prepended :: Foldable f => f a -> Process a a
    -- gives these before its inputs
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_giving)(toList(xs), echo)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepended)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _giving(xs: T.Any, after: _P) -> _P:  #212 (line in Coconut source)
    """Gives everything in xs (which is only looked at as far as it's needed), and then goes on with another machine."""  #213 (line in Coconut source)
    _coconut_where_end_0 = object()  #215 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _coconut_where__next_of_0(it: T.Iterator[T.Any]) -> _P:  #216 (line in Coconut source)
        return _coconut_tail_call_of(Later)(memoize(1)(lambda: _coconut_where__given_0(next(it, _coconut_where_end_0), it)))  #216 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__next_of_0, None, lambda: {"T": lambda: T, "_P": lambda: _P})  #216 (line in Coconut source)


    @_coconut_tco  #217 (line in Coconut source)
    def _coconut_where__given_0(x: T.Any, it: T.Iterator[T.Any]) -> _P:  #217 (line in Coconut source)
        if x is _coconut_where_end_0:  #217 (line in Coconut source)
            return after  #217 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, _coconut_where__next_of_0(it))  #217 (line in Coconut source)


#: asParts :: Foldable f => Process (f a) a
#: -- everything that's in each input
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__given_0, None, lambda: {"T": lambda: T, "_P": lambda: _P})  #217 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where__next_of_0)(iter(xs))  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_giving)  #212 (line in Coconut source)


asParts: MachineT[Is[T.Any], T.Any] = _asking(lambda xs: _giving(toList(xs), asParts))  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)
#: flattened :: Foldable f => Process (f a) a
flattened = asParts  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def sinkPart_(split: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], m: _P) -> _P:  #227 (line in Coconut source)
    """
    sinkPart_ :: Monad m => (a -> (b, c)) -> ProcessT m c Void -> ProcessT m a b
    -- gives a part of each input, and the other part to a process that doesn't
    --  give anything itself
    """  #232 (line in Coconut source)
    _coconut_case_match_to_4 = force(m)  #233 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #234 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #234 (line in Coconut source)
        _coconut_match_set_name_otherwise = _coconut_sentinel  #234 (line in Coconut source)
        func = _coconut_sentinel  #234 (line in Coconut source)
        otherwise = _coconut_sentinel  #234 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Await):  #234 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_4, Await, 'Await', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #234 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_13[0]  #234 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_match_temp_13[2]  #234 (line in Coconut source)
            _coconut_case_match_check_4 = True  #234 (line in Coconut source)
    if _coconut_case_match_check_4:  #234 (line in Coconut source)
        func = _coconut_match_set_name_func  #234 (line in Coconut source)
        otherwise = _coconut_match_set_name_otherwise  #234 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #234 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #236 (line in Coconut source)
            else:  #235 (line in Coconut source)
                try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #235 (line in Coconut source)
                except _coconut.NameError: pass  #235 (line in Coconut source)
            @_coconut_tco  #235 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #235 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
                _coconut_match_check_0 = False  #235 (line in Coconut source)
                if TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_match_set_name_keep = _coconut_sentinel  #235 (line in Coconut source)
                    _coconut_match_set_name_sink = _coconut_sentinel  #235 (line in Coconut source)
                    keep = _coconut_sentinel  #235 (line in Coconut source)
                    sink = _coconut_sentinel  #235 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
                if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #235 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #235 (line in Coconut source)
                        _coconut_match_set_name_keep = _coconut_match_temp_14[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_sink = _coconut_match_temp_14[1]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_0 = True  #235 (line in Coconut source)
                if _coconut_match_check_0:  #235 (line in Coconut source)
                    keep = _coconut_match_set_name_keep  #235 (line in Coconut source)
                    sink = _coconut_match_set_name_sink  #235 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #235 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(x => (def ((keep, sink)) => Yield(keep, Later(() => sinkPart_(split, func(sink)))))(split(x))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #235 (line in Coconut source)
                if _coconut_match_check_0 is False:  #235 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(x => (def ((keep, sink)) => Yield(keep, Later(() => sinkPart_(split, func(sink)))))(split(x))),', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(keep, Later(lambda: sinkPart_(split, func(sink))))  #236 (line in Coconut source)

            return _coconut_lambda_0  #235 (line in Coconut source)
        return _coconut_tail_call_of(_asking)(  #235 (line in Coconut source)
            (lambda x: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))(split(x))),  #236 (line in Coconut source)
            Later(lambda: sinkPart_(split, otherwise)))  #237 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #239 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #239 (line in Coconut source)
            action = _coconut_sentinel  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Acting):  #239 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_4, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #239 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_15[0]  #239 (line in Coconut source)
                _coconut_case_match_check_4 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_4:  #239 (line in Coconut source)
            action = _coconut_match_set_name_action  #239 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(sinkPart_, split))  #240 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #241 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #241 (line in Coconut source)
            x = _coconut_sentinel  #241 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Yield):  #241 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_4, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #241 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16[0]  #241 (line in Coconut source)
                _coconut_case_match_check_4 = True  #241 (line in Coconut source)
        if _coconut_case_match_check_4:  #241 (line in Coconut source)
            x = _coconut_match_set_name_x  #241 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #241 (line in Coconut source)
            raise TypeError(f"sinkPart_'s process gave {x!r}, but it can't give anything")  #242 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #243 (line in Coconut source)
        return stopped  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkPart_)  #227 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #247 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def scan(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_A_9], x: _coconut_typevar_A_9) -> MachineT[Is[_coconut_typevar_B_6], _coconut_typevar_A_9]:  #247 (line in Coconut source)
    """
    scan :: Category k => (a -> b -> a) -> a -> Machine (k b) a
    -- x, and what it has become after each input
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(Yield)(x, _asking(lambda y: scan(func, func(x, y))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #247 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #255 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def scan1(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_A_10], _coconut_typevar_A_10]) -> MachineT[Is[_coconut_typevar_A_10], _coconut_typevar_A_10]:  #255 (line in Coconut source)
    """
    scan1 :: Category k => (a -> a -> a) -> Machine (k a) a
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(_coconut_builtin_partial(scan, func))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan1)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def scanMap(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[Is[T.Any], T.Any]:  #262 (line in Coconut source)
    """
    scanMap :: (Category k, Monoid b) => (a -> b) -> Machine (k a) b
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(scan)(lambda x, y: (mappend)(x, func(y)), mempty)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanMap)  #262 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_7], _coconut_typevar_A_11], x: _coconut_typevar_A_11) -> MachineT[Is[_coconut_typevar_B_7], _coconut_typevar_A_11]:  #269 (line in Coconut source)
    """
    fold :: Category k => (a -> b -> a) -> a -> Machine (k b) a
    -- gives one thing, once there aren't any more inputs
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(_asking)((lambda y: fold(func, func(x, y))), Later(lambda: Yield(x, stopped)))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #269 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def fold1(func: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], _coconut_typevar_A_12]) -> MachineT[Is[_coconut_typevar_A_12], _coconut_typevar_A_12]:  #277 (line in Coconut source)
    """
    fold1 :: Category k => (a -> a -> a) -> Machine (k a) a
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(_coconut_partial(fold, func))  #281 (line in Coconut source)


#: final :: Category k => Machine (k a) a
#: -- the last input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1)  #277 (line in Coconut source)


final: MachineT[Is[T.Any], T.Any] = fold1(lambda _, x: x)  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def finalOr(x: _coconut_typevar_A_13) -> MachineT[Is[_coconut_typevar_A_13], _coconut_typevar_A_13]:  #289 (line in Coconut source)
    """
    finalOr :: Category k => a -> Machine (k a) a
    -- the last input, or x if there wasn't one
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(fold)((lambda _, y: y), x)  #294 (line in Coconut source)


#: largest :: (Category k, Ord a) => Machine (k a) a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalOr)  #289 (line in Coconut source)


largest: MachineT[Is[T.Any], T.Any] = fold1(max)  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)
#: smallest :: (Category k, Ord a) => Machine (k a) a
smallest: MachineT[Is[T.Any], T.Any] = fold1(min)  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_14) -> MachineT[Is[_coconut_typevar_A_14], _coconut_typevar_A_14]:  #303 (line in Coconut source)
    """
    intersperse :: Category k => a -> Machine (k a) a
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(x, _separated(sep)))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _separated(sep: T.Any) -> _P:  #310 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda x: Yield(sep, Yield(x, Later(lambda: _separated(sep)))))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #310 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def reading(tp: T.Type[_coconut_typevar_A_15]) -> MachineT[Is[str], _coconut_typevar_A_15]:  #313 (line in Coconut source)
    """
    reading :: (Category k, Read a) => Machine (k String) a
    -- reads each input as a tp, and stops at one that isn't
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_asking)(lambda s: maybe(stopped, lambda x: Yield(x, Later(lambda: reading(tp))), readMaybe(s, tp)))  #318 (line in Coconut source)


#: showing :: (Category k, Show a) => Machine (k a) String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reading)  #313 (line in Coconut source)


showing: MachineT[Is[T.Any], str] = mapping(show)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def strippingPrefix(prefix: _P, m: _P) -> _P:  #325 (line in Coconut source)
    """
    strippingPrefix :: (Eq b, Monad m) => MachineT m (k a) b -> MachineT m (k a) b -> MachineT m (k a) b
    -- what a machine gives after the outputs of the first one, or nothing if it
    --  doesn't start with them
    """  #330 (line in Coconut source)
    _coconut_case_match_to_5 = force(prefix)  #331 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #332 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #332 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #332 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #332 (line in Coconut source)
        x = _coconut_sentinel  #332 (line in Coconut source)
        rest = _coconut_sentinel  #332 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Yield):  #332 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_5, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #332 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #332 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_17[1]  #332 (line in Coconut source)
            _coconut_case_match_check_5 = True  #332 (line in Coconut source)
    if _coconut_case_match_check_5:  #332 (line in Coconut source)
        x = _coconut_match_set_name_x  #332 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #332 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #332 (line in Coconut source)
        return _coconut_tail_call_of(_verify)(x, rest, m)  #333 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #334 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #334 (line in Coconut source)
            func = _coconut_sentinel  #334 (line in Coconut source)
            request = _coconut_sentinel  #334 (line in Coconut source)
            otherwise = _coconut_sentinel  #334 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Await):  #334 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_5, Await, 'Await', 3)  # type: _coconut_matched_fields  #334 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #334 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18[0]  #334 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_18[1]  #334 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_18[2]  #334 (line in Coconut source)
                _coconut_case_match_check_5 = True  #334 (line in Coconut source)
        if _coconut_case_match_check_5:  #334 (line in Coconut source)
            func = _coconut_match_set_name_func  #334 (line in Coconut source)
            request = _coconut_match_set_name_request  #334 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #334 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #334 (line in Coconut source)
            return _coconut_tail_call_of(Await)(lambda x: strippingPrefix(func(x), m), request, Later(lambda: strippingPrefix(otherwise, m)))  #335 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #336 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #336 (line in Coconut source)
            action = _coconut_sentinel  #336 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Acting):  #336 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_5, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #336 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_19[0]  #336 (line in Coconut source)
                _coconut_case_match_check_5 = True  #336 (line in Coconut source)
        if _coconut_case_match_check_5:  #336 (line in Coconut source)
            action = _coconut_match_set_name_action  #336 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #336 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(strippingPrefix, {1: m}, 2, ()))  #337 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #338 (line in Coconut source)
        return m  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strippingPrefix)  #325 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _verify(x: T.Any, rest: _P, m: _P) -> _P:  #342 (line in Coconut source)
    _coconut_case_match_to_6 = force(m)  #343 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #344 (line in Coconut source)
    if TYPE_CHECKING:  #344 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #344 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #344 (line in Coconut source)
        _coconut_match_set_name_m_rest = _coconut_sentinel  #344 (line in Coconut source)
        y = _coconut_sentinel  #344 (line in Coconut source)
        m_rest = _coconut_sentinel  #344 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Yield):  #344 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_6, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #344 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_20[0]  #344 (line in Coconut source)
            _coconut_match_set_name_m_rest = _coconut_match_temp_20[1]  #344 (line in Coconut source)
            _coconut_case_match_check_6 = True  #344 (line in Coconut source)
    if _coconut_case_match_check_6:  #344 (line in Coconut source)
        y = _coconut_match_set_name_y  #344 (line in Coconut source)
        m_rest = _coconut_match_set_name_m_rest  #344 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #344 (line in Coconut source)
        if x == y:  #345 (line in Coconut source)
            return _coconut_tail_call_of(strippingPrefix)(rest, m_rest)  #345 (line in Coconut source)
        return stopped  #345 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #346 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #346 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #346 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #346 (line in Coconut source)
            func = _coconut_sentinel  #346 (line in Coconut source)
            request = _coconut_sentinel  #346 (line in Coconut source)
            otherwise = _coconut_sentinel  #346 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Await):  #346 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_6, Await, 'Await', 3)  # type: _coconut_matched_fields  #346 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #346 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21[0]  #346 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_21[1]  #346 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_21[2]  #346 (line in Coconut source)
                _coconut_case_match_check_6 = True  #346 (line in Coconut source)
        if _coconut_case_match_check_6:  #346 (line in Coconut source)
            func = _coconut_match_set_name_func  #346 (line in Coconut source)
            request = _coconut_match_set_name_request  #346 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #346 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #346 (line in Coconut source)
            return _coconut_tail_call_of(Await)(lambda y: _verify(x, rest, func(y)), request, Later(lambda: _verify(x, rest, otherwise)))  #347 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #348 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #348 (line in Coconut source)
            action = _coconut_sentinel  #348 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Acting):  #348 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_6, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #348 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_22[0]  #348 (line in Coconut source)
                _coconut_case_match_check_6 = True  #348 (line in Coconut source)
        if _coconut_case_match_check_6:  #348 (line in Coconut source)
            action = _coconut_match_set_name_action  #348 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #348 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_verify, x, rest))  #349 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #350 (line in Coconut source)
        return stopped  #351 (line in Coconut source)


# Other things that are processes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verify)  #342 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def auto(x: T.Any) -> MachineT[Is[T.Any], T.Any]:  #357 (line in Coconut source)
        """
    class Automaton k where
        auto :: k a b -> Process a b
    -- the process that's like a function, a Mealy, or a Moore. For a type of your
    --  own, define an __auto__ method.
    """  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MachineT[Is[T.Any], T.Any]'})  #363 (line in Coconut source)
    def auto(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """
    class Automaton k where
        auto :: k a b -> Process a b
    -- the process that's like a function, a Mealy, or a Moore. For a type of your
    --  own, define an __auto__ method.
    """  #357 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_1:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #365 (line in Coconut source)
                x = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #365 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_1 = True  #365 (line in Coconut source)
            if _coconut_match_check_1:  #365 (line in Coconut source)
                x = _coconut_match_set_name_x  #365 (line in Coconut source)
                if (defines)(x, "__auto__"):  #365 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__auto__"))()  #365 (line in Coconut source)
                else:  #365 (line in Coconut source)
                    _coconut_match_check_1 = False  #365 (line in Coconut source)

        if not _coconut_match_check_1:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Is):  #366 (line in Coconut source)
                    if not _coconut_match_kwargs:  #366 (line in Coconut source)
                        _coconut_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_match_check_1:  #366 (line in Coconut source)

                return echo  #366 (line in Coconut source)

        if not _coconut_match_check_1:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #367 (line in Coconut source)
                func = _coconut_sentinel  #367 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #367 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_24  #367 (line in Coconut source)
                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                    _coconut_match_check_1 = True  #367 (line in Coconut source)
            if _coconut_match_check_1:  #367 (line in Coconut source)
                func = _coconut_match_set_name_func  #367 (line in Coconut source)
                if callable(func):  #367 (line in Coconut source)

                    return _coconut_tail_call_of(mapping)(func)  #367 (line in Coconut source)
                else:  #367 (line in Coconut source)
                    _coconut_match_check_1 = False  #367 (line in Coconut source)

        if not _coconut_match_check_1:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #368 (line in Coconut source)
                x = _coconut_sentinel  #368 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #368 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_1 = True  #368 (line in Coconut source)
            if _coconut_match_check_1:  #368 (line in Coconut source)
                x = _coconut_match_set_name_x  #368 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Automaton", x)  #368 (line in Coconut source)



        if _coconut_match_check_1 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def auto:', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




if TYPE_CHECKING:  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    def autoT(x: T.Any) -> MachineT[Is[T.Any], T.Any]:  #371 (line in Coconut source)
        """
    class AutomatonM x where
        autoT :: Monad m => x m a b -> ProcessT m a b
    -- the process that's like a Kleisli, a MealyT, or a MooreT. For a type of
    --  your own, define an __autoT__ method.
    """  #371 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #371 (line in Coconut source)
else:  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MachineT[Is[T.Any], T.Any]'})  #377 (line in Coconut source)
    def autoT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
        """
    class AutomatonM x where
        autoT :: Monad m => x m a b -> ProcessT m a b
    -- the process that's like a Kleisli, a MealyT, or a MooreT. For a type of
    --  your own, define an __autoT__ method.
    """  #371 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #371 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #371 (line in Coconut source)

        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #371 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #371 (line in Coconut source)
        if not _coconut_match_check_2:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #379 (line in Coconut source)
                x = _coconut_sentinel  #379 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #379 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #379 (line in Coconut source)
                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                    _coconut_match_check_2 = True  #379 (line in Coconut source)
            if _coconut_match_check_2:  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  #379 (line in Coconut source)
                if (defines)(x, "__autoT__"):  #379 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__autoT__"))()  #379 (line in Coconut source)
                else:  #379 (line in Coconut source)
                    _coconut_match_check_2 = False  #379 (line in Coconut source)

        if not _coconut_match_check_2:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #380 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #380 (line in Coconut source)
                func = _coconut_sentinel  #380 (line in Coconut source)
            if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Kleisli):  #380 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Kleisli, 'Kleisli', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_28[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_2 = True  #380 (line in Coconut source)
            if _coconut_match_check_2:  #380 (line in Coconut source)
                func = _coconut_match_set_name_func  #380 (line in Coconut source)

                return _coconut_tail_call_of(autoM)(func)  #380 (line in Coconut source)

        if not _coconut_match_check_2:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
            if TYPE_CHECKING:  #381 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #381 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #381 (line in Coconut source)
                x = _coconut_sentinel  #381 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #381 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_2 = True  #381 (line in Coconut source)
            if _coconut_match_check_2:  #381 (line in Coconut source)
                x = _coconut_match_set_name_x  #381 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("AutomatonM", x)  #381 (line in Coconut source)



        if _coconut_match_check_2 is False:  #371 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def autoT:', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)




__all__ = ["_coconut_op_U7e_U3e", "_coconut_op_U3c_U7e",  #384 (line in Coconut source)
    "feedTo",  #387 (line in Coconut source)
    "feedFrom",  #388 (line in Coconut source)
    "supply",  #389 (line in Coconut source)
    "process",  #390 (line in Coconut source)
    "echo",  #391 (line in Coconut source)
    "mapping",  #392 (line in Coconut source)
    "autoM",  #393 (line in Coconut source)
    "traversing",  #394 (line in Coconut source)
    "sequencing",  #395 (line in Coconut source)
    "filtered",  #396 (line in Coconut source)
    "taking",  #397 (line in Coconut source)
    "dropping",  #398 (line in Coconut source)
    "takingWhile",  #399 (line in Coconut source)
    "droppingWhile",  #400 (line in Coconut source)
    "takingJusts",  #401 (line in Coconut source)
    "buffered",  #402 (line in Coconut source)
    "prepended",  #403 (line in Coconut source)
    "asParts",  #404 (line in Coconut source)
    "flattened",  #405 (line in Coconut source)
    "sinkPart_",  #406 (line in Coconut source)
    "scan",  #407 (line in Coconut source)
    "scan1",  #408 (line in Coconut source)
    "scanMap",  #409 (line in Coconut source)
    "fold",  #410 (line in Coconut source)
    "fold1",  #411 (line in Coconut source)
    "final",  #412 (line in Coconut source)
    "finalOr",  #413 (line in Coconut source)
    "largest",  #414 (line in Coconut source)
    "smallest",  #415 (line in Coconut source)
    "intersperse",  #416 (line in Coconut source)
    "reading",  #417 (line in Coconut source)
    "showing",  #418 (line in Coconut source)
    "strippingPrefix",  #419 (line in Coconut source)
    "auto",  #420 (line in Coconut source)
    "autoT",  #421 (line in Coconut source)
    "Process",  #422 (line in Coconut source)
    "ProcessT"]  #423 (line in Coconut source)
