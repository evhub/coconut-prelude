#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x347b0746

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Internal/Spawn.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Internal.Spawn: starting processes on other nodes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import userError  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import Answer  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import cpAnswer  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import cpChannel  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import cpDelayed  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import cpLink  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import Go  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import seqCP  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Messaging import sendCtrlMsg  #20 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import _next_number  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import getSelfPid  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import link  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import matchIf  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitor  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitorNode  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import receiveWait  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import reconnect  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import unmonitor  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import usend  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import createMessage  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DidSpawn  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import LocalSend  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import MonitorRef  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeId  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeMonitorNotification  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import nullProcessId  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessId  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessMonitorNotification  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SendPort  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Spawn  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import SpawnRef  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import withProcess  #33 (line in Coconut source)
from prelude.Control.Distributed.Static import Closure  #49 (line in Coconut source)
from prelude.Control.Exception import throwIO  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def spawnAsync(nid: NodeId, proc: Closure[Process[T.Any]]) -> Process[SpawnRef]:  #53 (line in Coconut source)
    """
    spawnAsync :: NodeId -> Closure (Process ()) -> Process SpawnRef
    -- starts a process on some node, which sends a DidSpawn
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_next_ref.__bind__)(  #58 (line in Coconut source)
        lambda ref: sendCtrlMsg(Just(nid), Spawn(proc, ref)).__fmap__(const(ref)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnAsync)  #53 (line in Coconut source)


_next_ref: Process[SpawnRef] = withProcess(_next_number).__fmap__(SpawnRef)  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def spawn(nid: NodeId, proc: Closure[Process[T.Any]]) -> Process[ProcessId]:  #66 (line in Coconut source)
    """
    spawn :: NodeId -> Closure (Process ()) -> Process ProcessId
    -- starts a process on some node. If that can't be reached, the result is
    --  the ID of no process, which can be monitored to find out
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_spawn(nid, proc, const(pure(()))).__fmap__)(_coconut.operator.itemgetter((0)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #66 (line in Coconut source)


@do  #75 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
async def _spawn(  #76 (line in Coconut source)
    nid: NodeId,  #77 (line in Coconut source)
    proc: Closure[Process[T.Any]],  #78 (line in Coconut source)
    first: _coconut.typing.Callable[[ProcessId], Process[T.Any]]  #79 (line in Coconut source)
    ) -> Process[(_coconut.typing.Tuple[ProcessId, T.Any])]:  #80 (line in Coconut source)
    """Start a process, and do something first, before it does anything."""  #81 (line in Coconut source)
    us = await getSelfPid  #82 (line in Coconut source)
    watching = await monitorNode(nid)  #83 (line in Coconut source)
    ref = await spawnAsync(nid, cpDelayed(us, proc))  #84 (line in Coconut source)
    pid = await receiveWait([  #85 (line in Coconut source)
        matchIf(DidSpawn, lambda did: did.ref == ref, lambda did: pure(did.pid)),  #86 (line in Coconut source)
        matchIf(  #87 (line in Coconut source)
            NodeMonitorNotification,  #88 (line in Coconut source)
            lambda gone: gone.ref == watching,  #89 (line in Coconut source)
            lambda _: pure(nullProcessId(nid)))])  #90 (line in Coconut source)
    x = await first(pid)  #93 (line in Coconut source)
    if pid == nullProcessId(nid):  #94 (line in Coconut source)
        return pure((pid, x))  #95 (line in Coconut source)
    await unmonitor(watching)  #96 (line in Coconut source)
    # (this goes the same way as a link or monitor, so it's there after that)
    await sendCtrlMsg(nothing, LocalSend(pid, createMessage(Go())))  #98 (line in Coconut source)
    return pure((pid, x))  #99 (line in Coconut source)



@_coconut_tco  #102 (line in Coconut source)
def spawnLink(nid: NodeId, proc: Closure[Process[T.Any]]) -> Process[ProcessId]:  #102 (line in Coconut source)
    """
    spawnLink :: NodeId -> Closure (Process ()) -> Process ProcessId
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_spawn(nid, proc, link).__fmap__)(_coconut.operator.itemgetter((0)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnLink)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def spawnMonitor(  #109 (line in Coconut source)
    nid: NodeId,  #110 (line in Coconut source)
    proc: Closure[Process[T.Any]]  #111 (line in Coconut source)
    ) -> Process[(_coconut.typing.Tuple[ProcessId, MonitorRef])]:  #112 (line in Coconut source)
    """
    spawnMonitor :: NodeId -> Closure (Process ()) -> Process (ProcessId, MonitorRef)
    -- (it can't end before it's monitored, which in Haskell it can)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_spawn)(nid, proc, monitor)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnMonitor)  #109 (line in Coconut source)


