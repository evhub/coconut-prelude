#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43614fb9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Internal/Primitives.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Internal.Primitives: what processes do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import userError  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #12 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.CQueue import dequeue  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.CQueue import MatchOn  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Messaging import disconnect  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Messaging import sendCtrlMsg  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Messaging import sendMessage  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Messaging import tellNode  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import createMessage  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DidUnlink  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DidUnmonitor  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedReason  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Exit  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import GetInfo  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import GetNodeStats  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Identifier  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Kill  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Link  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import LocalPortSend  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import LocalProcess  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import LocalSend  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Message  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Monitor  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import MonitorRef  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NamedSend  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NCMsg  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeId  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeMonitorNotification  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import payloadToMessage  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import EncodedMessage  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessExitException  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessId  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessInfo  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessInfoNone  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessRegistrationException  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessTerminationException  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeStats  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ReceivePort  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Register  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import RegisterReply  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SayMessage  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SendPort  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SendPortId  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import UnencodedMessage  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Unlink  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Unmonitor  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import WhereIs  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import WhereIsReply  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import withProcess  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import fits  #61 (line in Coconut source)
from prelude.Control.Distributed.Static import Closure  #62 (line in Coconut source)
from prelude.Control.Distributed.Static import Static  #62 (line in Coconut source)
from prelude.Control.Distributed.Static import unclosure  #62 (line in Coconut source)
from prelude.Control.Distributed.Static import unstatic  #62 (line in Coconut source)
from prelude.Control.Exception import throwIO  #63 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #64 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #64 (line in Coconut source)
from prelude.Control.Monad.Catch import mask  #64 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #64 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #64 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #65 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #66 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #66 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #66 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #66 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #66 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #66 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #74 (line in Coconut source)
from prelude.typevars import TypeForm  #75 (line in Coconut source)


# Sending:


@_coconut_tco  #81 (line in Coconut source)
def send(them: ProcessId, x: T.Any) -> Process[Unit]:  #81 (line in Coconut source)
    """
    send :: Serializable a => ProcessId -> a -> Process ()
    -- messages from one process to another arrive in order. Once the connection
    --  to another node is lost, further ones don't, until reconnect(them)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_send_to)(them, createMessage(x))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #81 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def unsafeSend(them: ProcessId, x: T.Any) -> Process[Unit]:  #90 (line in Coconut source)
    """
    unsafeSend :: Serializable a => ProcessId -> a -> Process ()
    -- doesn't make sure that x can be sent, if they're on this node
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_send_to)(them, UnencodedMessage(x))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSend)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def forward(msg: Message, them: ProcessId) -> Process[Unit]:  #98 (line in Coconut source)
    """
    forward :: Message -> ProcessId -> Process ()
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_send_to)(them, msg)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forward)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _send_to(them: ProcessId, msg: Message) -> Process[Unit]:  #105 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda lproc: (  #105 (line in Coconut source)
        # (by way of the controller, so that it comes before the news that this process has ended)
        tellNode(lproc.processNode, NCMsg(lproc.processId, LocalSend(them, msg)))  #107 (line in Coconut source)
        if them.processNodeId == lproc.processNode.localNodeId  #108 (line in Coconut source)
        else sendMessage(lproc.processNode, lproc.processId, them, False, msg)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_to)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def usend(them: ProcessId, x: T.Any) -> Process[Unit]:  #113 (line in Coconut source)
    """
    usend :: Serializable a => ProcessId -> a -> Process ()
    -- connects again by itself, so messages can be missing between others
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(uforward)(createMessage(x), them)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usend)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def unsafeUSend(them: ProcessId, x: T.Any) -> Process[Unit]:  #121 (line in Coconut source)
    """
    unsafeUSend :: Serializable a => ProcessId -> a -> Process ()
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(uforward)(UnencodedMessage(x), them)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeUSend)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def uforward(msg: Message, them: ProcessId) -> Process[Unit]:  #128 (line in Coconut source)
    """
    uforward :: Message -> ProcessId -> Process ()
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda lproc: (  #132 (line in Coconut source)
        tellNode(lproc.processNode, NCMsg(lproc.processId, LocalSend(them, msg)))  #133 (line in Coconut source)
        if them.processNodeId == lproc.processNode.localNodeId  #134 (line in Coconut source)
        else sendMessage(  #135 (line in Coconut source)
            lproc.processNode, lproc.processNode.localNodeId, them, True, msg)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uforward)  #128 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def nsend(label: str, x: T.Any) -> Process[Unit]:  #141 (line in Coconut source)
    """
    nsend :: Serializable a => String -> a -> Process ()
    -- to whatever has a name on this node
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, NamedSend(label, createMessage(x)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nsend)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def unsafeNSend(label: str, x: T.Any) -> Process[Unit]:  #149 (line in Coconut source)
    """
    unsafeNSend :: Serializable a => String -> a -> Process ()
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, NamedSend(label, UnencodedMessage(x)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeNSend)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def nsendRemote(nid: NodeId, label: str, x: T.Any) -> Process[Unit]:  #156 (line in Coconut source)
    """
    nsendRemote :: Serializable a => NodeId -> String -> a -> Process ()
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(Just(nid), NamedSend(label, createMessage(x)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nsendRemote)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def unsafeNSendRemote(nid: NodeId, label: str, x: T.Any) -> Process[Unit]:  #163 (line in Coconut source)
    """
    unsafeNSendRemote :: Serializable a => NodeId -> String -> a -> Process ()
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(Just(nid), NamedSend(label, UnencodedMessage(x)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeNSendRemote)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def wrapMessage(x: T.Any) -> Message:  #170 (line in Coconut source)
    """
    wrapMessage :: Serializable a => a -> Message
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(createMessage)(x)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapMessage)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def unsafeWrapMessage(x: T.Any) -> Message:  #177 (line in Coconut source)
    """
    unsafeWrapMessage :: Serializable a => a -> Message
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(UnencodedMessage)(x)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeWrapMessage)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def reconnect(them: ProcessId) -> Process[Unit]:  #184 (line in Coconut source)
    """
    reconnect :: ProcessId -> Process ()
    -- so that messages can get to them again, though some may be lost
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda lproc: disconnect(lproc.processNode, lproc.processId, them))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reconnect)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def reconnectPort(port: SendPort[T.Any]) -> Process[Unit]:  #192 (line in Coconut source)
    """
    reconnectPort :: SendPort a -> Process ()
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda lproc: disconnect(lproc.processNode, lproc.processId, port.sendPortId))  #196 (line in Coconut source)


