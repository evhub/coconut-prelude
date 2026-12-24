#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x62ee79d7

# Compiled with Coconut version 3.4.0-post_dev39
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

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

@_coconut_tco  #67 (line in Coconut source)
def _given_up(giveUp: STM[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #67 (line in Coconut source)
    """What the transaction gives, unless it retries."""  #68 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(orElse(giveUp.__fmap__(Just), STM.__pure__(nothing))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given_up)  #67 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _ready_with(s: Socket, writing: bool, giveUp: STM[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #72 (line in Coconut source)
    """Nothing once it's ready, or what giveUp gives if that's sooner."""  #73 (line in Coconut source)
    while True:  #72 (line in Coconut source)
        _coconut_case_match_to_0 = _given_up(giveUp)  #73 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
            x = _coconut_sentinel  #75 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #75 (line in Coconut source)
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
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #77 (line in Coconut source)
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
                if _coconut_tre_check_0:  #81 (line in Coconut source)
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

@_coconut_tco  #84 (line in Coconut source)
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
            _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
            x = _coconut_sentinel  #91 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #91 (line in Coconut source)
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
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #93 (line in Coconut source)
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
        if _coconut_tre_check_0:  #100 (line in Coconut source)
            continue  #100 (line in Coconut source)
        else:  #100 (line in Coconut source)
            return _coconut_tail_call_of(_once_ready_with)(s, writing, giveUp, operation)  #100 (line in Coconut source)
        return None  #84 (line in Coconut source)


_coconut_recursive_func_1 = _once_ready_with  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once_ready_with)  #84 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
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

@_coconut_tco  #113 (line in Coconut source)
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
            x = _coconut.fields_of(Just)(gave)[0]  #122 (line in Coconut source)
            return Left(x)  #122 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(gave, _coconut_case_instance_0):  #123 (line in Coconut source)
            return Right(unIO(action))  #123 (line in Coconut source)


# Making them:


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('2 action, gave')  #121 (line in Coconut source)
    def _or_else(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if _coconut_match_args_len == 2:  #122 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #122 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("action" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #123 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                action = _coconut_match_set_name_action  #123 (line in Coconut source)

                return _coconut_tail_call_of(Right)(unIO(action))  #123 (line in Coconut source)






        if _coconut_match_check_0 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_else[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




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
def socketPair(family: Family, kind: SocketType, protocol: ProtocolNumber) -> IO[(_coconut.typing.Tuple[Socket, Socket])]:  #144 (line in Coconut source)
    """
    socketPair :: Family -> SocketType -> ProtocolNumber -> IO (Socket, Socket)
    -- two that are connected to each other; the family is usually AF_UNIX
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #149 (line in Coconut source)
        lambda: _coconut_star_pipe(_socket.socketpair(family.number, kind.number, protocol),  #150 (line in Coconut source)
            (lambda a, b: (Socket(a), Socket(b)))))  #151 (line in Coconut source)


# Servers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketPair)  #144 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def bind(s: Socket, address: SockAddr) -> IO[Unit]:  #159 (line in Coconut source)
    """
    bind :: Socket -> SockAddr -> IO ()
    -- gives the socket an address. A SockAddrUnix's file is replaced if
    --  nothing uses it any more
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _bind(s, address))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  #159 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    def _bind(s: Socket, address: SockAddr) -> Unit:  #168 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, SockAddrUnix, 'SockAddrUnix', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrUnix):  #170 (line in Coconut source)
            path = _coconut.fields_of(SockAddrUnix)(address)[0]  #170 (line in Coconut source)
            _coconut_case_address_0 = address  #170 (line in Coconut source)
            try:  #171 (line in Coconut source)
                s.sock.bind(_to_python(_coconut_case_address_0))  #172 (line in Coconut source)
            except OSError as err:  #173 (line in Coconut source)
                if err.errno != _errno.EADDRINUSE or _answers(s, path):  #174 (line in Coconut source)
                    raise  #175 (line in Coconut source)
                _os.remove(path)  #176 (line in Coconut source)
                s.sock.bind(_to_python(_coconut_case_address_0))  #177 (line in Coconut source)
            return ()  #178 (line in Coconut source)
        return s.sock.bind(_to_python(address)) or ()  #179 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_match_params('0 s, address', {"s": 'Socket', "address": 'SockAddr', "return": 'Unit'})  #168 (line in Coconut source)
    def _bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #168 (line in Coconut source)
        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("address" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("address")  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SockAddrUnix):  #170 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_8  #170 (line in Coconut source)
                    _coconut_match_set_name_address = _coconut_match_temp_9  #170 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, SockAddrUnix, 'SockAddrUnix', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_10[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                s = _coconut_match_set_name_s  #170 (line in Coconut source)
                address = _coconut_match_set_name_address  #170 (line in Coconut source)
                path = _coconut_match_set_name_path  #170 (line in Coconut source)

                try:  #171 (line in Coconut source)
                    s.sock.bind(_to_python(address))  #172 (line in Coconut source)
                except OSError as err:  #173 (line in Coconut source)
                    if err.errno != _errno.EADDRINUSE or _answers(s, path):  #174 (line in Coconut source)
                        raise  #175 (line in Coconut source)
                    _os.remove(path)  #176 (line in Coconut source)
                    s.sock.bind(_to_python(address))  #177 (line in Coconut source)
                return ()  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("address" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #179 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("address")  #179 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_11  #179 (line in Coconut source)
                _coconut_match_set_name_address = _coconut_match_temp_12  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                s = _coconut_match_set_name_s  #179 (line in Coconut source)
                address = _coconut_match_set_name_address  #179 (line in Coconut source)

                return s.sock.bind(_to_python(address)) or ()  #179 (line in Coconut source)



        if _coconut_match_check_1 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bind:', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




def _answers(s: Socket, path: str) -> bool:  #182 (line in Coconut source)
    """Whether something still has a Unix socket's path."""  #183 (line in Coconut source)
    with _socket.socket(s.sock.family, s.sock.type) as other:  #184 (line in Coconut source)
# (which can't be anything but refused at once, or a socket that's still there)
        return other.connect_ex(path) not in (_errno.ECONNREFUSED, _errno.ENOENT)  #186 (line in Coconut source)


#: maxListenQueue :: Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answers)  #182 (line in Coconut source)


maxListenQueue: int = _socket.SOMAXCONN  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def listen(s: Socket, waiting: int) -> IO[Unit]:  #193 (line in Coconut source)
    """
    listen :: Socket -> Int -> IO ()
    -- starts taking connections, of which that many can wait to be accepted
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.listen(waiting) or ())  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #193 (line in Coconut source)


def _accepted(s: Socket) -> (_coconut.typing.Tuple[Socket, SockAddr]):  #201 (line in Coconut source)
# (without the errors for connections that ended while they waited, which are the next one's)
    sock, address = s.sock.accept()  #203 (line in Coconut source)
    return (Socket(sock), _from_python(address))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepted)  #201 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def accept(s: Socket) -> IO[(_coconut.typing.Tuple[Socket, SockAddr])]:  #207 (line in Coconut source)
    """
    accept :: Socket -> IO (Socket, SockAddr)
    -- the next connection, and who it's from
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, False, lambda: _accepted(s)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accept)  #207 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def acceptWith(s: Socket, giveUp: STM[_coconut_typevar_A_7]) -> IO[Either[_coconut_typevar_A_7, (_coconut.typing.Tuple[Socket, SockAddr])]]:  #215 (line in Coconut source)
    """
    acceptWith :: Socket -> STM a -> IO (Either a (Socket, SockAddr))
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready_with(s, False, giveUp, lambda: _accepted(s)))  #219 (line in Coconut source)


# Clients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptWith)  #215 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def connect(s: Socket, address: SockAddr) -> IO[Unit]:  #225 (line in Coconut source)
    """
    connect :: Socket -> SockAddr -> IO ()
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #229 (line in Coconut source)
        lambda: _wait(s, True) or _finish_connecting(s) if _is_connecting(  #230 (line in Coconut source)
            s, address  #231 (line in Coconut source)
        ) else ())  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #225 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def connectWith(s: Socket, address: SockAddr, giveUp: STM[_coconut_typevar_A_8]) -> IO[Either[_coconut_typevar_A_8, Unit]]:  #236 (line in Coconut source)
    """
    connectWith :: Socket -> SockAddr -> STM a -> IO (Either a ())
    -- (a socket that was given up on has to be closed)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _connect_with(s, address, giveUp))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectWith)  #236 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def _connect_with(s: Socket, address: SockAddr, giveUp: STM[_coconut_typevar_A_9]) -> Either[_coconut_typevar_A_9, Unit]:  #244 (line in Coconut source)
    _coconut_case_match_to_2 = _given_up(giveUp)  #245 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #246 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #246 (line in Coconut source)
        x = _coconut_sentinel  #246 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #246 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #246 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #246 (line in Coconut source)
            _coconut_case_match_check_2 = True  #246 (line in Coconut source)
    if _coconut_case_match_check_2:  #246 (line in Coconut source)
        x = _coconut_match_set_name_x  #246 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #246 (line in Coconut source)
        return _coconut_tail_call_of(Left)(x)  #247 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #248 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #248 (line in Coconut source)
                _coconut_case_match_check_2 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #248 (line in Coconut source)
            if _is_connecting(s, address):  #249 (line in Coconut source)
                return _coconut_tail_call_of(_once_ready_with)(s, True, giveUp, lambda: _finish_connecting(s))  #250 (line in Coconut source)
            return _coconut_tail_call_of(Right)(())  #251 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #245 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #245 (line in Coconut source)
                _coconut.match_already_handled()  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #245 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect_with)  #244 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _is_connecting(s: Socket, address: SockAddr) -> bool:  #254 (line in Coconut source)
    """Start connecting it: whether there's anything to wait for."""  #255 (line in Coconut source)
    while True:  #254 (line in Coconut source)
        code = s.sock.connect_ex(_to_python(address))  #256 (line in Coconut source)
        if code == _errno.EAGAIN and (isinstance)(address, SockAddrUnix):  #257 (line in Coconut source)
# (too many are waiting there, and nothing says when there won't be)
            _interruptible_point()  #259 (line in Coconut source)
            _time.sleep(0.01)  #260 (line in Coconut source)
            try:  #261 (line in Coconut source)
                _coconut_tre_check_0 = _is_connecting is _coconut_recursive_func_2  #261 (line in Coconut source)
            except _coconut.NameError:  #261 (line in Coconut source)
                _coconut_tre_check_0 = False  #261 (line in Coconut source)
            if _coconut_tre_check_0:  #261 (line in Coconut source)
                continue  #261 (line in Coconut source)
            else:  #261 (line in Coconut source)
                return _coconut_tail_call_of(_is_connecting)(s, address)  #261 (line in Coconut source)

        if code in (_errno.EINPROGRESS, _errno.EWOULDBLOCK, _errno.EINTR):  #262 (line in Coconut source)
            return True  #263 (line in Coconut source)
        if code != 0:  #264 (line in Coconut source)
            raise OSError(code, _os.strerror(code))  #265 (line in Coconut source)
        return False  #266 (line in Coconut source)
        return None  #254 (line in Coconut source)


_coconut_recursive_func_2 = _is_connecting  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_connecting)  #254 (line in Coconut source)


