#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52aa528b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/Socket/Syscall.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Socket.Syscall (the network package): making sockets, connecting
them, and closing them. Whatever waits can be interrupted, or, if its name ends
in With, given up on by an STM action.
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



import errno as _errno  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import socket as _socket  #9 (line in Coconut source)
import time as _time  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.http1 import _is_ready  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #17 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #17 (line in Coconut source)
from prelude.Network.Socket.Info import AddrInfo  #18 (line in Coconut source)
from prelude.Network.Socket.Types import Family  #19 (line in Coconut source)
from prelude.Network.Socket.Types import PortNumber  #19 (line in Coconut source)
from prelude.Network.Socket.Types import ProtocolNumber  #19 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #19 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet  #19 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet6  #19 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrUnix  #19 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #19 (line in Coconut source)
from prelude.Network.Socket.Types import SocketType  #19 (line in Coconut source)
from prelude.Network.Socket.Types import _closed  #19 (line in Coconut source)
from prelude.Network.Socket.Types import _from_python  #19 (line in Coconut source)
from prelude.Network.Socket.Types import _to_python  #19 (line in Coconut source)
from prelude.System.IO import IOMode  #33 (line in Coconut source)


# Waiting:


def _ready(s: Socket, writing: bool, seconds: float) -> bool:  #39 (line in Coconut source)
    if s.sock.fileno() < 0:  #40 (line in Coconut source)
        raise _closed()  #41 (line in Coconut source)
    try:  #42 (line in Coconut source)
        return _is_ready(s.sock, writing, seconds)  #43 (line in Coconut source)
    except ValueError:  #44 (line in Coconut source)
        # (it was closed since)
        raise _closed() from None  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ready)  #39 (line in Coconut source)


def _wait(s: Socket, writing: bool) -> None:  #49 (line in Coconut source)
    """Wait until something can be received or sent, or there's an error to be told of; interruptible."""  #50 (line in Coconut source)
    _interruptible_point()  #51 (line in Coconut source)
    while not _ready(s, writing, 0.05):  #52 (line in Coconut source)
        _interruptible_point()  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #49 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)

def _once_ready(s: Socket, writing: bool, operation: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #56 (line in Coconut source)
    """What the operation gives, once it doesn't have to wait."""  #57 (line in Coconut source)
    while True:  #58 (line in Coconut source)
        if s.sock.fileno() < 0:  #59 (line in Coconut source)
            raise _closed()  #60 (line in Coconut source)
        try:  #61 (line in Coconut source)
            return operation()  #62 (line in Coconut source)
        except (BlockingIOError, InterruptedError):  #63 (line in Coconut source)
            _wait(s, writing)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once_ready)  #56 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def _given_up(giveUp: STM[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #67 (line in Coconut source)
    """What the transaction gives, unless it retries."""  #68 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(orElse(giveUp.__fmap__(Just), STM.__pure__(nothing))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given_up)  #67 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _ready_with(s: Socket, writing: bool, giveUp: STM[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #72 (line in Coconut source)
    """Nothing once it's ready, or what giveUp gives if that's sooner."""  #73 (line in Coconut source)
    while True:  #72 (line in Coconut source)
        _coconut_case_match_to_0 = _given_up(giveUp)  #73 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #75 (line in Coconut source)
            x = _coconut.unmatched  #75 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #75 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #75 (line in Coconut source)
                _coconut_case_match_check_0 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_0:  #75 (line in Coconut source)
            x = _coconut_match_set_name_x  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            return _coconut_tail_call_of(Just)(x)  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #77 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #77 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
                if _ready(s, writing, 0.05):  #78 (line in Coconut source)
                    return nothing  #79 (line in Coconut source)
                _interruptible_point()  #80 (line in Coconut source)
                try:  #81 (line in Coconut source)
                    _coconut_tre_check_0 = _ready_with is _coconut_recursive_func_0  #81 (line in Coconut source)
                except _coconut.NameError:  #81 (line in Coconut source)
                    _coconut_tre_check_0 = False  #81 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #81 (line in Coconut source)
                    continue  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    return _coconut_tail_call_of(_ready_with)(s, writing, giveUp)  #81 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #74 (line in Coconut source)
                    _coconut.match_already_handled()  #74 (line in Coconut source)
                else:  #74 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #74 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #74 (line in Coconut source)
        return None  #72 (line in Coconut source)