# Receiving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reconnectPort)  #192 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #208 (line in Coconut source)
if TYPE_CHECKING:  #202 (line in Coconut source)
    class _coconut_data_fields_Match(_coconut.typing.Tuple['MatchOn[Process[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #202 (line in Coconut source)
        __match_args__ = ('matchOn',)  #202 (line in Coconut source)
        def __new__(cls, matchOn: 'MatchOn[Process[_coconut_typevar_A_0]]'):  #202 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #202 (line in Coconut source)
        @_coconut.property  #202 (line in Coconut source)
        def matchOn(self) -> 'MatchOn[Process[_coconut_typevar_A_0]]':  #202 (line in Coconut source)
            raise _coconut.NotImplementedError()  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    class _coconut_data_fields_Match(_coconut.NamedTuple("Match", [("matchOn", 'MatchOn[Process[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #202 (line in Coconut source)
        __slots__ = ()  #202 (line in Coconut source)
class Match(_coconut_data_fields_Match[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #202 (line in Coconut source)
    """
    newtype Match b
    -- messages that a process wants, and what it does with one
    """  #206 (line in Coconut source)

    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('matchOn',)  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        matchOn: MatchOn[Process[_coconut_typevar_A_0]]  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchOn,) = _coconut.data_field_getters(1)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)

    @_coconut_tco  #208 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Match[_coconut_typevar_B_0]:  #208 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(  #208 (line in Coconut source)
            self.matchOn, _coconut.operator.methodcaller("__fmap__", func))  #209 (line in Coconut source)


    def __repr__(self) -> str:  #212 (line in Coconut source)
        return "<Match>"  #212 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchOn',))  #212 (line in Coconut source)

if TYPE_CHECKING:  #215 (line in Coconut source)
    def _mapped(on: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Match[T.Any]:  #215 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(STM, _coconut.typing.cast(STM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        if _coconut.is_instance(on, _coconut_case_instance_0):  #217 (line in Coconut source)
            stm = on  #217 (line in Coconut source)
            return Match(stm.__fmap__(func))  #217 (line in Coconut source)
        want = on  #218 (line in Coconut source)
        return Match(lambda msg: want(msg).__fmap__(func))  #218 (line in Coconut source)


else:  #215 (line in Coconut source)
    @_coconut_match_params('1 on, func', {"on": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'Match[T.Any]'})  #215 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
        if not _coconut_match_check_0:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("stm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stm")  #217 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #217 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, STM):  #217 (line in Coconut source)
                    _coconut_match_set_name_stm = _coconut_match_temp_0  #217 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                stm = _coconut_match_set_name_stm  #217 (line in Coconut source)
                func = _coconut_match_set_name_func  #217 (line in Coconut source)

                return Match(stm.__fmap__(func))  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("want" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("want")  #218 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #218 (line in Coconut source)
                _coconut_match_set_name_want = _coconut_match_temp_2  #218 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                want = _coconut_match_set_name_want  #218 (line in Coconut source)
                func = _coconut_match_set_name_func  #218 (line in Coconut source)

                return Match(lambda msg: want(msg).__fmap__(func))  #218 (line in Coconut source)



        if _coconut_match_check_0 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def receiveWait(matches: _coconut.typing.Sequence[Match[_coconut_typevar_A_1]]) -> Process[_coconut_typevar_A_1]:  #221 (line in Coconut source)
    """
    receiveWait :: [Match b] -> Process b
    -- the first message that one of these wants, and leaves others where they are
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(withProcess(lambda lproc: dequeue(lproc, nothing, [m.matchOn for m in matches])).__bind__)(  #226 (line in Coconut source)
        lambda found: T.cast(Just[Process[_coconut_typevar_A_1]], found).x)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveWait)  #221 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def receiveTimeout(us: int, matches: _coconut.typing.Sequence[Match[_coconut_typevar_A_2]]) -> Process[Maybe[_coconut_typevar_A_2]]:  #231 (line in Coconut source)
    """
    receiveTimeout :: Int -> [Match b] -> Process (Maybe b)
    -- waits for some microseconds at most. With 0, looks at what's there already
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(withProcess(lambda lproc: dequeue(lproc, Just(us), [m.matchOn for m in matches])).__bind__)(  #236 (line in Coconut source)
        lambda found: found.x.__fmap__(Just) if (isinstance)(found, Just) else Process.__pure__(  #237 (line in Coconut source)
            nothing))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveTimeout)  #231 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def expect(tp: TypeForm[_coconut_typevar_A_3]) -> Process[_coconut_typevar_A_3]:  #243 (line in Coconut source)
    """
    expect :: Serializable a => Process a
    -- the next message of some type
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait)([match(tp, pure),])  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expect)  #243 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def expectTimeout(us: int, tp: TypeForm[_coconut_typevar_A_4]) -> Process[Maybe[_coconut_typevar_A_4]]:  #251 (line in Coconut source)
    """
    expectTimeout :: Serializable a => Int -> Process (Maybe a)
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(receiveTimeout)(us, [match(tp, pure),])  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectTimeout)  #251 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def match(tp: TypeForm[_coconut_typevar_A_5], handler: _coconut.typing.Callable[[_coconut_typevar_A_5], Process[_coconut_typevar_B_1]]) -> Match[_coconut_typevar_B_1]:  #258 (line in Coconut source)
    """
    match :: Serializable a => (a -> Process b) -> Match b
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(matchIf)(tp, const(True), handler)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #258 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #265 (line in Coconut source)

def matchIf(  #265 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #266 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_A_6], bool],  #267 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_6], Process[_coconut_typevar_B_2]]  #268 (line in Coconut source)
    ) -> Match[_coconut_typevar_B_2]:  #269 (line in Coconut source)
    """
    matchIf :: Serializable a => (a -> Bool) -> (a -> Process b) -> Match b
    """  #272 (line in Coconut source)
    return Match(lambda msg: _payload(tp, msg).__bind__(  #273 (line in Coconut source)
        lambda x: Just(_resolved(handler(x))) if cond(x) else nothing))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchIf)  #265 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _resolved(proc: T.Any) -> T.Any:  #278 (line in Coconut source)
    return _coconut_tail_call_of(Process.resolve)(proc)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #278 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #281 (line in Coconut source)

def matchAny(handler: _coconut.typing.Callable[[Message], Process[_coconut_typevar_B_3]]) -> Match[_coconut_typevar_B_3]:  #281 (line in Coconut source)
    """
    matchAny :: (Message -> Process b) -> Match b
    """  #284 (line in Coconut source)
    return Match(lambda msg: Just(_resolved(handler(msg))))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #281 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #288 (line in Coconut source)

def matchAnyIf(  #288 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #289 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_A_7], bool],  #290 (line in Coconut source)
    handler: _coconut.typing.Callable[[Message], Process[_coconut_typevar_B_4]]  #291 (line in Coconut source)
    ) -> Match[_coconut_typevar_B_4]:  #292 (line in Coconut source)
    """
    matchAnyIf :: Serializable a => (a -> Bool) -> (Message -> Process b) -> Match b
    """  #295 (line in Coconut source)
    return Match(lambda msg: _payload(tp, msg).__bind__(  #296 (line in Coconut source)
        lambda x: Just(_resolved(handler(msg))) if cond(x) else nothing))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAnyIf)  #288 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def matchMessage(handler: _coconut.typing.Callable[[Message], Process[Message]]) -> Match[Message]:  #301 (line in Coconut source)
    """
    matchMessage :: (Message -> Process Message) -> Match Message
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(matchAny)(handler)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchMessage)  #301 (line in Coconut source)


def matchMessageIf(  #308 (line in Coconut source)
    cond: _coconut.typing.Callable[[Message], bool],  #309 (line in Coconut source)
    handler: _coconut.typing.Callable[[Message], Process[Message]]  #310 (line in Coconut source)
    ) -> Match[Message]:  #311 (line in Coconut source)
    """
    matchMessageIf :: (Message -> Bool) -> (Message -> Process Message) -> Match Message
    """  #314 (line in Coconut source)
    return Match(lambda msg: Just(_resolved(handler(msg))) if cond(msg) else nothing)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchMessageIf)  #308 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def matchUnknown(proc: Process[_coconut_typevar_B_5]) -> Match[_coconut_typevar_B_5]:  #318 (line in Coconut source)
    """
    matchUnknown :: Process b -> Match b
    -- any message, which is thrown away
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(matchAny)(const(proc))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchUnknown)  #318 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #326 (line in Coconut source)

def matchSTM(stm: STM[_coconut_typevar_A_8], handler: _coconut.typing.Callable[[_coconut_typevar_A_8], Process[_coconut_typevar_B_6]]) -> Match[_coconut_typevar_B_6]:  #326 (line in Coconut source)
    """
    matchSTM :: STM a -> (a -> Process b) -> Match b
    """  #329 (line in Coconut source)
    return Match(stm.__fmap__(_coconut_base_compose(handler, (_resolved, 0, False))))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchSTM)  #326 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #333 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def matchChan(port: ReceivePort[_coconut_typevar_A_9], handler: _coconut.typing.Callable[[_coconut_typevar_A_9], Process[_coconut_typevar_B_7]]) -> Match[_coconut_typevar_B_7]:  #333 (line in Coconut source)
    """
    matchChan :: ReceivePort a -> (a -> Process b) -> Match b
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(matchSTM)(port.receiveSTM, handler)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchChan)  #333 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def _read(msg: Message) -> Maybe[T.Any]:  #340 (line in Coconut source)
        """What's in a message, which can be read now if it couldn't be when it came."""  #340 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #340 (line in Coconut source)
            if _coconut.isinstance(msg, _coconut.unhandled_data_type(UnencodedMessage, 1)[0] or UnencodedMessage) or _coconut.isinstance(msg, _coconut.unhandled_data_type(EncodedMessage, 1)[0] or EncodedMessage):  #340 (line in Coconut source)
                pass  #340 (line in Coconut source)
            else:  #340 (line in Coconut source)
                _coconut.match_must_be_total(msg)  #340 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, UnencodedMessage, 'UnencodedMessage', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EncodedMessage, 'EncodedMessage', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        if _coconut.isinstance(msg, UnencodedMessage):  #343 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(UnencodedMessage)(msg))[0]  #343 (line in Coconut source)
            return Just(x)  #343 (line in Coconut source)
        if _coconut.isinstance(msg, EncodedMessage):  #344 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(EncodedMessage)(msg))[0]  #344 (line in Coconut source)
            _coconut_where_again_0 = payloadToMessage(bs)  #349 (line in Coconut source)


            return (Just(_coconut_where_again_0.messagePayload)  #345 (line in Coconut source)
                if (isinstance)(_coconut_where_again_0, UnencodedMessage)  #346 (line in Coconut source)
                else nothing)  #347 (line in Coconut source)

        raise _coconut.NotImplementedError  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('1 msg', {"msg": 'Message', "return": 'Maybe[T.Any]'})  #340 (line in Coconut source)
    def _read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)
        """What's in a message, which can be read now if it couldn't be when it came."""  #340 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        if not _coconut_match_check_1:  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, UnencodedMessage if TYPE_CHECKING or _coconut_type(UnencodedMessage) is _coconut_type else _coconut_checkable(UnencodedMessage)):  #343 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, UnencodedMessage, 'UnencodedMessage', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_1 = True  #343 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #343 (line in Coconut source)
                        _coconut_match_check_1 = None  #343 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, UnencodedMessage, 'UnencodedMessage', 1, ())  #343 (line in Coconut source)
            if _coconut_match_check_1:  #343 (line in Coconut source)
                x = _coconut_match_set_name_x  #343 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #343 (line in Coconut source)

        if not _coconut_match_check_1:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, EncodedMessage if TYPE_CHECKING or _coconut_type(EncodedMessage) is _coconut_type else _coconut_checkable(EncodedMessage)):  #344 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, EncodedMessage, 'EncodedMessage', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_7[0]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_1 = True  #344 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #344 (line in Coconut source)
                        _coconut_match_check_1 = None  #344 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, EncodedMessage, 'EncodedMessage', 1, ())  #344 (line in Coconut source)
            if _coconut_match_check_1:  #344 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #344 (line in Coconut source)

                _coconut_where_again_0 = payloadToMessage(bs)  #349 (line in Coconut source)


                if (isinstance)(_coconut_where_again_0, UnencodedMessage):  #346 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_coconut_where_again_0.messagePayload)  #345 (line in Coconut source)
                return nothing  #347 (line in Coconut source)


        if not _coconut_match_check_1:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #340 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def _payload(tp: TypeForm[_coconut_typevar_A_10], msg: Message) -> Maybe[_coconut_typevar_A_10]:  #352 (line in Coconut source)
    return _coconut_tail_call_of(_read(msg).__bind__)(lambda x: Just(x) if fits(tp, x) else nothing)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_payload)  #352 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def unwrapMessage(tp: TypeForm[_coconut_typevar_A_11], msg: Message) -> Maybe[_coconut_typevar_A_11]:  #356 (line in Coconut source)
    """
    unwrapMessage :: (Monad m, Serializable a) => Message -> m (Maybe a)
    -- what's in a message, if it's of some type
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_payload)(tp, msg)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapMessage)  #356 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def handleMessage(  #364 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12],  #365 (line in Coconut source)
    msg: Message,  #366 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_12], Process[_coconut_typevar_B_8]]  #367 (line in Coconut source)
    ) -> Process[Maybe[_coconut_typevar_B_8]]:  #368 (line in Coconut source)
    """
    handleMessage :: (Monad m, Serializable a) => Message -> (a -> m b) -> m (Maybe b)
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(handleMessageIf)(tp, msg, const(True), handler)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleMessage)  #364 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def handleMessageIf(  #375 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13],  #376 (line in Coconut source)
    msg: Message,  #377 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_A_13], bool],  #378 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_13], Process[_coconut_typevar_B_9]]  #379 (line in Coconut source)
    ) -> Process[Maybe[_coconut_typevar_B_9]]:  #380 (line in Coconut source)
    """
    handleMessageIf :: (Monad m, Serializable a) => Message -> (a -> Bool) -> (a -> m b) -> m (Maybe b)
    """  #383 (line in Coconut source)
    _coconut_where_found_0 = _payload(tp, msg)  #387 (line in Coconut source)


    if not (isinstance)(_coconut_where_found_0, Just) or not cond(_coconut_where_found_0.x):  #384 (line in Coconut source)
        return _coconut_tail_call_of(Process.__pure__)(nothing)  #384 (line in Coconut source)
    return _coconut_tail_call_of(_resolved(handler(_coconut_where_found_0.x)).__fmap__)(Just)  #385 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleMessageIf)  #375 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def handleMessage_(  #390 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14],  #391 (line in Coconut source)
    msg: Message,  #392 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_14], Process[Unit]]  #393 (line in Coconut source)
    ) -> Process[Unit]:  #394 (line in Coconut source)
    """
    handleMessage_ :: (Monad m, Serializable a) => Message -> (a -> m ()) -> m ()
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(handleMessage(tp, msg, handler).__fmap__)(const(()))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleMessage_)  #390 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def handleMessageIf_(  #401 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_15],  #402 (line in Coconut source)
    msg: Message,  #403 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_A_15], bool],  #404 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_15], Process[Unit]]  #405 (line in Coconut source)
    ) -> Process[Unit]:  #406 (line in Coconut source)
    """
    handleMessageIf_ :: (Monad m, Serializable a) => Message -> (a -> Bool) -> (a -> m ()) -> m ()
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(handleMessageIf(tp, msg, cond, handler).__fmap__)(const(()))  #410 (line in Coconut source)