def _finish_connecting(s: Socket) -> Unit:  #269 (line in Coconut source)
    code = s.sock.getsockopt(_socket.SOL_SOCKET, _socket.SO_ERROR)  #270 (line in Coconut source)
    if code != 0:  #271 (line in Coconut source)
        raise OSError(code, _os.strerror(code))  #272 (line in Coconut source)
    return ()  #273 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish_connecting)  #269 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def getSocketName(s: Socket) -> IO[SockAddr]:  #279 (line in Coconut source)
    """
    getSocketName :: Socket -> IO SockAddr
    -- its own address
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _from_python(s.sock.getsockname()))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSocketName)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def getPeerName(s: Socket) -> IO[SockAddr]:  #287 (line in Coconut source)
    """
    getPeerName :: Socket -> IO SockAddr
    -- the address of the other side
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _from_python(s.sock.getpeername()))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPeerName)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def socketPort(s: Socket) -> IO[PortNumber]:  #295 (line in Coconut source)
    """
    socketPort :: Socket -> IO PortNumber
    -- its own port, which the system chose if it was bound to defaultPort
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(getSocketName(s).__fmap__)(_port_of)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketPort)  #295 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    def _port_of(address: SockAddr) -> PortNumber:  #303 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, SockAddrInet, 'SockAddrInet', 2)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SockAddrInet6, 'SockAddrInet6', 4)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #305 (line in Coconut source)
            _coconut_case_port_0 = _coconut.fields_of(SockAddrInet)(address)[0]  #305 (line in Coconut source)
            return _coconut_case_port_0  #305 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #306 (line in Coconut source)
            _coconut_case_port_1 = _coconut.fields_of(SockAddrInet6)(address)[0]  #306 (line in Coconut source)
            return _coconut_case_port_1  #306 (line in Coconut source)
        raise OSError(_errno.EINVAL, f"Network.Socket.socketPort: {address} has no port")  #308 (line in Coconut source)


else:  #303 (line in Coconut source)
    @_coconut_match_params('0 address', {"address": 'SockAddr', "return": 'PortNumber'})  #303 (line in Coconut source)
    def _port_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not _coconut_match_check_2:  #305 (line in Coconut source)
            if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SockAddrInet):  #305 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, SockAddrInet, 'SockAddrInet', 2)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_16[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_match_check_2:  #305 (line in Coconut source)
                port = _coconut_match_set_name_port  #305 (line in Coconut source)

                return port  #305 (line in Coconut source)

        if not _coconut_match_check_2:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SockAddrInet6):  #306 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, SockAddrInet6, 'SockAddrInet6', 4)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_18[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_2 = True  #306 (line in Coconut source)
            if _coconut_match_check_2:  #306 (line in Coconut source)
                port = _coconut_match_set_name_port  #306 (line in Coconut source)

                return port  #306 (line in Coconut source)

        if not _coconut_match_check_2:  #307 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("address" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("address")  #307 (line in Coconut source)
                _coconut_match_set_name_address = _coconut_match_temp_19  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_2 = True  #307 (line in Coconut source)
            if _coconut_match_check_2:  #307 (line in Coconut source)
                address = _coconut_match_set_name_address  #307 (line in Coconut source)

                raise OSError(_errno.EINVAL, f"Network.Socket.socketPort: {address} has no port")  #308 (line in Coconut source)



        if _coconut_match_check_2 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _port_of:', _coconut_match_args, _coconut_match_kwargs)  #303 (line in Coconut source)




@_coconut_tco  #311 (line in Coconut source)
def socketPortSafe(s: Socket) -> IO[Maybe[PortNumber]]:  #311 (line in Coconut source)
    """
    socketPortSafe :: Socket -> IO (Maybe PortNumber)
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(getSocketName(s).__fmap__)(  #315 (line in Coconut source)
        lambda address: nothing if (isinstance)(address, SockAddrUnix) else Just(  #316 (line in Coconut source)
            _port_of(address)))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketPortSafe)  #311 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def getPeerCredential(s: Socket) -> IO[(_coconut.typing.Tuple[Maybe[int], Maybe[int], Maybe[int]])]:  #322 (line in Coconut source)
    """
    getPeerCredential :: Socket -> IO (Maybe CUInt, Maybe CUInt, Maybe CUInt)
    -- the process, user, and group on the other side of a Unix socket, if they're known
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _credential(s))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPeerCredential)  #322 (line in Coconut source)


def _credential(s: Socket) -> (_coconut.typing.Tuple[Maybe[int], Maybe[int], Maybe[int]]):  #330 (line in Coconut source)
    from struct import calcsize  #331 (line in Coconut source)
    from struct import unpack  #331 (line in Coconut source)

    option = getattr(_socket, "SO_PEERCRED", None)  #333 (line in Coconut source)
    if option is None:  #334 (line in Coconut source)
        return (nothing, nothing, nothing)  #335 (line in Coconut source)
    pid, uid, gid = unpack(  #336 (line in Coconut source)
        "iII", s.sock.getsockopt(_socket.SOL_SOCKET, option, calcsize("iII")))  #337 (line in Coconut source)
    return (  #339 (line in Coconut source)
        (nothing, nothing, nothing)  #340 (line in Coconut source)
        if uid == 0xffffffff  #341 (line in Coconut source)
        else (Just(pid), Just(uid), Just(gid)))  #342 (line in Coconut source)


#: isUnixDomainSocketAvailable :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_credential)  #330 (line in Coconut source)


isUnixDomainSocketAvailable: bool = (hasattr)(_socket, "AF_UNIX")  #347 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #347 (line in Coconut source)


# Closing:


class _coconut_union_ShutdownCmd(_coconut.union_base):  #353 (line in Coconut source)
    """
    data ShutdownCmd = ShutdownReceive | ShutdownSend | ShutdownBoth
    """  #356 (line in Coconut source)
    __slots__ = ()  #353 (line in Coconut source)
    if TYPE_CHECKING:  #353 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShutdownReceive], _coconut.typing.Type[ShutdownSend], _coconut.typing.Type[ShutdownBoth]], ...]]'  #353 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShutdownCmd]]'  #353 (line in Coconut source)
    else:  #353 (line in Coconut source)
        _coconut_union_variants = ('ShutdownReceive', 'ShutdownSend', 'ShutdownBoth')  #353 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ShutdownCmd'))(_coconut_union_ShutdownCmd)  #353 (line in Coconut source)
class ShutdownReceive(_coconut_union_ShutdownCmd, _coconut.collections.namedtuple("ShutdownReceive", ()), _coconut.union_variant):  #357 (line in Coconut source)
    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ()  #357 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)

class ShutdownSend(_coconut_union_ShutdownCmd, _coconut.collections.namedtuple("ShutdownSend", ()), _coconut.union_variant):  #358 (line in Coconut source)
    __slots__ = ()  #358 (line in Coconut source)
    _coconut_is_data = True  #358 (line in Coconut source)
    __match_args__ = ()  #358 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #358 (line in Coconut source)
    def __eq__(self, other):  #358 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #358 (line in Coconut source)
    def __hash__(self):  #358 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #358 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #358 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #358 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #358 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #358 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #358 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #358 (line in Coconut source)

class ShutdownBoth(_coconut_union_ShutdownCmd, _coconut.collections.namedtuple("ShutdownBoth", ()), _coconut.union_variant):  #359 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    _coconut_is_data = True  #359 (line in Coconut source)
    __match_args__ = ()  #359 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #359 (line in Coconut source)
    def __eq__(self, other):  #359 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #359 (line in Coconut source)
    def __hash__(self):  #359 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #359 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #359 (line in Coconut source)



if TYPE_CHECKING:  #353 (line in Coconut source)
    ShutdownCmd = ShutdownReceive | ShutdownSend | ShutdownBoth  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    _coconut_union_ShutdownCmd.__union_variants__ = (ShutdownReceive, ShutdownSend, ShutdownBoth)  #353 (line in Coconut source)
    _coconut_union_ShutdownCmd.__union__ = _coconut_union_ShutdownCmd  #353 (line in Coconut source)
    ShutdownCmd = _coconut_union_ShutdownCmd  #353 (line in Coconut source)

if TYPE_CHECKING:  #362 (line in Coconut source)
    def _how(which: ShutdownCmd) -> int:  #362 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #362 (line in Coconut source)
            if _coconut.isinstance(which, ShutdownReceive) or _coconut.isinstance(which, ShutdownSend) or _coconut.isinstance(which, ShutdownBoth):  #362 (line in Coconut source)
                pass  #362 (line in Coconut source)
            else:  #362 (line in Coconut source)
                _coconut.match_must_be_total(which)  #362 (line in Coconut source)
        if _coconut.isinstance(which, ShutdownReceive):  #364 (line in Coconut source)
            return _socket.SHUT_RD  #364 (line in Coconut source)
        if _coconut.isinstance(which, ShutdownSend):  #365 (line in Coconut source)
            return _socket.SHUT_WR  #365 (line in Coconut source)
        if _coconut.isinstance(which, ShutdownBoth):  #366 (line in Coconut source)
            return _socket.SHUT_RDWR  #366 (line in Coconut source)


        raise _coconut.NotImplementedError  #362 (line in Coconut source)
else:  #362 (line in Coconut source)
    @_coconut_match_params('1 which', {"which": 'ShutdownCmd', "return": 'int'})  #362 (line in Coconut source)
    def _how(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
        if not _coconut_match_check_3:  #364 (line in Coconut source)
            if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ShutdownReceive):  #364 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ShutdownReceive and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, ShutdownReceive, 'ShutdownReceive', 0)  #364 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_3 = True  #364 (line in Coconut source)
            if _coconut_match_check_3:  #364 (line in Coconut source)

                return _socket.SHUT_RD  #364 (line in Coconut source)

        if not _coconut_match_check_3:  #365 (line in Coconut source)
            if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ShutdownSend):  #365 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ShutdownSend and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, ShutdownSend, 'ShutdownSend', 0)  #365 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_match_check_3:  #365 (line in Coconut source)

                return _socket.SHUT_WR  #365 (line in Coconut source)

        if not _coconut_match_check_3:  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ShutdownBoth):  #366 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ShutdownBoth and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, ShutdownBoth, 'ShutdownBoth', 0)  #366 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_3 = True  #366 (line in Coconut source)
            if _coconut_match_check_3:  #366 (line in Coconut source)

                return _socket.SHUT_RDWR  #366 (line in Coconut source)



        if _coconut_match_check_3 is False:  #362 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _how:', _coconut_match_args, _coconut_match_kwargs)  #362 (line in Coconut source)




@_coconut_tco  #369 (line in Coconut source)
def shutdown(s: Socket, which: ShutdownCmd) -> IO[Unit]:  #369 (line in Coconut source)
    """
    shutdown :: Socket -> ShutdownCmd -> IO ()
    -- ends one half of the connection, or both
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.shutdown(_how(which)) or ())  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shutdown)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def close(s: Socket) -> IO[Unit]:  #377 (line in Coconut source)
    """
    close :: Socket -> IO ()
    -- closes the socket, unless it is already, without any exceptions.
    --  Whatever's waiting for it ends with one
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _close(s))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #377 (line in Coconut source)


def _close(s: Socket) -> Unit:  #386 (line in Coconut source)
    try:  #387 (line in Coconut source)
        s.sock.close()  #388 (line in Coconut source)
    except OSError:  #389 (line in Coconut source)
        pass  #390 (line in Coconut source)
    return ()  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def close_(s: Socket) -> IO[Unit]:  #394 (line in Coconut source)
    """
    close' :: Socket -> IO ()
    -- close, with an exception if that fails
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.close() or ())  #399 (line in Coconut source)