_coconut_recursive_func_0 = _ready_with  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ready_with)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def _once_ready_with(  #84 (line in Coconut source)
    s: Socket,  #85 (line in Coconut source)
    writing: bool,  #86 (line in Coconut source)
    giveUp: STM[_coconut_typevar_A_3],  #87 (line in Coconut source)
    operation: _coconut.typing.Callable[[], _coconut_typevar_B_0]  #88 (line in Coconut source)
    ) -> Either[_coconut_typevar_A_3, _coconut_typevar_B_0]:  #89 (line in Coconut source)
    while True:  #84 (line in Coconut source)
        _coconut_case_match_to_1 = _ready_with(s, writing, giveUp)  #90 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #91 (line in Coconut source)
            x = _coconut.unmatched  #91 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #91 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #91 (line in Coconut source)
                _coconut_case_match_check_1 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_1:  #91 (line in Coconut source)
            x = _coconut_match_set_name_x  #91 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #91 (line in Coconut source)
            return _coconut_tail_call_of(Left)(x)  #92 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #93 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #93 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #93 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #93 (line in Coconut source)
                pass  #94 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #90 (line in Coconut source)
                    _coconut.match_already_handled()  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #90 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #90 (line in Coconut source)

        try:  #95 (line in Coconut source)
            return Right(operation())  #96 (line in Coconut source)
        except (BlockingIOError, InterruptedError):  #97 (line in Coconut source)
            # (something else took what there was)
            pass  #99 (line in Coconut source)
        try:  #100 (line in Coconut source)
            _coconut_tre_check_0 = _once_ready_with is _coconut_recursive_func_1  #100 (line in Coconut source)
        except _coconut.NameError:  #100 (line in Coconut source)
            _coconut_tre_check_0 = False  #100 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #100 (line in Coconut source)
            continue  #100 (line in Coconut source)
        else:  #100 (line in Coconut source)
            return _coconut_tail_call_of(_once_ready_with)(s, writing, giveUp, operation)  #100 (line in Coconut source)
        return None  #84 (line in Coconut source)