# Passing messages on:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleMessageIf_)  #401 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def delegate(them: ProcessId, cond: _coconut.typing.Callable[[Message], bool]) -> Process[T.Any]:  #416 (line in Coconut source)
    """
    delegate :: ProcessId -> (Message -> Bool) -> Process ()
    -- forwards some messages, and throws the others away, forever
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait([matchAny(lambda msg: forward(msg, them) if cond(msg) else pure(())),]).__bind__)(  #421 (line in Coconut source)
        lambda _: delegate(them, cond))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delegate)  #416 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def relay(them: ProcessId) -> Process[T.Any]:  #426 (line in Coconut source)
    """
    relay :: ProcessId -> Process ()
    -- forwards every message, forever
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(delegate)(them, const(True))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relay)  #426 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #434 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def proxy(  #434 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_16],  #435 (line in Coconut source)
    them: ProcessId,  #436 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_A_16], Process[bool]]  #437 (line in Coconut source)
    ) -> Process[T.Any]:  #438 (line in Coconut source)
    """
    proxy :: Serializable a => ProcessId -> (a -> Process Bool) -> Process ()
    -- forwards messages of some type for which the action gives True, and
    --  throws the others away, forever
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait([  #444 (line in Coconut source)
        matchAny(lambda msg: handleMessage(tp, msg, cond).__bind__(  #445 (line in Coconut source)
            lambda yes: forward(msg, them) if yes == Just(True) else pure(()))),  #446 (line in Coconut source)
        ]).__bind__)(lambda _: proxy(tp, them, cond))  #448 (line in Coconut source)


# Channels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proxy)  #434 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def newChan(tp: TypeForm[_coconut_typevar_A_17]) -> Process[(_coconut.typing.Tuple[SendPort[_coconut_typevar_A_17], ReceivePort[_coconut_typevar_A_17]])]:  #454 (line in Coconut source)
    """
    newChan :: Serializable a => Process (SendPort a, ReceivePort a)
    -- one that carries things of only one type. The SendPort can be sent to others
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(_new_chan)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newChan)  #454 (line in Coconut source)