#: unsafeClose :: Socket -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(close_)  #394 (line in Coconut source)


unsafeClose = close  #403 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def gracefulClose(s: Socket, ms: int) -> IO[Unit]:  #406 (line in Coconut source)
    """
    gracefulClose :: Socket -> Int -> IO ()
    -- closes the socket once the other side has read everything and closed
    --  its own, or in that many milliseconds. (Closing it before that can
    --  make the other side lose what it hasn't read)
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _close_gracefully(s, _time.monotonic() + ms / 1000))  #413 (line in Coconut source)


#: unsafeGracefulClose :: Socket -> Int -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(gracefulClose)  #406 (line in Coconut source)


unsafeGracefulClose = gracefulClose  #417 (line in Coconut source)


def _close_gracefully(s: Socket, deadline: float) -> Unit:  #420 (line in Coconut source)
    try:  #421 (line in Coconut source)
        s.sock.shutdown(_socket.SHUT_WR)  #422 (line in Coconut source)
        _drain(s, deadline, 128 * 1024)  #423 (line in Coconut source)
    except OSError:  #424 (line in Coconut source)
        pass  #425 (line in Coconut source)
    finally:  #426 (line in Coconut source)
        _close(s)  #427 (line in Coconut source)
    return ()  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_gracefully)  #420 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def _drain(s: Socket, deadline: float, most: int) -> None:  #431 (line in Coconut source)
    """Receive what there is until the end, or the deadline."""  #432 (line in Coconut source)
    while True:  #431 (line in Coconut source)
        _interruptible_point()  #433 (line in Coconut source)
        left = deadline - _time.monotonic()  #434 (line in Coconut source)
        if left <= 0 or most <= 0:  #435 (line in Coconut source)
            return  #436 (line in Coconut source)
        if _ready(s, False, min(left, 0.05)):  #437 (line in Coconut source)
            size = len(s.sock.recv(1024))  #438 (line in Coconut source)
            if size == 0:  #439 (line in Coconut source)
                return  #440 (line in Coconut source)
            try:  #441 (line in Coconut source)
                _coconut_tre_check_0 = _drain is _coconut_recursive_func_3  #441 (line in Coconut source)
            except _coconut.NameError:  #441 (line in Coconut source)
                _coconut_tre_check_0 = False  #441 (line in Coconut source)
            if _coconut_tre_check_0:  #441 (line in Coconut source)
                (s, deadline, most,) = (s, deadline, most - size,)  #441 (line in Coconut source)
                continue  #441 (line in Coconut source)
            else:  #441 (line in Coconut source)
                return _coconut_tail_call_of(_drain)(s, deadline, most - size)  #441 (line in Coconut source)

        try:  #442 (line in Coconut source)
            _coconut_tre_check_0 = _drain is _coconut_recursive_func_3  #442 (line in Coconut source)
        except _coconut.NameError:  #442 (line in Coconut source)
            _coconut_tre_check_0 = False  #442 (line in Coconut source)
        if _coconut_tre_check_0:  #442 (line in Coconut source)
            continue  #442 (line in Coconut source)
        else:  #442 (line in Coconut source)
            return _coconut_tail_call_of(_drain)(s, deadline, most)  #442 (line in Coconut source)
        return None  #431 (line in Coconut source)





_coconut_recursive_func_3 = _drain  #431 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drain)  #431 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def socketToHandle(s: Socket, mode: IOMode) -> IO[T.Any]:  #448 (line in Coconut source)
    """
    socketToHandle :: Socket -> IOMode -> IO Handle
    -- a handle for what a connection sends and receives, whose characters
    --  are bytes, as with hSetBinaryMode. It has to be closed, rather than the
    --  socket, which can't be used any more
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _handle(s, mode))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketToHandle)  #448 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def _handle(s: Socket, mode: IOMode) -> T.Any:  #458 (line in Coconut source)
    from prelude.Network.Socket.Handle import SocketHandle  #459 (line in Coconut source)

    return _coconut_tail_call_of(SocketHandle)(Socket(_socket.socket(fileno=s.sock.detach())), mode)  #461 (line in Coconut source)