_coconut_recursive_func_1 = _once_ready_with  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once_ready_with)  #84 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def withReadable(s: Socket, giveUp: STM[_coconut_typevar_A_4], action: IO[_coconut_typevar_B_1]) -> IO[Either[_coconut_typevar_A_4, _coconut_typevar_B_1]]:  #103 (line in Coconut source)
    """
    withReadable :: Socket -> STM a -> IO b -> IO (Either a b)
    -- the action's result, once the socket has something to receive, or what
    --  giveUp gives, if it stops retrying first. giveUp is run again and
    --  again, so it should only read
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_or_else)(action, _ready_with(s, False, giveUp)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withReadable)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def withWritable(s: Socket, giveUp: STM[_coconut_typevar_A_5], action: IO[_coconut_typevar_B_2]) -> IO[Either[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #113 (line in Coconut source)
    """
    withWritable :: Socket -> STM a -> IO b -> IO (Either a b)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_or_else)(action, _ready_with(s, True, giveUp)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withWritable)  #113 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #120 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _or_else(action: IO[_coconut_typevar_B_3], gave: Maybe[_coconut_typevar_A_6]) -> Either[_coconut_typevar_A_6, _coconut_typevar_B_3]:  #120 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #120 (line in Coconut source)
            if _coconut.isinstance(gave, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(gave, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #120 (line in Coconut source)
                pass  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(gave)  #120 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut.isinstance(gave, Just):  #122 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(gave))[0]  #122 (line in Coconut source)
            return Left(x)  #122 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(gave, _coconut_case_instance_0):  #123 (line in Coconut source)
            return Right(unIO(action))  #123 (line in Coconut source)


        # Making them:


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('2 action, gave')  #120 (line in Coconut source)
    def _or_else(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if _coconut_match_args_len == 2:  #122 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #122 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #122 (line in Coconut source)
                        _coconut_match_check_0 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("action" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #123 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #123 (line in Coconut source)
                        _coconut_match_check_0 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                action = _coconut_match_set_name_action  #123 (line in Coconut source)

                return _coconut_tail_call_of(Right)(unIO(action))  #123 (line in Coconut source)






        if not _coconut_match_check_0:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_else[A, B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #120 (line in Coconut source)




@_coconut_tco  #129 (line in Coconut source)
def socket(family: Family, kind: SocketType, protocol: ProtocolNumber) -> IO[Socket]:  #129 (line in Coconut source)
    """
    socket :: Family -> SocketType -> ProtocolNumber -> IO Socket
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Socket(_socket.socket(family.number, kind.number, protocol)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socket)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def openSocket(info: AddrInfo) -> IO[Socket]:  #136 (line in Coconut source)
    """
    openSocket :: AddrInfo -> IO Socket
    -- one of the kind that an address needs
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(socket)(info.addrFamily, info.addrSocketType, info.addrProtocol)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openSocket)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def socketPair(  #144 (line in Coconut source)
    family: Family,  #145 (line in Coconut source)
    kind: SocketType,  #146 (line in Coconut source)
    protocol: ProtocolNumber  #147 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Socket, Socket])]:  #148 (line in Coconut source)
    """
    socketPair :: Family -> SocketType -> ProtocolNumber -> IO (Socket, Socket)
    -- two that are connected to each other; the family is usually AF_UNIX
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #153 (line in Coconut source)
        lambda: _coconut_star_pipe(_socket.socketpair(family.number, kind.number, protocol),  #154 (line in Coconut source)
            (lambda a, b: (Socket(a), Socket(b)))))  #155 (line in Coconut source)


# Servers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketPair)  #144 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def bind(s: Socket, address: SockAddr) -> IO[Unit]:  #163 (line in Coconut source)
    """
    bind :: Socket -> SockAddr -> IO ()
    -- gives the socket an address. A SockAddrUnix's file is replaced if
    --  nothing uses it any more
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _bind(s, address))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  #163 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    def _bind(s: Socket, address: SockAddr) -> Unit:  #172 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, SockAddrUnix, 'SockAddrUnix', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrUnix):  #174 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrUnix)(address))[0]  #174 (line in Coconut source)
            _coconut_case_address_0 = address  #174 (line in Coconut source)
            try:  #175 (line in Coconut source)
                s.sock.bind(_to_python(_coconut_case_address_0))  #176 (line in Coconut source)
            except OSError as err:  #177 (line in Coconut source)
                if err.errno != _errno.EADDRINUSE or _answers(s, path):  #178 (line in Coconut source)
                    raise  #179 (line in Coconut source)
                _os.remove(path)  #180 (line in Coconut source)
                s.sock.bind(_to_python(_coconut_case_address_0))  #181 (line in Coconut source)
            return ()  #182 (line in Coconut source)
        return s.sock.bind(_to_python(address)) or ()  #183 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_match_params('0 s, address', {"s": 'Socket', "address": 'SockAddr', "return": 'Unit'})  #172 (line in Coconut source)
    def _bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("address" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #174 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("address")  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SockAddrUnix if TYPE_CHECKING or _coconut_type(SockAddrUnix) is _coconut_type else _coconut_checkable(SockAddrUnix)):  #174 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_8  #174 (line in Coconut source)
                    _coconut_match_set_name_address = _coconut_match_temp_9  #174 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, SockAddrUnix, 'SockAddrUnix', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #174 (line in Coconut source)
                        _coconut_match_check_1 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, SockAddrUnix, 'SockAddrUnix', 1, ())  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                s = _coconut_match_set_name_s  #174 (line in Coconut source)
                address = _coconut_match_set_name_address  #174 (line in Coconut source)
                path = _coconut_match_set_name_path  #174 (line in Coconut source)

                try:  #175 (line in Coconut source)
                    s.sock.bind(_to_python(address))  #176 (line in Coconut source)
                except OSError as err:  #177 (line in Coconut source)
                    if err.errno != _errno.EADDRINUSE or _answers(s, path):  #178 (line in Coconut source)
                        raise  #179 (line in Coconut source)
                    _os.remove(path)  #180 (line in Coconut source)
                    s.sock.bind(_to_python(address))  #181 (line in Coconut source)
                return ()  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("address" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #183 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("address")  #183 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_11  #183 (line in Coconut source)
                _coconut_match_set_name_address = _coconut_match_temp_12  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                s = _coconut_match_set_name_s  #183 (line in Coconut source)
                address = _coconut_match_set_name_address  #183 (line in Coconut source)

                return s.sock.bind(_to_python(address)) or ()  #183 (line in Coconut source)



        if not _coconut_match_check_1:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #172 (line in Coconut source)




def _answers(s: Socket, path: str) -> bool:  #186 (line in Coconut source)
    """Whether something still has a Unix socket's path."""  #187 (line in Coconut source)
    with _socket.socket(s.sock.family, s.sock.type) as other:  #188 (line in Coconut source)
        # (which can't be anything but refused at once, or a socket that's still there)
        return other.connect_ex(path) not in (_errno.ECONNREFUSED, _errno.ENOENT)  #190 (line in Coconut source)


#: maxListenQueue :: Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answers)  #186 (line in Coconut source)


maxListenQueue: int = _socket.SOMAXCONN  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def listen(s: Socket, waiting: int) -> IO[Unit]:  #197 (line in Coconut source)
    """
    listen :: Socket -> Int -> IO ()
    -- starts taking connections, of which that many can wait to be accepted
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.listen(waiting) or ())  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #197 (line in Coconut source)


def _accepted(s: Socket) -> (_coconut.typing.Tuple[Socket, SockAddr]):  #205 (line in Coconut source)
    # (without the errors for connections that ended while they waited, which are the next one's)
    sock, address = s.sock.accept()  #207 (line in Coconut source)
    return (Socket(sock), _from_python(address))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepted)  #205 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def accept(s: Socket) -> IO[(_coconut.typing.Tuple[Socket, SockAddr])]:  #211 (line in Coconut source)
    """
    accept :: Socket -> IO (Socket, SockAddr)
    -- the next connection, and who it's from
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, False, lambda: _accepted(s)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accept)  #211 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def acceptWith(s: Socket, giveUp: STM[_coconut_typevar_A_7]) -> IO[Either[_coconut_typevar_A_7, (_coconut.typing.Tuple[Socket, SockAddr])]]:  #219 (line in Coconut source)
    """
    acceptWith :: Socket -> STM a -> IO (Either a (Socket, SockAddr))
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready_with(s, False, giveUp, lambda: _accepted(s)))  #223 (line in Coconut source)


# Clients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptWith)  #219 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def connect(s: Socket, address: SockAddr) -> IO[Unit]:  #229 (line in Coconut source)
    """
    connect :: Socket -> SockAddr -> IO ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #233 (line in Coconut source)
        lambda: _wait(s, True) or _finish_connecting(s) if _is_connecting(  #234 (line in Coconut source)
            s, address  #235 (line in Coconut source)
        ) else ())  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #229 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def connectWith(s: Socket, address: SockAddr, giveUp: STM[_coconut_typevar_A_8]) -> IO[Either[_coconut_typevar_A_8, Unit]]:  #240 (line in Coconut source)
    """
    connectWith :: Socket -> SockAddr -> STM a -> IO (Either a ())
    -- (a socket that was given up on has to be closed)
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _connect_with(s, address, giveUp))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectWith)  #240 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def _connect_with(s: Socket, address: SockAddr, giveUp: STM[_coconut_typevar_A_9]) -> Either[_coconut_typevar_A_9, Unit]:  #248 (line in Coconut source)
    _coconut_case_match_to_2 = _given_up(giveUp)  #249 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #250 (line in Coconut source)
    if TYPE_CHECKING:  #250 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #250 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #250 (line in Coconut source)
        x = _coconut.unmatched  #250 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #250 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #250 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #250 (line in Coconut source)
            _coconut_case_match_check_2 = True  #250 (line in Coconut source)
    if _coconut_case_match_check_2:  #250 (line in Coconut source)
        x = _coconut_match_set_name_x  #250 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #250 (line in Coconut source)
        return _coconut_tail_call_of(Left)(x)  #251 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #252 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #252 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #252 (line in Coconut source)
                _coconut_case_match_check_2 = True  #252 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #252 (line in Coconut source)
            if _is_connecting(s, address):  #253 (line in Coconut source)
                return _coconut_tail_call_of(_once_ready_with)(s, True, giveUp, lambda: _finish_connecting(s))  #254 (line in Coconut source)
            return _coconut_tail_call_of(Right)(())  #255 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #249 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #249 (line in Coconut source)
                _coconut.match_already_handled()  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #249 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect_with)  #248 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _is_connecting(s: Socket, address: SockAddr) -> bool:  #258 (line in Coconut source)
    """Start connecting it: whether there's anything to wait for."""  #259 (line in Coconut source)
    while True:  #258 (line in Coconut source)
        code = s.sock.connect_ex(_to_python(address))  #260 (line in Coconut source)
        if code == _errno.EAGAIN and (isinstance)(address, SockAddrUnix):  #261 (line in Coconut source)
            # (too many are waiting there, and nothing says when there won't be)
            _interruptible_point()  #263 (line in Coconut source)
            _time.sleep(0.01)  #264 (line in Coconut source)
            try:  #265 (line in Coconut source)
                _coconut_tre_check_0 = _is_connecting is _coconut_recursive_func_2  #265 (line in Coconut source)
            except _coconut.NameError:  #265 (line in Coconut source)
                _coconut_tre_check_0 = False  #265 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #265 (line in Coconut source)
                continue  #265 (line in Coconut source)
            else:  #265 (line in Coconut source)
                return _coconut_tail_call_of(_is_connecting)(s, address)  #265 (line in Coconut source)

        if code in (_errno.EINPROGRESS, _errno.EWOULDBLOCK, _errno.EINTR):  #266 (line in Coconut source)
            return True  #267 (line in Coconut source)
        if code != 0:  #268 (line in Coconut source)
            raise OSError(code, _os.strerror(code))  #269 (line in Coconut source)
        return False  #270 (line in Coconut source)
        return None  #258 (line in Coconut source)


_coconut_recursive_func_2 = _is_connecting  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_connecting)  #258 (line in Coconut source)


def _finish_connecting(s: Socket) -> Unit:  #273 (line in Coconut source)
    code = s.sock.getsockopt(_socket.SOL_SOCKET, _socket.SO_ERROR)  #274 (line in Coconut source)
    if code != 0:  #275 (line in Coconut source)
        raise OSError(code, _os.strerror(code))  #276 (line in Coconut source)
    return ()  #277 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish_connecting)  #273 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def getSocketName(s: Socket) -> IO[SockAddr]:  #283 (line in Coconut source)
    """
    getSocketName :: Socket -> IO SockAddr
    -- its own address
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _from_python(s.sock.getsockname()))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSocketName)  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def getPeerName(s: Socket) -> IO[SockAddr]:  #291 (line in Coconut source)
    """
    getPeerName :: Socket -> IO SockAddr
    -- the address of the other side
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _from_python(s.sock.getpeername()))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPeerName)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def socketPort(s: Socket) -> IO[PortNumber]:  #299 (line in Coconut source)
    """
    socketPort :: Socket -> IO PortNumber
    -- its own port, which the system chose if it was bound to defaultPort
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(getSocketName(s).__fmap__)(_port_of)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketPort)  #299 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    def _port_of(address: SockAddr) -> PortNumber:  #307 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, SockAddrInet, 'SockAddrInet', 2)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SockAddrInet6, 'SockAddrInet6', 4)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #309 (line in Coconut source)
            _coconut_case_port_0 = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrInet)(address))[0]  #309 (line in Coconut source)
            return _coconut_case_port_0  #309 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #310 (line in Coconut source)
            _coconut_case_port_1 = _coconut.data_fields_tuple(_coconut.fields_of(SockAddrInet6)(address))[0]  #310 (line in Coconut source)
            return _coconut_case_port_1  #310 (line in Coconut source)
        raise OSError(_errno.EINVAL, f"Network.Socket.socketPort: {address} has no port")  #312 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_match_params('0 address', {"address": 'SockAddr', "return": 'PortNumber'})  #307 (line in Coconut source)
    def _port_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        if not _coconut_match_check_2:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SockAddrInet if TYPE_CHECKING or _coconut_type(SockAddrInet) is _coconut_type else _coconut_checkable(SockAddrInet)):  #309 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SockAddrInet, 'SockAddrInet', 2)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_16[0]  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_2 = True  #309 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #309 (line in Coconut source)
                        _coconut_match_check_2 = None  #309 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, SockAddrInet, 'SockAddrInet', 2, ())  #309 (line in Coconut source)
            if _coconut_match_check_2:  #309 (line in Coconut source)
                port = _coconut_match_set_name_port  #309 (line in Coconut source)

                return port  #309 (line in Coconut source)

        if not _coconut_match_check_2:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SockAddrInet6 if TYPE_CHECKING or _coconut_type(SockAddrInet6) is _coconut_type else _coconut_checkable(SockAddrInet6)):  #310 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, SockAddrInet6, 'SockAddrInet6', 4)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_18[0]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_2 = True  #310 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #310 (line in Coconut source)
                        _coconut_match_check_2 = None  #310 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, SockAddrInet6, 'SockAddrInet6', 4, ())  #310 (line in Coconut source)
            if _coconut_match_check_2:  #310 (line in Coconut source)
                port = _coconut_match_set_name_port  #310 (line in Coconut source)

                return port  #310 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("address" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("address")  #311 (line in Coconut source)
                _coconut_match_set_name_address = _coconut_match_temp_19  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                address = _coconut_match_set_name_address  #311 (line in Coconut source)

                raise OSError(_errno.EINVAL, f"Network.Socket.socketPort: {address} has no port")  #312 (line in Coconut source)



        if not _coconut_match_check_2:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _port_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #307 (line in Coconut source)




@_coconut_tco  #315 (line in Coconut source)
def socketPortSafe(s: Socket) -> IO[Maybe[PortNumber]]:  #315 (line in Coconut source)
    """
    socketPortSafe :: Socket -> IO (Maybe PortNumber)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(getSocketName(s).__fmap__)(  #319 (line in Coconut source)
        lambda address: nothing if (isinstance)(address, SockAddrUnix) else Just(  #320 (line in Coconut source)
            _port_of(address)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketPortSafe)  #315 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def getPeerCredential(s: Socket) -> IO[(_coconut.typing.Tuple[Maybe[int], Maybe[int], Maybe[int]])]:  #326 (line in Coconut source)
    """
    getPeerCredential :: Socket -> IO (Maybe CUInt, Maybe CUInt, Maybe CUInt)
    -- the process, user, and group on the other side of a Unix socket, if they're known
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _credential(s))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPeerCredential)  #326 (line in Coconut source)


def _credential(s: Socket) -> (_coconut.typing.Tuple[Maybe[int], Maybe[int], Maybe[int]]):  #334 (line in Coconut source)
    from struct import calcsize  #335 (line in Coconut source)
    from struct import unpack  #335 (line in Coconut source)

    option = getattr(_socket, "SO_PEERCRED", None)  #337 (line in Coconut source)
    if option is None:  #338 (line in Coconut source)
        return (nothing, nothing, nothing)  #339 (line in Coconut source)
    pid, uid, gid = unpack(  #340 (line in Coconut source)
        "iII", s.sock.getsockopt(_socket.SOL_SOCKET, option, calcsize("iII")))  #341 (line in Coconut source)
    return (  #343 (line in Coconut source)
        (nothing, nothing, nothing)  #344 (line in Coconut source)
        if uid == 0xffffffff  #345 (line in Coconut source)
        else (Just(pid), Just(uid), Just(gid)))  #346 (line in Coconut source)


#: isUnixDomainSocketAvailable :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_credential)  #334 (line in Coconut source)


isUnixDomainSocketAvailable: bool = (hasattr)(_socket, "AF_UNIX")  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)


# Closing:


class _coconut_union_ShutdownCmd(_coconut.union_base):  #357 (line in Coconut source)
    """
    data ShutdownCmd = ShutdownReceive | ShutdownSend | ShutdownBoth
    """  #360 (line in Coconut source)
    __slots__ = ()  #357 (line in Coconut source)
    if TYPE_CHECKING:  #357 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShutdownReceive], _coconut.typing.Type[ShutdownSend], _coconut.typing.Type[ShutdownBoth]], ...]]'  #357 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShutdownCmd]]'  #357 (line in Coconut source)
    else:  #357 (line in Coconut source)
        _coconut_union_variants = ('ShutdownReceive', 'ShutdownSend', 'ShutdownBoth')  #357 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ShutdownCmd = _coconut.class_named(_coconut_py_str('ShutdownCmd'))(_coconut_union_ShutdownCmd)  #357 (line in Coconut source)
class ShutdownReceive(_coconut_union_ShutdownCmd, _coconut.collections.namedtuple("ShutdownReceive", ()), _coconut.union_variant):  #361 (line in Coconut source)
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ()  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)

class ShutdownSend(_coconut_union_ShutdownCmd, _coconut.collections.namedtuple("ShutdownSend", ()), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ()  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)

class ShutdownBoth(_coconut_union_ShutdownCmd, _coconut.collections.namedtuple("ShutdownBoth", ()), _coconut.union_variant):  #363 (line in Coconut source)
    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ()  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)



if TYPE_CHECKING:  #357 (line in Coconut source)
    ShutdownCmd: _coconut.typing.TypeAlias = ShutdownReceive | ShutdownSend | ShutdownBoth  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    _coconut_union_ShutdownCmd.__union_variants__ = (ShutdownReceive, ShutdownSend, ShutdownBoth)  #357 (line in Coconut source)
    _coconut_union_ShutdownCmd.__union__ = _coconut_union_ShutdownCmd  #357 (line in Coconut source)
    ShutdownCmd = _coconut_union_ShutdownCmd  #357 (line in Coconut source)

if TYPE_CHECKING:  #366 (line in Coconut source)
    def _how(which: ShutdownCmd) -> int:  #366 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #366 (line in Coconut source)
            if _coconut.isinstance(which, ShutdownReceive) or _coconut.isinstance(which, ShutdownSend) or _coconut.isinstance(which, ShutdownBoth):  #366 (line in Coconut source)
                pass  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(which)  #366 (line in Coconut source)
        if _coconut.isinstance(which, ShutdownReceive):  #368 (line in Coconut source)
            return _socket.SHUT_RD  #368 (line in Coconut source)
        if _coconut.isinstance(which, ShutdownSend):  #369 (line in Coconut source)
            return _socket.SHUT_WR  #369 (line in Coconut source)
        if _coconut.isinstance(which, ShutdownBoth):  #370 (line in Coconut source)
            return _socket.SHUT_RDWR  #370 (line in Coconut source)


        raise _coconut.NotImplementedError  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    @_coconut_match_params('1 which', {"which": 'ShutdownCmd', "return": 'int'})  #366 (line in Coconut source)
    def _how(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        if not _coconut_match_check_3:  #368 (line in Coconut source)
            if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ShutdownReceive):  #368 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ShutdownReceive and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, ShutdownReceive, 'ShutdownReceive', 0)  #368 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_3 = True  #368 (line in Coconut source)
            if _coconut_match_check_3:  #368 (line in Coconut source)

                return _socket.SHUT_RD  #368 (line in Coconut source)

        if not _coconut_match_check_3:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ShutdownSend):  #369 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ShutdownSend and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, ShutdownSend, 'ShutdownSend', 0)  #369 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_match_check_3:  #369 (line in Coconut source)

                return _socket.SHUT_WR  #369 (line in Coconut source)

        if not _coconut_match_check_3:  #370 (line in Coconut source)
            if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ShutdownBoth):  #370 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ShutdownBoth and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, ShutdownBoth, 'ShutdownBoth', 0)  #370 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_3 = True  #370 (line in Coconut source)
            if _coconut_match_check_3:  #370 (line in Coconut source)

                return _socket.SHUT_RDWR  #370 (line in Coconut source)



        if _coconut_match_check_3 is False:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _how', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)




@_coconut_tco  #373 (line in Coconut source)
def shutdown(s: Socket, which: ShutdownCmd) -> IO[Unit]:  #373 (line in Coconut source)
    """
    shutdown :: Socket -> ShutdownCmd -> IO ()
    -- ends one half of the connection, or both
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.shutdown(_how(which)) or ())  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shutdown)  #373 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def close(s: Socket) -> IO[Unit]:  #381 (line in Coconut source)
    """
    close :: Socket -> IO ()
    -- closes the socket, unless it is already, without any exceptions.
    --  Whatever's waiting for it ends with one
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _close(s))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #381 (line in Coconut source)


def _close(s: Socket) -> Unit:  #390 (line in Coconut source)
    try:  #391 (line in Coconut source)
        s.sock.close()  #392 (line in Coconut source)
    except OSError:  #393 (line in Coconut source)
        pass  #394 (line in Coconut source)
    return ()  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def close_(s: Socket) -> IO[Unit]:  #398 (line in Coconut source)
    """
    close' :: Socket -> IO ()
    -- close, with an exception if that fails
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.close() or ())  #403 (line in Coconut source)