@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def spawnSupervised(  #121 (line in Coconut source)
    nid: NodeId,  #122 (line in Coconut source)
    proc: Closure[Process[T.Any]]  #123 (line in Coconut source)
    ) -> Process[(_coconut.typing.Tuple[ProcessId, MonitorRef])]:  #124 (line in Coconut source)
    """
    spawnSupervised :: NodeId -> Closure (Process ()) -> Process (ProcessId, MonitorRef)
    -- a process that's linked to this one, which monitors it
    """  #128 (line in Coconut source)
    us = await getSelfPid  #129 (line in Coconut source)
    return spawnMonitor(nid, seqCP(cpLink(us), proc))  #130 (line in Coconut source)



@do  #133 (line in Coconut source)
@_coconut_lazy_annotated  #134 (line in Coconut source)
async def _answer_of(pid: ProcessId, ref: MonitorRef, what: str) -> Process[T.Any]:  #134 (line in Coconut source)
    """What a process that was spawned answers, if it doesn't end first."""  #135 (line in Coconut source)
    answer = await receiveWait([  #136 (line in Coconut source)
        matchIf(  #137 (line in Coconut source)
            Answer, lambda answer: answer.pid == pid, lambda answer: pure(Right(answer.value))),  #138 (line in Coconut source)
        matchIf(  #140 (line in Coconut source)
            ProcessMonitorNotification,  #141 (line in Coconut source)
            lambda gone: gone.ref == ref,  #142 (line in Coconut source)
            lambda gone: pure(Left(gone.reason)))])  #143 (line in Coconut source)
    return withProcess(lambda _: (  #146 (line in Coconut source)
        pure(answer.x) if (isinstance)(answer, Right)  #147 (line in Coconut source)
        else throwIO(userError(f"{what}: remote process died: {answer.x}"))))  #148 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #153 (line in Coconut source)

@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def call(nid: NodeId, proc: Closure[Process[_coconut_typevar_A_0]]) -> Process[_coconut_typevar_A_0]:  #153 (line in Coconut source)
    """
    call :: Serializable a => Static (SerializableDict a) -> NodeId -> Closure (Process a) -> Process a
    -- what something gives on some node. Fails if it can't be found out
    """  #157 (line in Coconut source)
    us = await getSelfPid  #158 (line in Coconut source)
    pid, ref = await spawnMonitor(nid, cpAnswer(us, proc))  #159 (line in Coconut source)
    x = await _answer_of(pid, ref, "call")  #160 (line in Coconut source)
    await usend(pid, Go())  #161 (line in Coconut source)
    await receiveWait([  #162 (line in Coconut source)
        matchIf(ProcessMonitorNotification, lambda gone: gone.ref == ref, lambda _: pure(())),])  #163 (line in Coconut source)
    await reconnect(pid)  #165 (line in Coconut source)
    return pure(x)  #166 (line in Coconut source)



@do  #169 (line in Coconut source)
@_coconut_lazy_annotated  #170 (line in Coconut source)
async def spawnChannel(  #170 (line in Coconut source)
    nid: NodeId,  #171 (line in Coconut source)
    proc: Closure[T.Any]  #172 (line in Coconut source)
    ) -> Process[SendPort[T.Any]]:  #173 (line in Coconut source)
    """
    spawnChannel :: Serializable a => Static (SerializableDict a) -> NodeId -> Closure (ReceivePort a -> Process ()) -> Process (SendPort a)
    -- starts a process on some node that receives from a channel
    """  #177 (line in Coconut source)
    us = await getSelfPid  #178 (line in Coconut source)
    pid, ref = await spawnMonitor(nid, cpChannel(us, proc))  #179 (line in Coconut source)
    port = await _answer_of(pid, ref, "spawnChannel")  #180 (line in Coconut source)
    await unmonitor(ref)  #181 (line in Coconut source)
    return pure(port)  #182 (line in Coconut source)



__all__ = [  #185 (line in Coconut source)
    "spawnAsync",  #186 (line in Coconut source)
    "spawn",  #187 (line in Coconut source)
    "spawnLink",  #188 (line in Coconut source)
    "spawnMonitor",  #189 (line in Coconut source)
    "spawnSupervised",  #190 (line in Coconut source)
    "call",  #191 (line in Coconut source)
    "spawnChannel"]  #192 (line in Coconut source)