# Settings that Python makes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle)  #458 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def setNonBlockIfNeeded(fd: int) -> IO[Unit]:  #467 (line in Coconut source)
    """
    setNonBlockIfNeeded :: CInt -> IO ()
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.set_blocking(fd, False) or ())  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNonBlockIfNeeded)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def getNonBlock(fd: int) -> IO[bool]:  #474 (line in Coconut source)
    """
    getNonBlock :: CInt -> IO Bool
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _os.get_blocking(fd))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNonBlock)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def setCloseOnExecIfNeeded(fd: int) -> IO[Unit]:  #481 (line in Coconut source)
    """
    setCloseOnExecIfNeeded :: CInt -> IO ()
    -- (Python's file descriptors are already)
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.set_inheritable(fd, False) or ())  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCloseOnExecIfNeeded)  #481 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def getCloseOnExec(fd: int) -> IO[bool]:  #489 (line in Coconut source)
    """
    getCloseOnExec :: CInt -> IO Bool
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not _os.get_inheritable(fd))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCloseOnExec)  #489 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #496 (line in Coconut source)

def withSocketsDo(action: IO[_coconut_typevar_A_10]) -> IO[_coconut_typevar_A_10]:  #496 (line in Coconut source)
    """
    withSocketsDo :: IO a -> IO a
    -- (which was needed on Windows once)
    """  #500 (line in Coconut source)
    return action  #501 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSocketsDo)  #496 (line in Coconut source)