#: unsafeClose :: Socket -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(close_)  #398 (line in Coconut source)


unsafeClose = close  #407 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def gracefulClose(s: Socket, ms: int) -> IO[Unit]:  #410 (line in Coconut source)
    """
    gracefulClose :: Socket -> Int -> IO ()
    -- closes the socket once the other side has read everything and closed
    --  its own, or in that many milliseconds. (Closing it before that can
    --  make the other side lose what it hasn't read)
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _close_gracefully(s, _time.monotonic() + ms / 1000))  #417 (line in Coconut source)


#: unsafeGracefulClose :: Socket -> Int -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(gracefulClose)  #410 (line in Coconut source)


unsafeGracefulClose = gracefulClose  #421 (line in Coconut source)


def _close_gracefully(s: Socket, deadline: float) -> Unit:  #424 (line in Coconut source)
    try:  #425 (line in Coconut source)
        s.sock.shutdown(_socket.SHUT_WR)  #426 (line in Coconut source)
        _drain(s, deadline, 128 * 1024)  #427 (line in Coconut source)
    except OSError:  #428 (line in Coconut source)
        pass  #429 (line in Coconut source)
    finally:  #430 (line in Coconut source)
        _close(s)  #431 (line in Coconut source)
    return ()  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_gracefully)  #424 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def _drain(s: Socket, deadline: float, most: int) -> None:  #435 (line in Coconut source)
    """Receive what there is until the end, or the deadline."""  #436 (line in Coconut source)
    while True:  #435 (line in Coconut source)
        _interruptible_point()  #437 (line in Coconut source)
        left = deadline - _time.monotonic()  #438 (line in Coconut source)
        if left <= 0 or most <= 0:  #439 (line in Coconut source)
            return  #440 (line in Coconut source)
        if _ready(s, False, min(left, 0.05)):  #441 (line in Coconut source)
            size = len(s.sock.recv(1024))  #442 (line in Coconut source)
            if size == 0:  #443 (line in Coconut source)
                return  #444 (line in Coconut source)
            try:  #445 (line in Coconut source)
                _coconut_tre_check_0 = _drain is _coconut_recursive_func_3  #445 (line in Coconut source)
            except _coconut.NameError:  #445 (line in Coconut source)
                _coconut_tre_check_0 = False  #445 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #445 (line in Coconut source)
                (s, deadline, most,) = (s, deadline, most - size,)  #445 (line in Coconut source)
                continue  #445 (line in Coconut source)
            else:  #445 (line in Coconut source)
                return _coconut_tail_call_of(_drain)(s, deadline, most - size)  #445 (line in Coconut source)

        try:  #446 (line in Coconut source)
            _coconut_tre_check_0 = _drain is _coconut_recursive_func_3  #446 (line in Coconut source)
        except _coconut.NameError:  #446 (line in Coconut source)
            _coconut_tre_check_0 = False  #446 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #446 (line in Coconut source)
            continue  #446 (line in Coconut source)
        else:  #446 (line in Coconut source)
            return _coconut_tail_call_of(_drain)(s, deadline, most)  #446 (line in Coconut source)
        return None  #435 (line in Coconut source)





_coconut_recursive_func_3 = _drain  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drain)  #435 (line in Coconut source)


# Handles:
@_coconut_tco  #452 (line in Coconut source)
def socketToHandle(s: Socket, mode: IOMode) -> IO[T.Any]:  #452 (line in Coconut source)
    """
    socketToHandle :: Socket -> IOMode -> IO Handle
    -- a handle for what a connection sends and receives, whose characters
    --  are bytes, as with hSetBinaryMode. It has to be closed, rather than the
    --  socket, which can't be used any more
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _handle(s, mode))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketToHandle)  #452 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _handle(s: Socket, mode: IOMode) -> T.Any:  #462 (line in Coconut source)
    from prelude.Network.Socket.Handle import SocketHandle  #463 (line in Coconut source)

    return _coconut_tail_call_of(SocketHandle)(Socket(_socket.socket(fileno=s.sock.detach())), mode)  #465 (line in Coconut source)


