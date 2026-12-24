#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc7194b0

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Data/Machine/Lift.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Lift: taking a monad transformer out from under a machine.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import catchE  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #11 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #11 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #11 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #11 (line in Coconut source)
from prelude.Data.Machine.Type import fitM  #11 (line in Coconut source)

if TYPE_CHECKING:  #13 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #13 (line in Coconut source)



@_coconut_tco  #16 (line in Coconut source)
def execStateM(state: T.Any, m: _M) -> _M:  #16 (line in Coconut source)
    """
    execStateM :: Monad m => s -> MachineT (StateT s m) k o -> MachineT m k o
    -- runs a machine that has a state, from this one
    """  #20 (line in Coconut source)
    _coconut_case_match_to_0 = m  #21 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #22 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #22 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #22 (line in Coconut source)
        x = _coconut_sentinel  #22 (line in Coconut source)
        rest = _coconut_sentinel  #22 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #22 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #22 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #22 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #22 (line in Coconut source)
            _coconut_case_match_check_0 = True  #22 (line in Coconut source)
    if _coconut_case_match_check_0:  #22 (line in Coconut source)
        x = _coconut_match_set_name_x  #22 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #22 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #22 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: execStateM(state, rest)))  #23 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #24 (line in Coconut source)
        if TYPE_CHECKING:  #24 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #24 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #24 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #24 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #24 (line in Coconut source)
            func = _coconut_sentinel  #24 (line in Coconut source)
            request = _coconut_sentinel  #24 (line in Coconut source)
            otherwise = _coconut_sentinel  #24 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Await):  #24 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #24 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #24 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1[0]  #24 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_1[1]  #24 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_1[2]  #24 (line in Coconut source)
                _coconut_case_match_check_0 = True  #24 (line in Coconut source)
        if _coconut_case_match_check_0:  #24 (line in Coconut source)
            func = _coconut_match_set_name_func  #24 (line in Coconut source)
            request = _coconut_match_set_name_request  #24 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #24 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #24 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #25 (line in Coconut source)
                lambda x: execStateM(state, func(x)),  #26 (line in Coconut source)
                request,  #27 (line in Coconut source)
                Later(lambda: execStateM(state, otherwise)))  #28 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #30 (line in Coconut source)
        if TYPE_CHECKING:  #30 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #30 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #30 (line in Coconut source)
            get = _coconut_sentinel  #30 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Later):  #30 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Later, 'Later', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #30 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_2[0]  #30 (line in Coconut source)
                _coconut_case_match_check_0 = True  #30 (line in Coconut source)
        if _coconut_case_match_check_0:  #30 (line in Coconut source)
            get = _coconut_match_set_name_get  #30 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #30 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: execStateM(state, get()))  #31 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #32 (line in Coconut source)
            action = _coconut_sentinel  #32 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #32 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #32 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_3[0]  #32 (line in Coconut source)
                _coconut_case_match_check_0 = True  #32 (line in Coconut source)
        if _coconut_case_match_check_0:  #32 (line in Coconut source)
            action = _coconut_match_set_name_action  #32 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(execStateM(after, inner)) for [inner, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #33 (line in Coconut source)
            else:  #33 (line in Coconut source)
                @_coconut_tco  #33 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #33 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
                    _coconut_match_check_0 = False  #33 (line in Coconut source)
                    if TYPE_CHECKING:  #33 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #33 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_sentinel  #33 (line in Coconut source)
                        inner = _coconut_sentinel  #33 (line in Coconut source)
                        after = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #33 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #33 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_4[0]  #33 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_4[1]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                    if _coconut_match_check_0:  #33 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #33 (line in Coconut source)
                        after = _coconut_match_set_name_after  #33 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #33 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return acting(runStateT(action, state), (def ((inner, after)) => execStateM(after, inner)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #33 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #33 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return acting(runStateT(action, state), (def ((inner, after)) => execStateM(after, inner)))', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)
                    return _coconut_tail_call_of(execStateM)(after, inner)  #33 (line in Coconut source)

            return _coconut_tail_call_of(acting)(runStateT(action, state), (((lambda _coconut_lambda_arg_0: ([(execStateM(after, inner)) for [inner, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            try: assert not _coconut.isinstance(m, (_coconut.unhandled_data_type(Yield, 2)[0] or Yield, _coconut.unhandled_data_type(Await, 3)[0] or Await, _coconut.unhandled_data_type(Later, 1)[0] or Later, _coconut.unhandled_data_type(Acting, 1)[0] or Acting))  #34 (line in Coconut source)
            finally: pass  #34 (line in Coconut source)
        return m  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateM)  #16 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def catchExcept(m: _M, handler: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #38 (line in Coconut source)
    """
    catchExcept :: Monad m => MachineT (ExceptT e m) k o -> (e -> MachineT (ExceptT e m) k o) -> MachineT (ExceptT e m) k o
    -- goes on with another machine if one throws an error, which can also be
    --  caught if that one does
    """  #43 (line in Coconut source)
    _coconut_case_match_to_1 = m  #44 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #45 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #45 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #45 (line in Coconut source)
        x = _coconut_sentinel  #45 (line in Coconut source)
        rest = _coconut_sentinel  #45 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #45 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #45 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #45 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #45 (line in Coconut source)
            _coconut_case_match_check_1 = True  #45 (line in Coconut source)
    if _coconut_case_match_check_1:  #45 (line in Coconut source)
        x = _coconut_match_set_name_x  #45 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #45 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: catchExcept(rest, handler)))  #46 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #47 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #47 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #47 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #47 (line in Coconut source)
            func = _coconut_sentinel  #47 (line in Coconut source)
            request = _coconut_sentinel  #47 (line in Coconut source)
            otherwise = _coconut_sentinel  #47 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Await):  #47 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #47 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #47 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6[0]  #47 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_6[1]  #47 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_6[2]  #47 (line in Coconut source)
                _coconut_case_match_check_1 = True  #47 (line in Coconut source)
        if _coconut_case_match_check_1:  #47 (line in Coconut source)
            func = _coconut_match_set_name_func  #47 (line in Coconut source)
            request = _coconut_match_set_name_request  #47 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #47 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #47 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #48 (line in Coconut source)
                lambda x: catchExcept(func(x), handler),  #49 (line in Coconut source)
                request,  #50 (line in Coconut source)
                Later(lambda: catchExcept(otherwise, handler)))  #51 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #53 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #53 (line in Coconut source)
            get = _coconut_sentinel  #53 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Later):  #53 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Later, 'Later', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #53 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_7[0]  #53 (line in Coconut source)
                _coconut_case_match_check_1 = True  #53 (line in Coconut source)
        if _coconut_case_match_check_1:  #53 (line in Coconut source)
            get = _coconut_match_set_name_get  #53 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #53 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: catchExcept(get(), handler))  #54 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #55 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #55 (line in Coconut source)
            action = _coconut_sentinel  #55 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #55 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #55 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_8[0]  #55 (line in Coconut source)
                _coconut_case_match_check_1 = True  #55 (line in Coconut source)
        if _coconut_case_match_check_1:  #55 (line in Coconut source)
            action = _coconut_match_set_name_action  #55 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #55 (line in Coconut source)
            return _coconut_tail_call_of(acting)(catchE(action, _coconut_base_compose(handler, (pure, 0, False))), _coconut_complex_partial(catchExcept, {1: handler}, 2, ()))  #56 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            try: assert not _coconut.isinstance(m, (_coconut.unhandled_data_type(Yield, 2)[0] or Yield, _coconut.unhandled_data_type(Await, 3)[0] or Await, _coconut.unhandled_data_type(Later, 1)[0] or Later, _coconut.unhandled_data_type(Acting, 1)[0] or Acting))  #57 (line in Coconut source)
            finally: pass  #57 (line in Coconut source)
        return m  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchExcept)  #38 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def runReaderM(env: T.Any, m: _M) -> _M:  #61 (line in Coconut source)
    """
    runReaderM :: Monad m => e -> MachineT (ReaderT e m) k o -> MachineT m k o
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(fitM)(_coconut_complex_partial(runReaderT, {1: env}, 2, ()), m)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderM)  #61 (line in Coconut source)


__all__ = [  #68 (line in Coconut source)
    "execStateM",  #69 (line in Coconut source)
    "catchExcept",  #70 (line in Coconut source)
    "runReaderM"]  #71 (line in Coconut source)
