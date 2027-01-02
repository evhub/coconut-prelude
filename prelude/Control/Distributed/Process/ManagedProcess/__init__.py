#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1a811dd6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/ManagedProcess/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.ManagedProcess (the distributed-process-client-server
package): servers, which keep a state and handle messages one after another
(as Erlang's gen_server does).

    from prelude import do, Unit
    from prelude.Control.Distributed.Process import Process, ProcessId, spawnLocal
    from prelude.Control.Distributed.Process.Extras import ExitNormal
    from prelude.Control.Distributed.Process.Extras.Time import Infinity
    from prelude.Control.Distributed.Process.ManagedProcess import (
        call, cast, continue_, handleCall, handleCast, handleCast_, InitOk, ProcessDefinition,
        reply, serve, stop_,
    )

    data Add(n: int)
    data Total()
    data Stop()

    counter: ProcessDefinition[int] = ProcessDefinition(apiHandlers=[
        handleCast(Add, (total, add) => continue_(total + add.n)),
        handleCall(Total, (total, _) => reply(total, total)),
        handleCast_(Stop, _ => stop_(ExitNormal())),
    ])

    def run_counter(start: int) -> Process[Unit] =
        serve(start, n => Process.__pure__(InitOk(n, Infinity())), counter)

    @do
    async def example() -> Process[int]:
        pid = await spawnLocal(run_counter(10))
        await cast(pid, Add(5))
        return call(int, pid, Total())

A client's functions, which take the type of the reply first, are in
ManagedProcess.Client, what a server does in ManagedProcess.Server (which are
both part of this module), and servers that sort their messages by how
important they are, in ManagedProcess.Server.Priority. These run with pserve.

Unlike in Haskell, a server's shutdownHandler also runs if a handler fails, for
serve as for pserve, and what's asked for later (evalAfter) works in both.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #43 (line in Coconut source)
    import typing as T  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    try:  #43 (line in Coconut source)
        T = _coconut.typing  #43 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #43 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #43 (line in Coconut source)

from prelude.base.types import Unit  #45 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import AnyDelay  #47 (line in Coconut source)
import prelude.Control.Distributed.Process.ManagedProcess.Client as _Client  #48 (line in Coconut source)
import prelude.Control.Distributed.Process.ManagedProcess.Server as _Server  #49 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process.ManagedProcess.Client")  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Client import *  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Action  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import act  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallRef  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CleanShutdown  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import DeadLetter  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import DispatchFilter  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import DispatchPriority  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Drop  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import eval  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import evalAfter  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import exitState  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ExitState  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import GenProcess  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import InitIgnore  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import InitOk  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import InitResult  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import InitStop  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import isCleanShutdown  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import LastKnown  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Log  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import precvLoop  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import PrioritisedProcessDefinition  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessAction  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessDefinition  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessReply  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import NoReply  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessBecome  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessContinue  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessHibernate  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessReject  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessSkip  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessStop  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessStopping  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessTimeout  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ReplyWith  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import recvLoop  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import RecvMaxBacklog  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import RecvTimeoutPolicy  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import RecvTimer  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Reply  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import runLoop  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Terminate  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import UnhandledMessagePolicy  #51 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process.ManagedProcess.Server")  # NOQA (re-exported)  #96 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server import *  # NOQA (re-exported)  #96 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #96 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server import ControlChannel  #97 (line in Coconut source)
from prelude.typevars import TypeForm  #98 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def serve(  #101 (line in Coconut source)
    argument: _coconut_typevar_A_0,  #102 (line in Coconut source)
    start: _coconut.typing.Callable[[_coconut_typevar_A_0], Process[InitResult[_coconut_typevar_S_0]]],  #103 (line in Coconut source)
    definition: ProcessDefinition[_coconut_typevar_S_0]  #104 (line in Coconut source)
    ) -> Process[Unit]:  #105 (line in Coconut source)
    """
    serve :: a -> InitHandler a s -> ProcessDefinition s -> Process ()
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(runLoop)(_coconut_partial(recvLoop, definition), argument, start)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #101 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def pserve(  #112 (line in Coconut source)
    argument: _coconut_typevar_A_1,  #113 (line in Coconut source)
    start: _coconut.typing.Callable[[_coconut_typevar_A_1], Process[InitResult[_coconut_typevar_S_1]]],  #114 (line in Coconut source)
    definition: PrioritisedProcessDefinition[_coconut_typevar_S_1]  #115 (line in Coconut source)
    ) -> Process[Unit]:  #116 (line in Coconut source)
    """
    pserve :: a -> InitHandler a s -> PrioritisedProcessDefinition s -> Process ()
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(runLoop)(_coconut_partial(precvLoop, definition), argument, start)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pserve)  #112 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def chanServe(  #123 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_B_0],  #124 (line in Coconut source)
    argument: _coconut_typevar_A_2,  #125 (line in Coconut source)
    start: _coconut.typing.Callable[[_coconut_typevar_A_2], Process[InitResult[_coconut_typevar_S_2]]],  #126 (line in Coconut source)
    make: _coconut.typing.Callable[[ControlChannel[_coconut_typevar_B_0]], Process[ProcessDefinition[_coconut_typevar_S_2]]]  #127 (line in Coconut source)
    ) -> Process[Unit]:  #128 (line in Coconut source)
    """
    chanServe :: Serializable b => a -> InitHandler a s -> (ControlChannel b -> Process (ProcessDefinition s)) -> Process ()
    -- with a channel that the definition can use
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_Server.newControlChan(tp).__bind__(make).__bind__)(_coconut_partial(serve, argument, start))  #133 (line in Coconut source)


#: defaultProcess :: ProcessDefinition s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(chanServe)  #123 (line in Coconut source)


defaultProcess: ProcessDefinition[T.Any] = ProcessDefinition()  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: statelessProcess :: ProcessDefinition ()
statelessProcess: ProcessDefinition[Unit] = ProcessDefinition()  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


def statelessInit(delay: AnyDelay) -> (_coconut.typing.Callable[[Unit], Process[InitResult[Unit]]]):  #143 (line in Coconut source)
    """
    statelessInit :: Delay -> InitHandler () ()
    """  #146 (line in Coconut source)
    return lambda _: Process.__pure__(InitOk((), delay))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statelessInit)  #143 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def prioritised(  #150 (line in Coconut source)
    definition: ProcessDefinition[_coconut_typevar_S_3],  #151 (line in Coconut source)
    priorities: _coconut.typing.Sequence[DispatchPriority[_coconut_typevar_S_3]]  #152 (line in Coconut source)
    ) -> PrioritisedProcessDefinition[_coconut_typevar_S_3]:  #153 (line in Coconut source)
    """
    prioritised :: ProcessDefinition s -> [DispatchPriority s] -> PrioritisedProcessDefinition s
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(PrioritisedProcessDefinition)(definition, priorities)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritised)  #150 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def defaultProcessWithPriorities(  #160 (line in Coconut source)
    priorities: _coconut.typing.Sequence[DispatchPriority[T.Any]]  #161 (line in Coconut source)
    ) -> PrioritisedProcessDefinition[T.Any]:  #162 (line in Coconut source)
    """
    defaultProcessWithPriorities :: [DispatchPriority s] -> PrioritisedProcessDefinition s
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(prioritised)(defaultProcess, priorities)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultProcessWithPriorities)  #160 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "Action",  #170 (line in Coconut source)
    "act",  #171 (line in Coconut source)
    "CallRef",  #172 (line in Coconut source)
    "CleanShutdown",  #173 (line in Coconut source)
    "DeadLetter",  #174 (line in Coconut source)
    "DispatchFilter",  #175 (line in Coconut source)
    "DispatchPriority",  #176 (line in Coconut source)
    "Drop",  #177 (line in Coconut source)
    "eval",  #178 (line in Coconut source)
    "evalAfter",  #179 (line in Coconut source)
    "exitState",  #180 (line in Coconut source)
    "ExitState",  #181 (line in Coconut source)
    "GenProcess",  #182 (line in Coconut source)
    "InitIgnore",  #183 (line in Coconut source)
    "InitOk",  #184 (line in Coconut source)
    "InitResult",  #185 (line in Coconut source)
    "InitStop",  #186 (line in Coconut source)
    "isCleanShutdown",  #187 (line in Coconut source)
    "LastKnown",  #188 (line in Coconut source)
    "Log",  #189 (line in Coconut source)
    "precvLoop",  #190 (line in Coconut source)
    "PrioritisedProcessDefinition",  #191 (line in Coconut source)
    "ProcessAction",  #192 (line in Coconut source)
    "ProcessDefinition",  #193 (line in Coconut source)
    "ProcessReply",  #194 (line in Coconut source)
    "NoReply",  #195 (line in Coconut source)
    "ProcessBecome",  #196 (line in Coconut source)
    "ProcessContinue",  #197 (line in Coconut source)
    "ProcessHibernate",  #198 (line in Coconut source)
    "ProcessReject",  #199 (line in Coconut source)
    "ProcessSkip",  #200 (line in Coconut source)
    "ProcessStop",  #201 (line in Coconut source)
    "ProcessStopping",  #202 (line in Coconut source)
    "ProcessTimeout",  #203 (line in Coconut source)
    "ReplyWith",  #204 (line in Coconut source)
    "recvLoop",  #205 (line in Coconut source)
    "RecvMaxBacklog",  #206 (line in Coconut source)
    "RecvTimeoutPolicy",  #207 (line in Coconut source)
    "RecvTimer",  #208 (line in Coconut source)
    "Reply",  #209 (line in Coconut source)
    "runLoop",  #210 (line in Coconut source)
    "Terminate",  #211 (line in Coconut source)
    "UnhandledMessagePolicy",  #212 (line in Coconut source)
    "serve",  #213 (line in Coconut source)
    "pserve",  #214 (line in Coconut source)
    "chanServe",  #215 (line in Coconut source)
    "defaultProcess",  #216 (line in Coconut source)
    "statelessProcess",  #217 (line in Coconut source)
    "statelessInit",  #218 (line in Coconut source)
    "prioritised",  #219 (line in Coconut source)
    "defaultProcessWithPriorities"]  #220 (line in Coconut source)
__all__.extend(_Client.__all__)  # NOQA (re-exported; pyright reads this form)  #222 (line in Coconut source)
__all__.extend(_Server.__all__)  # NOQA (re-exported; pyright reads this form)  #223 (line in Coconut source)