# Settings that Python makes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle)  #462 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def setNonBlockIfNeeded(fd: int) -> IO[Unit]:  #471 (line in Coconut source)
    """
    setNonBlockIfNeeded :: CInt -> IO ()
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.set_blocking(fd, False) or ())  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNonBlockIfNeeded)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def getNonBlock(fd: int) -> IO[bool]:  #478 (line in Coconut source)
    """
    getNonBlock :: CInt -> IO Bool
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _os.get_blocking(fd))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNonBlock)  #478 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def setCloseOnExecIfNeeded(fd: int) -> IO[Unit]:  #485 (line in Coconut source)
    """
    setCloseOnExecIfNeeded :: CInt -> IO ()
    -- (Python's file descriptors are already)
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.set_inheritable(fd, False) or ())  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCloseOnExecIfNeeded)  #485 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def getCloseOnExec(fd: int) -> IO[bool]:  #493 (line in Coconut source)
    """
    getCloseOnExec :: CInt -> IO Bool
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _os.get_inheritable(fd))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCloseOnExec)  #493 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #500 (line in Coconut source)

def withSocketsDo(action: IO[_coconut_typevar_A_10]) -> IO[_coconut_typevar_A_10]:  #500 (line in Coconut source)
    """
    withSocketsDo :: IO a -> IO a
    -- (which was needed on Windows once)
    """  #504 (line in Coconut source)
    return action  #505 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSocketsDo)  #500 (line in Coconut source)