@do  #462 (line in Coconut source)
@_coconut_lazy_annotated  #463 (line in Coconut source)
async def _new_chan(lproc: LocalProcess) -> IO[(_coconut.typing.Tuple[SendPort[T.Any], ReceivePort[T.Any]])]:  #463 (line in Coconut source)
    queue = await atomically(newTQueue)  #464 (line in Coconut source)
    number = await _next_number(lproc)  #465 (line in Coconut source)
    # (once nothing can read from it, nothing needs to be sent there)
    lproc.processChannels[number] = queue.back  # NOQA (only this process adds to it)  #467 (line in Coconut source)
    return pure(  #468 (line in Coconut source)
        (SendPort(SendPortId(lproc.processId, number)), ReceivePort(readTQueue(queue))))  #469 (line in Coconut source)



@_coconut_tco  #473 (line in Coconut source)
def _next_number(lproc: LocalProcess) -> IO[int]:  #473 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(readTVar(lproc.processCounter).__bind__(  #474 (line in Coconut source)
        lambda n: writeTVar(lproc.processCounter, n + 1).__fmap__(const(n + 1))))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_number)  #473 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #479 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def sendChan(port: SendPort[_coconut_typevar_A_18], x: _coconut_typevar_A_18) -> Process[Unit]:  #479 (line in Coconut source)
    """
    sendChan :: Serializable a => SendPort a -> a -> Process ()
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(_send_chan)(port, createMessage(x))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendChan)  #479 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #489 (line in Coconut source)
def unsafeSendChan(port: SendPort[_coconut_typevar_A_19], x: _coconut_typevar_A_19) -> Process[Unit]:  #486 (line in Coconut source)
    """
    unsafeSendChan :: Serializable a => SendPort a -> a -> Process ()
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(_send_chan)(port, UnencodedMessage(x))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSendChan)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def _send_chan(port: SendPort[T.Any], msg: Message) -> Process[Unit]:  #493 (line in Coconut source)
    _coconut_where_cid_0 = port.sendPortId  #499 (line in Coconut source)


    return _coconut_tail_call_of(withProcess)(lambda lproc: (  #494 (line in Coconut source)
        tellNode(lproc.processNode, NCMsg(lproc.processId, LocalPortSend(_coconut_where_cid_0, msg)))  #495 (line in Coconut source)
        if _coconut_where_cid_0.sendPortProcessId.processNodeId == lproc.processNode.localNodeId  #496 (line in Coconut source)
        else sendMessage(lproc.processNode, lproc.processId, _coconut_where_cid_0, False, msg)))  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_chan)  #493 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #502 (line in Coconut source)

@_coconut_tco  #505 (line in Coconut source)
def receiveChan(port: ReceivePort[_coconut_typevar_A_20]) -> Process[_coconut_typevar_A_20]:  #502 (line in Coconut source)
    """
    receiveChan :: Serializable a => ReceivePort a -> Process a
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(const(atomically(port.receiveSTM)))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveChan)  #502 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #509 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def receiveChanTimeout(us: int, port: ReceivePort[_coconut_typevar_A_21]) -> Process[Maybe[_coconut_typevar_A_21]]:  #509 (line in Coconut source)
    """
    receiveChanTimeout :: Serializable a => Int -> ReceivePort a -> Process (Maybe a)
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(receiveTimeout)(us, [matchChan(port, pure),])  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveChanTimeout)  #509 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #521 (line in Coconut source)
def mergePortsBiased(ports: _coconut.typing.Sequence[ReceivePort[_coconut_typevar_A_22]]) -> Process[ReceivePort[_coconut_typevar_A_22]]:  #516 (line in Coconut source)
    """
    mergePortsBiased :: Serializable a => [ReceivePort a] -> Process (ReceivePort a)
    -- one that receives from any of them, and from the first of those that
    --  have something
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(_either_of(ports))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergePortsBiased)  #516 (line in Coconut source)


def _either_of(ports: _coconut.typing.Sequence[ReceivePort[T.Any]]) -> ReceivePort[T.Any]:  #525 (line in Coconut source)
    return reduce((lambda x, y: x.__alt__(y)), ports, ReceivePort.__empty__())  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_of)  #525 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #529 (line in Coconut source)

@_coconut_tco  #533 (line in Coconut source)
def mergePortsRR(ports: _coconut.typing.Sequence[ReceivePort[_coconut_typevar_A_23]]) -> Process[ReceivePort[_coconut_typevar_A_23]]:  #529 (line in Coconut source)
    """
    mergePortsRR :: Serializable a => [ReceivePort a] -> Process (ReceivePort a)
    -- one that gives each of them its turn
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda _: newTVarIO(0).__fmap__(lambda turn: ReceivePort(readTVar(turn).__bind__(  #534 (line in Coconut source)
        lambda n: _either_of([  #535 (line in Coconut source)
            port.__bind__(_coconut_partial(_with_next_turn, turn, (i + 1) % len(ports)))  #536 (line in Coconut source)
            for i, port in [*enumerate(ports),][n:] + [*enumerate(ports),][:n]  #537 (line in Coconut source)
        ]).receiveSTM))))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergePortsRR)  #529 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #542 (line in Coconut source)