_TRANSIENT: T.Set[int] = {  #507 (line in Coconut source)
    getattr(_errno, name) for name in (  #508 (line in Coconut source)
        "ECONNABORTED",  #509 (line in Coconut source)
        "EHOSTDOWN",  #510 (line in Coconut source)
        "EHOSTUNREACH",  #511 (line in Coconut source)
        "ENETDOWN",  #512 (line in Coconut source)
        "ENETUNREACH",  #513 (line in Coconut source)
        "ENONET",  #514 (line in Coconut source)
        "ENOPROTOOPT",  #515 (line in Coconut source)
        "EPROTO",  #516 (line in Coconut source)
        "EINTR") if  #517 (line in Coconut source)
    (hasattr)(_errno, name)}  #518 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #507 (line in Coconut source)


def isClosedSocketError(err: BaseException) -> bool:  #522 (line in Coconut source)
    """
    isClosedSocketError :: IOException -> Bool
    -- whether it's from using a socket that's been closed
    """  #526 (line in Coconut source)
    return (isinstance)(err, OSError) and err.errno in (_errno.EBADF, _errno.EINVAL)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosedSocketError)  #522 (line in Coconut source)


def isTransientAcceptError(err: BaseException) -> bool:  #530 (line in Coconut source)
    """
    isTransientAcceptError :: IOException -> Bool
    -- whether an exception from accept is about one connection only, so that it can be tried again
    """  #534 (line in Coconut source)
    return (isinstance)(err, OSError) and err.errno in _TRANSIENT  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTransientAcceptError)  #530 (line in Coconut source)