_TRANSIENT: T.Set[int] = {  #511 (line in Coconut source)
    getattr(_errno, name) for name in (  #512 (line in Coconut source)
        "ECONNABORTED",  #513 (line in Coconut source)
        "EHOSTDOWN",  #514 (line in Coconut source)
        "EHOSTUNREACH",  #515 (line in Coconut source)
        "ENETDOWN",  #516 (line in Coconut source)
        "ENETUNREACH",  #517 (line in Coconut source)
        "ENONET",  #518 (line in Coconut source)
        "ENOPROTOOPT",  #519 (line in Coconut source)
        "EPROTO",  #520 (line in Coconut source)
        "EINTR") if  #521 (line in Coconut source)
    (hasattr)(_errno, name)}  #522 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #511 (line in Coconut source)


def isClosedSocketError(err: BaseException) -> bool:  #526 (line in Coconut source)
    """
    isClosedSocketError :: IOException -> Bool
    -- whether it's from using a socket that's been closed
    """  #530 (line in Coconut source)
    return (_coconut.isinstance)(err, OSError) and err.errno in (_errno.EBADF, _errno.EINVAL)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedSocketError)  #526 (line in Coconut source)


def isTransientAcceptError(err: BaseException) -> bool:  #534 (line in Coconut source)
    """
    isTransientAcceptError :: IOException -> Bool
    -- whether an exception from accept is about one connection only, so that it can be tried again
    """  #538 (line in Coconut source)
    return (_coconut.isinstance)(err, OSError) and err.errno in _TRANSIENT  #539 (line in Coconut source)