@_coconut_tco  #543 (line in Coconut source)
def _with_next_turn(turn: TVar[int], n: int, x: _coconut_typevar_A_24) -> ReceivePort[_coconut_typevar_A_24]:  #542 (line in Coconut source)
    return _coconut_tail_call_of(ReceivePort)(writeTVar(turn, n).__fmap__(const(x)))  #543 (line in Coconut source)


# Ending processes:


#: terminate :: Process a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_next_turn)  #542 (line in Coconut source)


terminate: Process[T.Any] = withProcess(lambda _: throwIO(ProcessTerminationException()))  #550 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #550 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def die(reason: T.Any) -> Process[T.Any]:  #553 (line in Coconut source)
    """
    die :: Serializable a => a -> Process b
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(  #557 (line in Coconut source)
        lambda lproc: throwIO(ProcessExitException(lproc.processId, createMessage(reason))))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(die)  #553 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def kill(them: ProcessId, reason: str) -> Process[Unit]:  #562 (line in Coconut source)
    """
    kill :: ProcessId -> String -> Process ()
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, Kill(them, reason))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kill)  #562 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def exit(them: ProcessId, reason: T.Any) -> Process[Unit]:  #569 (line in Coconut source)
    """
    exit :: Serializable a => ProcessId -> a -> Process ()
    -- asks a process to end, which it does unless it catches that
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, Exit(them, createMessage(reason)))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exit)  #569 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #577 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #577 (line in Coconut source)

@_coconut_tco  #584 (line in Coconut source)
def catchExit(  #577 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_25],  #578 (line in Coconut source)
    action: Process[_coconut_typevar_B_10],  #579 (line in Coconut source)
    handler: _coconut.typing.Callable[[ProcessId, _coconut_typevar_A_25], Process[_coconut_typevar_B_10]]  #580 (line in Coconut source)
    ) -> Process[_coconut_typevar_B_10]:  #581 (line in Coconut source)
    """
    catchExit :: (Show a, Serializable a) => Process b -> (ProcessId -> a -> Process b) -> Process b
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(catchesExit)(action, [lambda them, msg: handleMessage(tp, msg, _coconut_partial(handler, them)),])  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchExit)  #577 (line in Coconut source)


_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #594 (line in Coconut source)
def catchesExit(  #588 (line in Coconut source)
    action: Process[_coconut_typevar_B_11],  #589 (line in Coconut source)
    handlers: _coconut.typing.Sequence[(_coconut.typing.Callable[[ProcessId, Message], Process[Maybe[_coconut_typevar_B_11]]])]  #590 (line in Coconut source)
    ) -> Process[_coconut_typevar_B_11]:  #591 (line in Coconut source)
    """
    catchesExit :: Process b -> [ProcessId -> Message -> Process (Maybe b)] -> Process b
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, _coconut_partial(_handle_exit, list(handlers)))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchesExit)  #588 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def _handle_exit(handlers: T.List[T.Any], exc: ProcessExitException) -> Process[T.Any]:  #598 (line in Coconut source)
    return _coconut_tail_call_of(_try_handlers)(handlers, exc)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_exit)  #598 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def _try_handlers(handlers: T.List[T.Any], exc: ProcessExitException) -> Process[T.Any]:  #602 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((handlers,)))  #604 (line in Coconut source)
        if _coconut.isinstance(handlers, _coconut.abc.Sequence) and _coconut.len(handlers) == 0:  #604 (line in Coconut source)
            return withProcess(const(throwIO(exc)))  #604 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((handlers,)))  #605 (line in Coconut source)
        if _coconut.isinstance(handlers, _coconut.abc.Sequence) and _coconut.len(handlers) >= 1:  #605 (line in Coconut source)
            handler = handlers[0]  # pyright: ignore[reportGeneralTypeIssues]  #605 (line in Coconut source)
            rest = _coconut.list(handlers)[1:]  #605 (line in Coconut source)
            return _resolved(handler(exc.sender, exc.message)).__bind__(  #605 (line in Coconut source)
                lambda found: pure(found.x) if (isinstance)(found, Just) else _try_handlers(rest, exc))  #606 (line in Coconut source)


        # Watching others:


        raise _coconut.NotImplementedError  #602 (line in Coconut source)
else:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    @_coconut_match_params('1 handlers, exc', {"handlers": 'T.List[T.Any]', "exc": 'ProcessExitException', "return": 'Process[T.Any]'})  #602 (line in Coconut source)
    def _try_handlers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #602 (line in Coconut source)
        if not _coconut_match_check_2:  #604 (line in Coconut source)
            if not TYPE_CHECKING:  #604 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #604 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #604 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #604 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("exc" in _coconut_match_kwargs)):  #604 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #604 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("exc")  #604 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #604 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_9  #604 (line in Coconut source)
                        if not _coconut_match_kwargs:  #604 (line in Coconut source)
                            _coconut_match_check_2 = True  #604 (line in Coconut source)
                if _coconut_match_check_2:  #604 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #604 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #604 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], exc)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #604 (line in Coconut source)

                    return _coconut_tail_call_of(withProcess)(const(throwIO(exc)))  #604 (line in Coconut source)

        if not _coconut_match_check_2:  #605 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #605 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #605 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("exc" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #605 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("exc")  #605 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) >= 1):  #605 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_10[0]  #605 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_11  #605 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_10)[1:]  #605 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_2 = True  #605 (line in Coconut source)
                if _coconut_match_check_2:  #605 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #605 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #605 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #605 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #605 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([handler] + rest, exc)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #605 (line in Coconut source)

                    return _coconut_tail_call_of(_resolved(handler(exc.sender, exc.message)).__bind__)(  #605 (line in Coconut source)
                        lambda found: pure(found.x) if (isinstance)(found, Just) else _try_handlers(rest, exc))  #606 (line in Coconut source)






        if _coconut_match_check_2 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _try_handlers', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




@_coconut_tco  #613 (line in Coconut source)
def link(them: ProcessId) -> Process[Unit]:  #613 (line in Coconut source)
    """
    link :: ProcessId -> Process ()
    -- if they end, this process gets a ProcessLinkException, even if they end
    --  normally (but not the other way around)
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, Link(them))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #613 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def linkNode(nid: NodeId) -> Process[Unit]:  #622 (line in Coconut source)
    """
    linkNode :: NodeId -> Process ()
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, Link(nid))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkNode)  #622 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def linkPort(port: SendPort[T.Any]) -> Process[Unit]:  #629 (line in Coconut source)
    """
    linkPort :: SendPort a -> Process ()
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, Link(port.sendPortId))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkPort)  #629 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def _unlink(them: Identifier) -> Process[Unit]:  #636 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg(nothing, Unlink(them)).__bind__)(lambda _: receiveWait([  #637 (line in Coconut source)
        matchIf(DidUnlink, lambda did: did.ident == them, lambda _: pure(())),]))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlink)  #636 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def unlink(them: ProcessId) -> Process[Unit]:  #642 (line in Coconut source)
    """
    unlink :: ProcessId -> Process ()
    -- once this is done, there won't be an exception any more
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of(_unlink)(them)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlink)  #642 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def unlinkNode(nid: NodeId) -> Process[Unit]:  #650 (line in Coconut source)
    """
    unlinkNode :: NodeId -> Process ()
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(_unlink)(nid)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlinkNode)  #650 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def unlinkPort(port: SendPort[T.Any]) -> Process[Unit]:  #657 (line in Coconut source)
    """
    unlinkPort :: SendPort a -> Process ()
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(_unlink)(port.sendPortId)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlinkPort)  #657 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def _monitor(them: Identifier) -> Process[MonitorRef]:  #664 (line in Coconut source)
    return _coconut_tail_call_of(withProcess(_next_number).__bind__)(lambda n: (  #665 (line in Coconut source)
        sendCtrlMsg(nothing, Monitor(MonitorRef(them, n))).__fmap__(  #666 (line in Coconut source)
            const(MonitorRef(them, n)))))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monitor)  #664 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def monitor(them: ProcessId) -> Process[MonitorRef]:  #672 (line in Coconut source)
    """
    monitor :: ProcessId -> Process MonitorRef
    -- when they end, this process gets a ProcessMonitorNotification
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(_monitor)(them)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitor)  #672 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def monitorNode(nid: NodeId) -> Process[MonitorRef]:  #680 (line in Coconut source)
    """
    monitorNode :: NodeId -> Process MonitorRef
    -- a NodeMonitorNotification, when it can't be reached any more
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(_monitor)(nid)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitorNode)  #680 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def monitorPort(port: SendPort[T.Any]) -> Process[MonitorRef]:  #688 (line in Coconut source)
    """
    monitorPort :: Serializable a => SendPort a -> Process MonitorRef
    -- a PortMonitorNotification
    """  #692 (line in Coconut source)
    return _coconut_tail_call_of(_monitor)(port.sendPortId)  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitorPort)  #688 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def unmonitorAsync(ref: MonitorRef) -> Process[Unit]:  #696 (line in Coconut source)
    """
    unmonitorAsync :: MonitorRef -> Process ()
    -- a DidUnmonitor says when that's been done
    """  #700 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(nothing, Unmonitor(ref))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unmonitorAsync)  #696 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def unmonitor(ref: MonitorRef) -> Process[Unit]:  #704 (line in Coconut source)
    """
    unmonitor :: MonitorRef -> Process ()
    -- once this is done, there won't be a notification, unless there is already
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(unmonitorAsync(ref).__bind__)(lambda _: receiveWait([  #709 (line in Coconut source)
        matchIf(DidUnmonitor, lambda did: did.ref == ref, lambda _: pure(())),]))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unmonitor)  #704 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #714 (line in Coconut source)