def isPortUnreachableError(err: BaseException) -> bool:  #538 (line in Coconut source)
    """
    isPortUnreachableError :: IOException -> Bool
    -- whether nothing was at the address that a datagram went to
    """  #542 (line in Coconut source)
    return (isinstance)(err, OSError) and err.errno == _errno.ECONNREFUSED  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPortUnreachableError)  #538 (line in Coconut source)


__all__ = [  #546 (line in Coconut source)
    "withReadable",  #547 (line in Coconut source)
    "withWritable",  #548 (line in Coconut source)
    "socket",  #549 (line in Coconut source)
    "openSocket",  #550 (line in Coconut source)
    "socketPair",  #551 (line in Coconut source)
    "bind",  #552 (line in Coconut source)
    "maxListenQueue",  #553 (line in Coconut source)
    "listen",  #554 (line in Coconut source)
    "accept",  #555 (line in Coconut source)
    "acceptWith",  #556 (line in Coconut source)
    "connect",  #557 (line in Coconut source)
    "connectWith",  #558 (line in Coconut source)
    "getSocketName",  #559 (line in Coconut source)
    "getPeerName",  #560 (line in Coconut source)
    "socketPort",  #561 (line in Coconut source)
    "socketPortSafe",  #562 (line in Coconut source)
    "getPeerCredential",  #563 (line in Coconut source)
    "isUnixDomainSocketAvailable",  #564 (line in Coconut source)
    "ShutdownCmd",  #565 (line in Coconut source)
    "ShutdownReceive",  #566 (line in Coconut source)
    "ShutdownSend",  #567 (line in Coconut source)
    "ShutdownBoth",  #568 (line in Coconut source)
    "shutdown",  #569 (line in Coconut source)
    "close",  #570 (line in Coconut source)
    "close_",  #571 (line in Coconut source)
    "unsafeClose",  #572 (line in Coconut source)
    "gracefulClose",  #573 (line in Coconut source)
    "unsafeGracefulClose",  #574 (line in Coconut source)
    "socketToHandle",  #575 (line in Coconut source)
    "setNonBlockIfNeeded",  #576 (line in Coconut source)
    "getNonBlock",  #577 (line in Coconut source)
    "setCloseOnExecIfNeeded",  #578 (line in Coconut source)
    "getCloseOnExec",  #579 (line in Coconut source)
    "withSocketsDo",  #580 (line in Coconut source)
    "isClosedSocketError",  #581 (line in Coconut source)
    "isTransientAcceptError",  #582 (line in Coconut source)
    "isPortUnreachableError"]  #583 (line in Coconut source)