# (Windows says that it's a connection that was reset)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTransientAcceptError)  #534 (line in Coconut source)


_UNREACHABLE = (  #543 (line in Coconut source)
    ConnectionRefusedError, *([ConnectionResetError,] if _os.name == "nt" else []))  #544 (line in Coconut source)


def isPortUnreachableError(err: BaseException) -> bool:  #548 (line in Coconut source)
    """
    isPortUnreachableError :: IOException -> Bool
    -- whether nothing was at the address that a datagram went to
    """  #552 (line in Coconut source)
    return (isinstance)(err, _UNREACHABLE)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPortUnreachableError)  #548 (line in Coconut source)


__all__ = [  #556 (line in Coconut source)
    "withReadable",  #557 (line in Coconut source)
    "withWritable",  #558 (line in Coconut source)
    "socket",  #559 (line in Coconut source)
    "openSocket",  #560 (line in Coconut source)
    "socketPair",  #561 (line in Coconut source)
    "bind",  #562 (line in Coconut source)
    "maxListenQueue",  #563 (line in Coconut source)
    "listen",  #564 (line in Coconut source)
    "accept",  #565 (line in Coconut source)
    "acceptWith",  #566 (line in Coconut source)
    "connect",  #567 (line in Coconut source)
    "connectWith",  #568 (line in Coconut source)
    "getSocketName",  #569 (line in Coconut source)
    "getPeerName",  #570 (line in Coconut source)
    "socketPort",  #571 (line in Coconut source)
    "socketPortSafe",  #572 (line in Coconut source)
    "getPeerCredential",  #573 (line in Coconut source)
    "isUnixDomainSocketAvailable",  #574 (line in Coconut source)
    "ShutdownCmd",  #575 (line in Coconut source)
    "ShutdownReceive",  #576 (line in Coconut source)
    "ShutdownSend",  #577 (line in Coconut source)
    "ShutdownBoth",  #578 (line in Coconut source)
    "shutdown",  #579 (line in Coconut source)
    "close",  #580 (line in Coconut source)
    "close_",  #581 (line in Coconut source)
    "unsafeClose",  #582 (line in Coconut source)
    "gracefulClose",  #583 (line in Coconut source)
    "unsafeGracefulClose",  #584 (line in Coconut source)
    "socketToHandle",  #585 (line in Coconut source)
    "setNonBlockIfNeeded",  #586 (line in Coconut source)
    "getNonBlock",  #587 (line in Coconut source)
    "setCloseOnExecIfNeeded",  #588 (line in Coconut source)
    "getCloseOnExec",  #589 (line in Coconut source)
    "withSocketsDo",  #590 (line in Coconut source)
    "isClosedSocketError",  #591 (line in Coconut source)
    "isTransientAcceptError",  #592 (line in Coconut source)
    "isPortUnreachableError"]  #593 (line in Coconut source)