@_coconut_tco  #717 (line in Coconut source)
def withMonitor(them: ProcessId, use: _coconut.typing.Callable[[MonitorRef], Process[_coconut_typevar_A_26]]) -> Process[_coconut_typevar_A_26]:  #714 (line in Coconut source)
    """
    withMonitor :: ProcessId -> (MonitorRef -> Process a) -> Process a
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(monitor(them), unmonitor, use)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMonitor)  #714 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #721 (line in Coconut source)

@_coconut_tco  #724 (line in Coconut source)
def withMonitor_(them: ProcessId, action: Process[_coconut_typevar_A_27]) -> Process[_coconut_typevar_A_27]:  #721 (line in Coconut source)
    """
    withMonitor_ :: ProcessId -> Process a -> Process a
    """  #724 (line in Coconut source)
    return _coconut_tail_call_of(withMonitor)(them, const(action))  #725 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMonitor_)  #721 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def _registering(label: str, pid: Maybe[ProcessId], force: bool) -> Process[Unit]:  #731 (line in Coconut source)
    return _coconut_tail_call_of(getSelfNode.__bind__(  #732 (line in Coconut source)
        lambda nid: sendCtrlMsg(nothing, Register(label, nid, pid, force))  #733 (line in Coconut source)
        ).__bind__)(lambda _: receiveWait([  #734 (line in Coconut source)
        matchIf(RegisterReply, lambda reply: reply.label == label, lambda reply: (  #735 (line in Coconut source)
            pure(()) if reply.ok  #736 (line in Coconut source)
            else withProcess(  #737 (line in Coconut source)
                const(throwIO(ProcessRegistrationException(label, reply.pid)))))),]))  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_registering)  #731 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def register(label: str, pid: ProcessId) -> Process[Unit]:  #744 (line in Coconut source)
    """
    register :: String -> ProcessId -> Process ()
    -- gives a process a name on this node, that nothing else has yet (or else,
    --  there's a ProcessRegistrationException)
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(_registering)(label, Just(pid), False)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #744 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def reregister(label: str, pid: ProcessId) -> Process[Unit]:  #753 (line in Coconut source)
    """
    reregister :: String -> ProcessId -> Process ()
    -- one that something has already
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(_registering)(label, Just(pid), True)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reregister)  #753 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def unregister(label: str) -> Process[Unit]:  #761 (line in Coconut source)
    """
    unregister :: String -> Process ()
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(_registering)(label, nothing, False)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unregister)  #761 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def registerRemoteAsync(nid: NodeId, label: str, pid: ProcessId) -> Process[Unit]:  #768 (line in Coconut source)
    """
    registerRemoteAsync :: NodeId -> String -> ProcessId -> Process ()
    -- on another node, which sends a RegisterReply
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(Just(nid), Register(label, nid, Just(pid), False))  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerRemoteAsync)  #768 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def reregisterRemoteAsync(nid: NodeId, label: str, pid: ProcessId) -> Process[Unit]:  #776 (line in Coconut source)
    """
    reregisterRemoteAsync :: NodeId -> String -> ProcessId -> Process ()
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(Just(nid), Register(label, nid, Just(pid), True))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reregisterRemoteAsync)  #776 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def unregisterRemoteAsync(nid: NodeId, label: str) -> Process[Unit]:  #783 (line in Coconut source)
    """
    unregisterRemoteAsync :: NodeId -> String -> Process ()
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(Just(nid), Register(label, nid, nothing, False))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unregisterRemoteAsync)  #783 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def whereis(label: str) -> Process[Maybe[ProcessId]]:  #790 (line in Coconut source)
    """
    whereis :: String -> Process (Maybe ProcessId)
    """  #793 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg(nothing, WhereIs(label)).__bind__)(lambda _: receiveWait([  #794 (line in Coconut source)
        matchIf(WhereIsReply, lambda reply: reply.label == label, lambda reply: pure(reply.pid)),]))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whereis)  #790 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def whereisRemoteAsync(nid: NodeId, label: str) -> Process[Unit]:  #799 (line in Coconut source)
    """
    whereisRemoteAsync :: NodeId -> String -> Process ()
    -- asks another node, which sends a WhereIsReply
    """  #803 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg)(Just(nid), WhereIs(label))  #804 (line in Coconut source)


# Questions:


#: getSelfPid :: Process ProcessId
if not TYPE_CHECKING: _coconut_lazy_annotate_def(whereisRemoteAsync)  #799 (line in Coconut source)


getSelfPid: Process[ProcessId] = withProcess(lambda lproc: pure(lproc.processId))  #811 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #811 (line in Coconut source)

#: getSelfNode :: Process NodeId
getSelfNode: Process[NodeId] = withProcess(lambda lproc: pure(lproc.processNode.localNodeId))  #814 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #814 (line in Coconut source)


@_coconut_tco  #817 (line in Coconut source)
def getProcessInfo(pid: ProcessId) -> Process[Maybe[ProcessInfo]]:  #817 (line in Coconut source)
    """
    getProcessInfo :: ProcessId -> Process (Maybe ProcessInfo)
    """  #820 (line in Coconut source)
    return _coconut_tail_call_of(sendCtrlMsg(nothing, GetInfo(pid)).__bind__)(lambda _: receiveWait([  #821 (line in Coconut source)
        match(ProcessInfo, lambda info: pure(Just(info))),  #822 (line in Coconut source)
        match(ProcessInfoNone, lambda _: pure(nothing))]))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessInfo)  #817 (line in Coconut source)


@do  #827 (line in Coconut source)
@_coconut_lazy_annotated  #828 (line in Coconut source)
async def getNodeStats(nid: NodeId) -> Process[Either[DiedReason, NodeStats]]:  #828 (line in Coconut source)
    """
    getNodeStats :: NodeId -> Process (Either DiedReason NodeStats)
    """  #831 (line in Coconut source)
    ref = await monitorNode(nid)  #832 (line in Coconut source)
    await sendCtrlMsg(nothing, GetNodeStats(nid))  #833 (line in Coconut source)
    return bracket(pure(ref), unmonitor, lambda _: receiveWait([  #834 (line in Coconut source)
        match(NodeStats, lambda stats: pure(Right(stats))),  #835 (line in Coconut source)
        matchIf(  #836 (line in Coconut source)
            NodeMonitorNotification,  #837 (line in Coconut source)
            lambda gone: gone.ref == ref,  #838 (line in Coconut source)
            lambda gone: pure(Left(gone.reason)))]))  #839 (line in Coconut source)


#: getLocalNodeStats :: Process NodeStats

getLocalNodeStats: Process[NodeStats] = getSelfNode.__bind__(  #845 (line in Coconut source)
    lambda nid: sendCtrlMsg(nothing, GetNodeStats(nid))  #846 (line in Coconut source)
    ).__bind__(lambda _: expect(NodeStats))  #847 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #845 (line in Coconut source)


# Logging:


@_coconut_tco  #853 (line in Coconut source)
def say(message: str) -> Process[Unit]:  #853 (line in Coconut source)
    """
    say :: String -> Process ()
    -- to whatever's registered as "logger", which, unless you change that,
    --  writes it to stderr
    """  #858 (line in Coconut source)
    return _coconut_tail_call_of(withProcess(lambda lproc: getCurrentTime.__fmap__(  #859 (line in Coconut source)
        lambda now: SayMessage(now, lproc.processId, message)  #860 (line in Coconut source)
        )).__bind__)(_coconut_partial(nsend, "logger"))  #861 (line in Coconut source)


# Closures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(say)  #853 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #867 (line in Coconut source)

@_coconut_tco  #868 (line in Coconut source)
def _found(what: Either[str, _coconut_typevar_A_28]) -> Process[_coconut_typevar_A_28]:  #867 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda _: (  #868 (line in Coconut source)
        pure(what.x)  #869 (line in Coconut source)
        if (isinstance)(what, Right)  #870 (line in Coconut source)
        else throwIO(userError(str(T.cast(T.Any, what).x)))))  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #867 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #875 (line in Coconut source)

@_coconut_tco  #878 (line in Coconut source)
def unStatic(static: Static[_coconut_typevar_A_29]) -> Process[_coconut_typevar_A_29]:  #875 (line in Coconut source)
    """
    unStatic :: Typeable a => Static a -> Process a
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of(withProcess(lambda lproc: pure(lproc.processNode.remoteTable)).__bind__)(  #879 (line in Coconut source)
        lambda table: _found(unstatic(table, static)))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unStatic)  #875 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #884 (line in Coconut source)

