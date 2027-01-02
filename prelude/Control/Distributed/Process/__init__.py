#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdaa606ce

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Distributed/Process/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process (the distributed-process package): Cloud Haskell,
which is processes that send each other messages, as in Erlang, on any number
of computers.

    from prelude import *
    from prelude.Control.Distributed.Process import *

    data Add(sender: ProcessId, x: int, y: int)
    data Sum(value: int)

    @do
    async def server() -> Process[Unit]:
        await receiveWait([
            match(Add, add => send(add.sender, Sum(add.x + add.y))),
            match(str, message => say("What is " + message + "?")),
        ])
        return server()

    @do
    async def client() -> Process[Unit]:
        us = await getSelfPid
        there = await spawnLocal(server())
        await send(there, Add(us, 1, 2))
        answer = await expect(Sum)
        return say(show(answer.value))

A process has a mailbox, from which it takes messages by their type, so what's
to be received is said first: expect(Sum), match(Add, ...), newChan(int). What
can be sent is in Control.Distributed.Process.Serializable. Wherever a process
is, it's sent to in the same way.

liftIO(io) runs an IO action, and catch, bracket, mask, and so on are from
Control.Monad.Catch, since those of Control.Exception are only for IO.

Processes run on nodes: see Control.Distributed.Process.Node. To start one on
another node, there's spawn, and @remotable (Control.Distributed.Process.Closure).
Anything that links to or monitors a process hears when it ends, or its node
can't be reached any more.

Anybody who can connect to a node can do anything with it that its own
processes can, as in Haskell, so nodes belong on a network that can be trusted.
Haskell's tracing and management of processes isn't here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import prelude.Control.Distributed.Process.Internal.Primitives as _Primitives  #46 (line in Coconut source)
import prelude.Control.Distributed.Process.Internal.Spawn as _Spawn  #47 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process.Internal.Primitives")  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import *  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process.Internal.Spawn")  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Spawn import *  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DidSpawn  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DidUnlink  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DidUnmonitor  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedDisconnect  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedNodeDown  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedNormal  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedReason  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedUnknownId  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import EncodedMessage  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import isEncoded  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Message  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import MonitorRef  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeId  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeLinkException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeMonitorNotification  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeStats  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import nullProcessId  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import PortLinkException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import PortMonitorNotification  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessExitException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessId  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessInfo  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessKillException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessLinkException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessMonitorNotification  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessRegistrationException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessTerminationException  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ReceivePort  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import RegisterReply  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SayMessage  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SendPort  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SendPortId  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SpawnRef  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import UnencodedMessage  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import WhereIsReply  #50 (line in Coconut source)
from prelude.Control.Distributed.Static import Closure  #89 (line in Coconut source)
from prelude.Control.Distributed.Static import RemoteTable  #89 (line in Coconut source)
from prelude.Control.Distributed.Static import Static  #89 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket_  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import catches  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import Handler  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import mask  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import mask_  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #90 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #90 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #93 (line in Coconut source)

__all__ = [  #95 (line in Coconut source)
    "DidSpawn",  #96 (line in Coconut source)
    "DidUnlink",  #97 (line in Coconut source)
    "DidUnmonitor",  #98 (line in Coconut source)
    "DiedDisconnect",  #99 (line in Coconut source)
    "DiedException",  #100 (line in Coconut source)
    "DiedNodeDown",  #101 (line in Coconut source)
    "DiedNormal",  #102 (line in Coconut source)
    "DiedReason",  #103 (line in Coconut source)
    "DiedUnknownId",  #104 (line in Coconut source)
    "EncodedMessage",  #105 (line in Coconut source)
    "isEncoded",  #106 (line in Coconut source)
    "Message",  #107 (line in Coconut source)
    "MonitorRef",  #108 (line in Coconut source)
    "NodeId",  #109 (line in Coconut source)
    "NodeLinkException",  #110 (line in Coconut source)
    "NodeMonitorNotification",  #111 (line in Coconut source)
    "NodeStats",  #112 (line in Coconut source)
    "nullProcessId",  #113 (line in Coconut source)
    "PortLinkException",  #114 (line in Coconut source)
    "PortMonitorNotification",  #115 (line in Coconut source)
    "Process",  #116 (line in Coconut source)
    "ProcessExitException",  #117 (line in Coconut source)
    "ProcessId",  #118 (line in Coconut source)
    "ProcessInfo",  #119 (line in Coconut source)
    "ProcessKillException",  #120 (line in Coconut source)
    "ProcessLinkException",  #121 (line in Coconut source)
    "ProcessMonitorNotification",  #122 (line in Coconut source)
    "ProcessRegistrationException",  #123 (line in Coconut source)
    "ProcessTerminationException",  #124 (line in Coconut source)
    "ReceivePort",  #125 (line in Coconut source)
    "RegisterReply",  #126 (line in Coconut source)
    "SayMessage",  #127 (line in Coconut source)
    "SendPort",  #128 (line in Coconut source)
    "SendPortId",  #129 (line in Coconut source)
    "SpawnRef",  #130 (line in Coconut source)
    "UnencodedMessage",  #131 (line in Coconut source)
    "WhereIsReply",  #132 (line in Coconut source)
    "Closure",  #133 (line in Coconut source)
    "RemoteTable",  #134 (line in Coconut source)
    "Static",  #135 (line in Coconut source)
    "liftIO",  #136 (line in Coconut source)
    # (Control.Monad.Catch's, for processes)
    "bracket",  #138 (line in Coconut source)
    "bracket_",  #139 (line in Coconut source)
    "catch",  #140 (line in Coconut source)
    "catches",  #141 (line in Coconut source)
    "finally_",  #142 (line in Coconut source)
    "Handler",  #143 (line in Coconut source)
    "mask",  #144 (line in Coconut source)
    "mask_",  #145 (line in Coconut source)
    "onException",  #146 (line in Coconut source)
    "try_"]  #147 (line in Coconut source)
__all__.extend(_Primitives.__all__)  # NOQA (re-exported; pyright reads this form)  #149 (line in Coconut source)
__all__.extend(_Spawn.__all__)  # NOQA (re-exported; pyright reads this form)  #150 (line in Coconut source)