@_coconut_tco  #887 (line in Coconut source)
def unClosure(clos: Closure[_coconut_typevar_A_30]) -> Process[_coconut_typevar_A_30]:  #884 (line in Coconut source)
    """
    unClosure :: Typeable a => Closure a -> Process a
    """  #887 (line in Coconut source)
    return _coconut_tail_call_of(withProcess(lambda lproc: pure(lproc.processNode.remoteTable)).__bind__)(  #888 (line in Coconut source)
        lambda table: _found(unclosure(table, clos)))  #889 (line in Coconut source)


# Other threads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unClosure)  #884 (line in Coconut source)


@_coconut_tco  #896 (line in Coconut source)
def spawnLocal(proc: Process[T.Any]) -> Process[ProcessId]:  #896 (line in Coconut source)
    """
    spawnLocal :: Process () -> Process ProcessId
    -- starts a process on this node
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda lproc: _node().forkProcess(lproc.processNode, proc))  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnLocal)  #896 (line in Coconut source)


def _node() -> T.Any:  #904 (line in Coconut source)
    # (which imports this module)
    import prelude.Control.Distributed.Process.Node as Node  #906 (line in Coconut source)
    return Node  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #904 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #910 (line in Coconut source)

@_coconut_tco  #917 (line in Coconut source)
def spawnChannelLocal(  #910 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_31],  #911 (line in Coconut source)
    proc: _coconut.typing.Callable[[ReceivePort[_coconut_typevar_A_31]], Process[T.Any]]  #912 (line in Coconut source)
    ) -> Process[SendPort[_coconut_typevar_A_31]]:  #913 (line in Coconut source)
    """
    spawnChannelLocal :: Serializable a => (ReceivePort a -> Process ()) -> Process (SendPort a)
    -- a process that receives from a channel, which this one can send to
    """  #917 (line in Coconut source)
    return _coconut_tail_call_of(_spawn_channel_local)(tp, proc)  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnChannelLocal)  #910 (line in Coconut source)


@do  #921 (line in Coconut source)
@_coconut_lazy_annotated  #922 (line in Coconut source)
async def _spawn_channel_local(tp: T.Any, proc: T.Any) -> Process[SendPort[T.Any]]:  #922 (line in Coconut source)
    made: MVar[SendPort[T.Any]] = await liftIO(newEmptyMVar)  #923 (line in Coconut source)

    @do  #925 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #926 (line in Coconut source)
    async def run() -> Process[T.Any]:  #926 (line in Coconut source)
        there, here = await newChan(tp)  #927 (line in Coconut source)
        await liftIO(putMVar(made, there))  #928 (line in Coconut source)
        return proc(here)  #929 (line in Coconut source)


    await spawnLocal(run())  #931 (line in Coconut source)
    return liftIO(takeMVar(made))  #932 (line in Coconut source)



_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #935 (line in Coconut source)

@_coconut_tco  #940 (line in Coconut source)
def callLocal(proc: Process[_coconut_typevar_A_32]) -> Process[_coconut_typevar_A_32]:  #935 (line in Coconut source)
    """
    callLocal :: Process a -> Process a
    -- does something in a process of its own, with a mailbox of its own. If this
    --  process is interrupted, so is that one
    """  #940 (line in Coconut source)
    return _coconut_tail_call_of(_call_local)(proc)  #941 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callLocal)  #935 (line in Coconut source)


@do  #944 (line in Coconut source)
@_coconut_lazy_annotated  #945 (line in Coconut source)
async def _call_local(proc: T.Any) -> Process[T.Any]:  #945 (line in Coconut source)
    done: MVar[T.Any] = await liftIO(newEmptyMVar)  #946 (line in Coconut source)
    return mask(lambda restore: spawnLocal(  #947 (line in Coconut source)
        try_(restore(proc), Exception).__bind__(lambda x: liftIO(putMVar(done, x)))  #948 (line in Coconut source)
        ).__bind__(lambda child:  #949 (line in Coconut source)
        ((onException)(restore(liftIO(takeMVar(done))), (  #950 (line in Coconut source)
            # (and wait until it has ended)
            kill(child, "callLocal was interrupted").__bind__(  #952 (line in Coconut source)
                lambda _: liftIO(takeMVar(done)))))))).__bind__(lambda x: (  #953 (line in Coconut source)
        pure(x.x) if (isinstance)(x, Right) else withProcess(const(throwIO(x.x)))))  #957 (line in Coconut source)



__all__ = [  #961 (line in Coconut source)
    "send",  #962 (line in Coconut source)
    "unsafeSend",  #963 (line in Coconut source)
    "forward",  #964 (line in Coconut source)
    "usend",  #965 (line in Coconut source)
    "unsafeUSend",  #966 (line in Coconut source)
    "uforward",  #967 (line in Coconut source)
    "nsend",  #968 (line in Coconut source)
    "unsafeNSend",  #969 (line in Coconut source)
    "nsendRemote",  #970 (line in Coconut source)
    "unsafeNSendRemote",  #971 (line in Coconut source)
    "wrapMessage",  #972 (line in Coconut source)
    "unsafeWrapMessage",  #973 (line in Coconut source)
    "reconnect",  #974 (line in Coconut source)
    "reconnectPort",  #975 (line in Coconut source)
    "Match",  #976 (line in Coconut source)
    "receiveWait",  #977 (line in Coconut source)
    "receiveTimeout",  #978 (line in Coconut source)
    "expect",  #979 (line in Coconut source)
    "expectTimeout",  #980 (line in Coconut source)
    "match",  #981 (line in Coconut source)
    "matchIf",  #982 (line in Coconut source)
    "matchAny",  #983 (line in Coconut source)
    "matchAnyIf",  #984 (line in Coconut source)
    "matchMessage",  #985 (line in Coconut source)
    "matchMessageIf",  #986 (line in Coconut source)
    "matchUnknown",  #987 (line in Coconut source)
    "matchSTM",  #988 (line in Coconut source)
    "matchChan",  #989 (line in Coconut source)
    "unwrapMessage",  #990 (line in Coconut source)
    "handleMessage",  #991 (line in Coconut source)
    "handleMessageIf",  #992 (line in Coconut source)
    "handleMessage_",  #993 (line in Coconut source)
    "handleMessageIf_",  #994 (line in Coconut source)
    "delegate",  #995 (line in Coconut source)
    "relay",  #996 (line in Coconut source)
    "proxy",  #997 (line in Coconut source)
    "newChan",  #998 (line in Coconut source)
    "sendChan",  #999 (line in Coconut source)
    "unsafeSendChan",  #1000 (line in Coconut source)
    "receiveChan",  #1001 (line in Coconut source)
    "receiveChanTimeout",  #1002 (line in Coconut source)
    "mergePortsBiased",  #1003 (line in Coconut source)
    "mergePortsRR",  #1004 (line in Coconut source)
    "terminate",  #1005 (line in Coconut source)
    "die",  #1006 (line in Coconut source)
    "kill",  #1007 (line in Coconut source)
    "exit",  #1008 (line in Coconut source)
    "catchExit",  #1009 (line in Coconut source)
    "catchesExit",  #1010 (line in Coconut source)
    "link",  #1011 (line in Coconut source)
    "linkNode",  #1012 (line in Coconut source)
    "linkPort",  #1013 (line in Coconut source)
    "unlink",  #1014 (line in Coconut source)
    "unlinkNode",  #1015 (line in Coconut source)
    "unlinkPort",  #1016 (line in Coconut source)
    "monitor",  #1017 (line in Coconut source)
    "monitorNode",  #1018 (line in Coconut source)
    "monitorPort",  #1019 (line in Coconut source)
    "unmonitorAsync",  #1020 (line in Coconut source)
    "unmonitor",  #1021 (line in Coconut source)
    "withMonitor",  #1022 (line in Coconut source)
    "withMonitor_",  #1023 (line in Coconut source)
    "register",  #1024 (line in Coconut source)
    "reregister",  #1025 (line in Coconut source)
    "unregister",  #1026 (line in Coconut source)
    "registerRemoteAsync",  #1027 (line in Coconut source)
    "reregisterRemoteAsync",  #1028 (line in Coconut source)
    "unregisterRemoteAsync",  #1029 (line in Coconut source)
    "whereis",  #1030 (line in Coconut source)
    "whereisRemoteAsync",  #1031 (line in Coconut source)
    "getSelfPid",  #1032 (line in Coconut source)
    "getSelfNode",  #1033 (line in Coconut source)
    "getProcessInfo",  #1034 (line in Coconut source)
    "getNodeStats",  #1035 (line in Coconut source)
    "getLocalNodeStats",  #1036 (line in Coconut source)
    "say",  #1037 (line in Coconut source)
    "unStatic",  #1038 (line in Coconut source)
    "unClosure",  #1039 (line in Coconut source)
    "spawnLocal",  #1040 (line in Coconut source)
    "spawnChannelLocal",  #1041 (line in Coconut source)
    "callLocal"]  #1042 (line in Coconut source)
