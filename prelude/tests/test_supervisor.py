#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3364c7c5

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_supervisor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Distributed.Process.Supervisor."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

import prelude.Network.Transport.InMemory as InMemory  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #9 (line in Coconut source)
from prelude.Control.Distributed.Process import Closure  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import catchExit  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedNormal  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import expect  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import link  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import Message  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import UnencodedMessage  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import unwrapMessage  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import whereis  #10 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkClosure  #30 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import remotable  #30 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitNormal  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitOther  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitShutdown  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import isProcessAlive  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import Registered  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Delay  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Infinity  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import milliSeconds  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import seconds  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import sleep  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import waitFor  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import call  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleCall_  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleInfo  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import InitOk  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import InitStop  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import ProcessDefinition  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import serve  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import stop  #38 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import closeLocalNode  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import initRemoteTable  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import newLocalNode  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import runProcess  #48 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process.Supervisor")  # NOQA (all of it is tested)  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import *  # NOQA (all of it is tested)  #51 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #51 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import run as run_  #52 (line in Coconut source)
from prelude.Control.Distributed.Static import staticLabel  #53 (line in Coconut source)
from prelude.Control.Monad import replicateM  #54 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #55 (line in Coconut source)
from prelude.Data.Maybe import isJust  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def io(action: IO[T.Any]) -> T.Any:  #59 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(action)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(io)  #59 (line in Coconut source)


@pytest.fixture(scope="module")  #63 (line in Coconut source)
def on():  #64 (line in Coconut source)
    """What a process gives on a node."""  #65 (line in Coconut source)
    transport = io(InMemory.createTransport)  #66 (line in Coconut source)
    node = io(newLocalNode(transport, initRemoteTable))  #67 (line in Coconut source)

    @_coconut_tco  #69 (line in Coconut source)
    def on_node(proc: Process[T.Any]) -> T.Any:  #69 (line in Coconut source)
        done = io(newEmptyMVar)  #70 (line in Coconut source)
        io(runProcess(node, proc.__bind__(lambda x: liftIO(putMVar(done, x)))))  #71 (line in Coconut source)
        return _coconut_tail_call_of(io)(takeMVar(done))  #72 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(on_node, None, lambda: {"Process": lambda: Process, "T": lambda: T})  #69 (line in Coconut source)


    yield on_node  #74 (line in Coconut source)
    io(closeLocalNode(node))  #75 (line in Coconut source)
    io(transport.closeTransport)  #76 (line in Coconut source)


# Children, which tell somebody when they start, and do what they're told:



@remotable  #82 (line in Coconut source)
@do  #83 (line in Coconut source)
@_coconut_lazy_annotated  #84 (line in Coconut source)
async def child(who: ProcessId, name: str) -> Process[Unit]:  #84 (line in Coconut source)
    us = await getSelfPid  #85 (line in Coconut source)
    await send(who, (name, us))  #86 (line in Coconut source)
    return obeys(await expect(str))  #87 (line in Coconut source)



if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def obeys(order: str) -> Process[Unit]:  #90 (line in Coconut source)

        if order == "end":  #92 (line in Coconut source)
            return Process.__pure__(())  #92 (line in Coconut source)
        if order == "crash":  #93 (line in Coconut source)
            return Process.__pure__(()).__bind__(lambda _: 1 // 0)  #93 (line in Coconut source)
        return Process.__pure__(())  #94 (line in Coconut source)


else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('1 order', {"order": 'str', "return": 'Process[Unit]'})  #90 (line in Coconut source)
    def obeys(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                if _coconut_match_args[0] == "end":  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(())  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                if _coconut_match_args[0] == "crash":  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__(()).__bind__)(lambda _: 1 // 0)  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(())  #94 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def obeys', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




@remotable  #97 (line in Coconut source)
@_coconut_lazy_annotated  #98 (line in Coconut source)
def ignored(_: Unit) -> Process[Unit]:  #98 (line in Coconut source)
    raise ChildInitIgnore()  #99 (line in Coconut source)



@remotable  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
def failed(_: Unit) -> Process[Unit]:  #103 (line in Coconut source)
    raise ChildInitFailure("no")  #104 (line in Coconut source)



@remotable  #107 (line in Coconut source)
@_coconut_tco  #108 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
def stubborn(who: ProcessId) -> Process[Unit]:  #108 (line in Coconut source)
    """One that doesn't exit when it's asked to."""  #109 (line in Coconut source)

    @do  #111 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "Unit": lambda: not TYPE_CHECKING and Unit})  #112 (line in Coconut source)
    async def goes_on() -> Process[Unit]:  #112 (line in Coconut source)
        await send(who, ("stubborn", await getSelfPid))  #113 (line in Coconut source)
        return forever_()  #114 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def forever_() -> Process[T.Any]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(catchExit)(ExitShutdown, expect(str), lambda _, _r: forever_())  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(forever_, None, lambda: {"Process": lambda: Process, "T": lambda: T})  #116 (line in Coconut source)


    return _coconut_tail_call_of(goes_on)()  #119 (line in Coconut source)



@_coconut_tco  #122 (line in Coconut source)
def spec(who: ProcessId, name: str, **more: T.Any) -> ChildSpec:  #122 (line in Coconut source)
    return _coconut_tail_call_of(ChildSpec)(name, mkClosure(child)(who, name), **more)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spec)  #122 (line in Coconut source)


@do  #126 (line in Coconut source)
@_coconut_lazy_annotated  #127 (line in Coconut source)
async def started(name: str) -> Process[ProcessId]:  #127 (line in Coconut source)
    """Wait for a child to start."""  #128 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (  #129 (line in Coconut source)
        _coconut.typing.Tuple[str, ProcessId])  #130 (line in Coconut source)
    found = await receiveWait(  #129 (line in Coconut source)
        [matchIf(_coconut.Annotated['(_coconut.tuple[str, ProcessId])', _coconut_type_expr_0], lambda msg: msg[0] == name, pure),])  #130 (line in Coconut source)
    return pure(found[1])  #132 (line in Coconut source)



@do  #135 (line in Coconut source)
@_coconut_lazy_annotated  #136 (line in Coconut source)
async def end_of(pid: ProcessId, action: Process[T.Any]) -> Process[T.Any]:  #136 (line in Coconut source)
    ref = await monitor(pid)  #137 (line in Coconut source)
    await action  #138 (line in Coconut source)
    return receiveWait([matchIf(  #139 (line in Coconut source)
        ProcessMonitorNotification, lambda gone: gone.ref == ref, lambda gone: pure(gone.reason)),])  #140 (line in Coconut source)



sequential: ShutdownMode = SequentialShutdown(LeftToRight())  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)

many: RestartLimit = limit(maxRestarts(10), seconds(10))  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


@do  #149 (line in Coconut source)
@_coconut_lazy_annotated  #150 (line in Coconut source)
async def starts(n: int) -> Process[T.List[str]]:  #150 (line in Coconut source)
    """The next children that start, in the order in which they were made, and that no more do."""  #151 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[str, ProcessId])  #152 (line in Coconut source)
    some = await replicateM(n, expect(_coconut.Annotated['(_coconut.tuple[str, ProcessId])', _coconut_type_expr_1]))  #152 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #153 (line in Coconut source)
        _coconut.typing.Tuple[str, ProcessId])  #154 (line in Coconut source)
    more = await waitFor(  #153 (line in Coconut source)
        Delay(milliSeconds(50)), [matchIf(_coconut.Annotated['(_coconut.tuple[str, ProcessId])', _coconut_type_expr_2], lambda _: True, pure),])  #154 (line in Coconut source)
    return pure(  #156 (line in Coconut source)
        [name for name, _ in sorted(some, key=_coconut.operator.itemgetter((1)))]  #157 (line in Coconut source)
        + (["another",] if (isinstance)(more, Just) else []))  #158 (line in Coconut source)


# Which children are started again:



@pytest.mark.parametrize("policy, order, again, left", [  #165 (line in Coconut source)
    (Permanent(), "crash", True, True),  #166 (line in Coconut source)
    (Permanent(), "end", True, True),  #167 (line in Coconut source)
    (Transient(), "crash", True, True),  #168 (line in Coconut source)
    (Transient(), "end", False, True),  #169 (line in Coconut source)
    (Temporary(), "crash", False, False),  #170 (line in Coconut source)
    (Temporary(), "end", False, False),  #171 (line in Coconut source)
    (Intrinsic(), "crash", True, True)],  #172 (line in Coconut source)
    ids=repr)  #173 (line in Coconut source)
@_coconut_lazy_annotated  #174 (line in Coconut source)
def test_restart_policies(  #174 (line in Coconut source)
    on,  #175 (line in Coconut source)
    policy: RestartPolicy,  #176 (line in Coconut source)
    order: str,  #177 (line in Coconut source)
    again: bool,  #178 (line in Coconut source)
    left: bool  #179 (line in Coconut source)
    ) -> None:  #180 (line in Coconut source)
    @do  #181 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #182 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #182 (line in Coconut source)
        us = await getSelfPid  #183 (line in Coconut source)
        sup = await start(  #184 (line in Coconut source)
            RestartOne(many), sequential, [spec(us, "a", childRestart=policy),])  #185 (line in Coconut source)
        pid = await started("a")  #187 (line in Coconut source)
        await send(pid, order)  #188 (line in Coconut source)
        names = await starts(int(again))  #189 (line in Coconut source)
        there: T.Any = await lookupChild(sup, "a")  #190 (line in Coconut source)
        stats = await statistics(sup)  #191 (line in Coconut source)
        await shutdownAndWait(sup)  #192 (line in Coconut source)
        return pure((names, there, stats))  #193 (line in Coconut source)


    names, there, stats = on(talk())  #195 (line in Coconut source)
    assert names == (["a",] if again else [])  #196 (line in Coconut source)
    assert (isinstance)(there, Just) == left  #197 (line in Coconut source)
    assert not left or isRunning(T.cast(T.Any, there).x[0]) == again  #198 (line in Coconut source)
    assert stats.totalRestarts == int(again)  #199 (line in Coconut source)
    assert (stats.definedChildren, stats.runningChildren) == (int(left), int(again))  #200 (line in Coconut source)



def test_an_intrinsic_child_that_ends(on) -> None:  #203 (line in Coconut source)
    @do  #204 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #205 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #205 (line in Coconut source)
        us = await getSelfPid  #206 (line in Coconut source)
        sup = await start(RestartOne(many), sequential, [  #207 (line in Coconut source)
            spec(us, "a"), spec(us, "b", childRestart=Intrinsic())])  #208 (line in Coconut source)
        first = await started("a")  #210 (line in Coconut source)
        pid = await started("b")  #211 (line in Coconut source)
        reason = await end_of(sup, send(pid, "end"))  #212 (line in Coconut source)
        return pure((reason, await isProcessAlive(first)))  #213 (line in Coconut source)


    assert on(talk()) == (DiedNormal(), False)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_intrinsic_child_that_ends)  #203 (line in Coconut source)


def test_too_many_restarts(on) -> None:  #218 (line in Coconut source)
    @do  #219 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #220 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #220 (line in Coconut source)
        us = await getSelfPid  #221 (line in Coconut source)
        sup = await start(  #222 (line in Coconut source)
            RestartOne(limit(maxRestarts(1), seconds(10))), sequential, [spec(us, "a"),])  #223 (line in Coconut source)
        ref = await monitor(sup)  #225 (line in Coconut source)
        await send(await started("a"), "crash")  #226 (line in Coconut source)
        await send(await started("a"), "crash")  #227 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #228 (line in Coconut source)
        return pure(gone.reason)  #229 (line in Coconut source)


    assert "ReachedMaxRestartIntensity" in repr(on(talk()))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_too_many_restarts)  #218 (line in Coconut source)


def test_a_pause_after_too_many_restarts(on) -> None:  #234 (line in Coconut source)
    @do  #235 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #236 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #236 (line in Coconut source)
        us = await getSelfPid  #237 (line in Coconut source)
        sup = await start(RestartOne(limit(maxRestarts(1), milliSeconds(100))), sequential, [  #238 (line in Coconut source)
            spec(us, "a", childRestartDelay=Just(milliSeconds(300))),])  #239 (line in Coconut source)
        await send(await started("a"), "crash")  #241 (line in Coconut source)
        await send(await started("a"), "crash")  #242 (line in Coconut source)
        waiting = await waitUntil(sup, isRestarting)  #243 (line in Coconut source)
        already = await startChild(sup, "a")  #244 (line in Coconut source)
        pid = await started("a")  #245 (line in Coconut source)
        await send(pid, "end")  #246 (line in Coconut source)
        await started("a")  #247 (line in Coconut source)
        # (one that's stopped while it's waiting isn't started)
        running = await lookupChild(sup, "a")  #249 (line in Coconut source)
        await send(T.cast(T.Any, running).x[0].pid, "crash")  #250 (line in Coconut source)
        await waitUntil(sup, isRestarting)  #251 (line in Coconut source)
        await stopChild(sup, "a")  #252 (line in Coconut source)
        await sleep(milliSeconds(400))  #253 (line in Coconut source)
        last = await lookupChild(sup, "a")  #254 (line in Coconut source)
        await shutdownAndWait(sup)  #255 (line in Coconut source)
        return pure((waiting, already, T.cast(T.Any, last).x[0]))  #256 (line in Coconut source)


    waiting, already, last = on(talk())  #258 (line in Coconut source)
    assert already == ChildStartFailed(StartFailureAlreadyRunning(waiting))  #259 (line in Coconut source)
    assert last == ChildStopped()  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_pause_after_too_many_restarts)  #234 (line in Coconut source)


@do  #263 (line in Coconut source)
@_coconut_lazy_annotated  #264 (line in Coconut source)
async def waitUntil(sup: ProcessId, good: _coconut.typing.Callable[[ChildRef], bool]) -> Process[ChildRef]:  #264 (line in Coconut source)
    there: T.Any = await lookupChild(sup, "a")  #265 (line in Coconut source)
    if good(there.x[0]):  #266 (line in Coconut source)
        return pure(there.x[0])  #267 (line in Coconut source)
    await sleep(milliSeconds(5))  #268 (line in Coconut source)
    return waitUntil(sup, good)  #269 (line in Coconut source)


# Branches:



@pytest.mark.parametrize("strategy, names", [  #275 (line in Coconut source)
    (RestartAll(many, RestartEach(LeftToRight())), "abcd"),  #276 (line in Coconut source)
    (RestartAll(many, RestartEach(RightToLeft())), "dcba"),  #277 (line in Coconut source)
    (RestartAll(many, RestartInOrder(LeftToRight())), "abcd"),  #278 (line in Coconut source)
    (RestartAll(many, RestartInOrder(RightToLeft())), "dcba"),  #279 (line in Coconut source)
    (RestartAll(many, RestartRevOrder(LeftToRight())), "dcba"),  #280 (line in Coconut source)
    (RestartAll(many, RestartRevOrder(RightToLeft())), "abcd"),  #281 (line in Coconut source)
    (RestartLeft(many, RestartEach(LeftToRight())), "abc"),  #282 (line in Coconut source)
    (RestartLeft(many, RestartInOrder(RightToLeft())), "cba"),  #283 (line in Coconut source)
    (RestartRight(many, RestartEach(LeftToRight())), "cd"),  #284 (line in Coconut source)
    (RestartRight(many, RestartRevOrder(LeftToRight())), "dc")],  #285 (line in Coconut source)
    ids=[*"0123456789",])  #286 (line in Coconut source)
@_coconut_lazy_annotated  #287 (line in Coconut source)
def test_branches(on, strategy: RestartStrategy, names: str) -> None:  #287 (line in Coconut source)
    @do  #288 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #289 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #289 (line in Coconut source)
        us = await getSelfPid  #290 (line in Coconut source)
        sup = await start(strategy, sequential, [spec(us, name) for name in "abcd"])  #291 (line in Coconut source)
        first = await starts(4)  #292 (line in Coconut source)
        crashing = await lookupChild(sup, "c")  #293 (line in Coconut source)
        await send(T.cast(T.Any, crashing).x[0].pid, "crash")  #294 (line in Coconut source)
        again = await starts(len(names))  #295 (line in Coconut source)
        stats = await statistics(sup)  #296 (line in Coconut source)
        await shutdownAndWait(sup)  #297 (line in Coconut source)
        return pure((first, again, stats.runningChildren, stats.totalRestarts))  #298 (line in Coconut source)


    assert on(talk()) == ([*"abcd",], [*names,], 4, 1)  #300 (line in Coconut source)



def test_other_children_of_a_branch_that_ends(on) -> None:  #303 (line in Coconut source)
    """Those that aren't permanent don't make the others start again if they end normally."""  #304 (line in Coconut source)

    @do  #306 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #307 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #307 (line in Coconut source)
        us = await getSelfPid  #308 (line in Coconut source)
        sup = await start(RestartAll(many, RestartEach(LeftToRight())), sequential, [  #309 (line in Coconut source)
            spec(us, "a"),  #310 (line in Coconut source)
            spec(us, "b", childRestart=Transient()),  #311 (line in Coconut source)
            spec(us, "c", childRestart=Temporary()),  #312 (line in Coconut source)
            spec(us, "d", childRestart=Temporary())])  #313 (line in Coconut source)
        await started("a")  #315 (line in Coconut source)
        await send(await started("b"), "end")  #316 (line in Coconut source)
        await send(await started("c"), "crash")  #317 (line in Coconut source)
        quiet = await starts(1)  #318 (line in Coconut source)
        left: T.Any = await listChildren(sup)  #319 (line in Coconut source)
        await send(left[0][0].pid, "crash")  #320 (line in Coconut source)
        again = await starts(2)  #321 (line in Coconut source)
        last = await listChildren(sup)  #322 (line in Coconut source)
        await shutdownAndWait(sup)  #323 (line in Coconut source)
        return pure((quiet, [child[1].childKey for child in left], again, len(last)))  #324 (line in Coconut source)

    # (temporary ones are never started again, but one that was stopped is)

    assert on(talk()) == (["d",], ["a", "b", "d"], ["a", "b"], 2)  #327 (line in Coconut source)


# Adding and stopping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_children_of_a_branch_that_ends)  #303 (line in Coconut source)


def test_adding_and_stopping(on) -> None:  #333 (line in Coconut source)
    @do  #334 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #335 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #335 (line in Coconut source)
        us = await getSelfPid  #336 (line in Coconut source)
        sup = await start(restartOne, sequential, [])  #337 (line in Coconut source)
        added = await addChild(sup, spec(us, "a"))  #338 (line in Coconut source)
        twice = await addChild(sup, spec(us, "a"))  #339 (line in Coconut source)
        before = await starts(0)  #340 (line in Coconut source)
        first = await startChild(sup, "a")  #341 (line in Coconut source)
        pid = await started("a")  #342 (line in Coconut source)
        again = await startChild(sup, "a")  #343 (line in Coconut source)
        not_deleted = await deleteChild(sup, "a")  #344 (line in Coconut source)
        stopped = await stopChild(sup, "a")  #345 (line in Coconut source)
        alive = await isProcessAlive(pid)  #346 (line in Coconut source)
        stopped_again = await stopChild(sup, "a")  #347 (line in Coconut source)
        restarted = await restartChild(sup, "a")  #348 (line in Coconut source)
        new = await started("a")  #349 (line in Coconut source)
        stats = await statistics(sup)  #350 (line in Coconut source)
        await stopChild(sup, "a")  #351 (line in Coconut source)
        deleted = await deleteChild(sup, "a")  #352 (line in Coconut source)
        unknown = (  #353 (line in Coconut source)
            await startChild(sup, "a"),  #354 (line in Coconut source)
            await stopChild(sup, "a"),  #355 (line in Coconut source)
            await restartChild(sup, "a"),  #356 (line in Coconut source)
            await deleteChild(sup, "a"), await lookupChild(sup, "a"))  #357 (line in Coconut source)
        direct = await startNewChild(sup, spec(us, "b", childType=Supervisor()))  #359 (line in Coconut source)
        other = await started("b")  #360 (line in Coconut source)
        last = await statistics(sup)  #361 (line in Coconut source)
        await shutdownAndWait(sup)  #362 (line in Coconut source)
        assert (added, twice, before) == (  #363 (line in Coconut source)
            ChildAdded(ChildStopped()),  #364 (line in Coconut source)
            ChildFailedToStart(StartFailureDuplicateChild(ChildStopped())), [])  #365 (line in Coconut source)
        assert (first, again) == (  #368 (line in Coconut source)
            ChildStartOk(ChildRunning(pid)),  #369 (line in Coconut source)
            ChildStartFailed(StartFailureAlreadyRunning(ChildRunning(pid))))  #370 (line in Coconut source)
        assert (not_deleted, stopped, alive, stopped_again) == (  #372 (line in Coconut source)
            ChildNotStopped(ChildRunning(pid)), StopChildOk(), False, StopChildOk())  #373 (line in Coconut source)
        assert (restarted, deleted) == (  #375 (line in Coconut source)
            ChildRestartOk(ChildRunning(new)),  #376 (line in Coconut source)
            ChildDeleted())  #377 (line in Coconut source)
        assert stats == SupervisorStats(1, 0, 1, 1, 0, 1, 0)  #379 (line in Coconut source)
        assert unknown == (  #380 (line in Coconut source)
            ChildStartUnknownId(), StopChildUnknownId(), ChildRestartUnknownId(),  #381 (line in Coconut source)
            ChildNotFound(), nothing)  #382 (line in Coconut source)
        assert direct == ChildAdded(ChildRunning(other))  #384 (line in Coconut source)
        assert last == SupervisorStats(1, 1, 0, 1, 1, 0, 0)  #385 (line in Coconut source)
        return pure("done")  #386 (line in Coconut source)


    assert on(talk()) == "done"  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_adding_and_stopping)  #333 (line in Coconut source)


def test_names(on) -> None:  #391 (line in Coconut source)
    @do  #392 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #393 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #393 (line in Coconut source)
        us = await getSelfPid  #394 (line in Coconut source)
        sup = await start(RestartOne(many), sequential, [  #395 (line in Coconut source)
            spec(us, "a", childRegName=Just(LocalName("a child"))),  #396 (line in Coconut source)
            spec(us, "b", childRegName=Just(CustomRegister(mkClosure(tells)(us))))])  #397 (line in Coconut source)
        a = await started("a")  #399 (line in Coconut source)
        b = await started("b")  #400 (line in Coconut source)
        found = await whereis("a child")  #401 (line in Coconut source)
        told = await expect(ProcessId)  #402 (line in Coconut source)
        # (its name is another child's afterwards)
        await send(a, "crash")  #404 (line in Coconut source)
        new = await started("a")  #405 (line in Coconut source)
        now = await whereis("a child")  #406 (line in Coconut source)
        await shutdownAndWait(sup)  #407 (line in Coconut source)
        return pure((found == Just(a), told == b, now == Just(new)))  #408 (line in Coconut source)


    assert on(talk()) == (True, True, True)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #391 (line in Coconut source)


@remotable  #413 (line in Coconut source)
@_coconut_lazy_annotated  #414 (line in Coconut source)
def tells(who: ProcessId) -> (_coconut.typing.Callable[[ProcessId], Process[Unit]]):  #414 (line in Coconut source)
    return _coconut_partial(send, who)  #414 (line in Coconut source)


# Starting them otherwise:



def test_children_that_do_not_start(on) -> None:  #420 (line in Coconut source)
    @do  #421 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #422 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #422 (line in Coconut source)
        us = await getSelfPid  #423 (line in Coconut source)
        sup = await start(RestartOne(many), sequential, [])  #424 (line in Coconut source)
        await startNewChild(sup, ChildSpec("i", mkClosure(ignored)(())))  #425 (line in Coconut source)
        await sleep(milliSeconds(50))  #426 (line in Coconut source)
        there: T.Any = await lookupChild(sup, "i")  #427 (line in Coconut source)
        gone = await deleteChild(sup, "i")  #428 (line in Coconut source)
        unknown: Closure[T.Any] = Closure(staticLabel("nobody:knows"), b"")  #429 (line in Coconut source)
        bad: T.Any = await startNewChild(sup, ChildSpec("u", unknown))  #430 (line in Coconut source)
        none = await lookupChild(sup, "u")  #431 (line in Coconut source)
        await startNewChild(  #432 (line in Coconut source)
            sup, ChildSpec("t", mkClosure(failed)(()), childRestart=Temporary()))  #433 (line in Coconut source)
        await sleep(milliSeconds(50))  #435 (line in Coconut source)
        left = await listChildren(sup)  #436 (line in Coconut source)
        await shutdownAndWait(sup)  #437 (line in Coconut source)
        return pure((there.x[0], gone, bad.failure, none, left))  #438 (line in Coconut source)


    there, gone, bad, none, left = on(talk())  #440 (line in Coconut source)
    assert (there, gone, none, left) == (  #441 (line in Coconut source)
        ChildStartIgnored(),  #442 (line in Coconut source)
        ChildDeleted(),  #443 (line in Coconut source)
        nothing, [])  #444 (line in Coconut source)
    assert (isinstance)(bad, StartFailureBadClosure)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_children_that_do_not_start)  #420 (line in Coconut source)


@pytest.mark.parametrize("specs, why", [  #450 (line in Coconut source)
    ([ChildSpec("u", Closure(staticLabel("nobody:knows"), b"")),], "BadClosure"), (  #451 (line in Coconut source)
        [ChildSpec("a", mkClosure(ignored)(())), ChildSpec("a", mkClosure(ignored)(()))],  #453 (line in Coconut source)
        "Duplicate")]  #454 (line in Coconut source)
    , ids=["closure", "duplicate"])  #456 (line in Coconut source)
@_coconut_lazy_annotated  #457 (line in Coconut source)
def test_supervisors_that_do_not_start(on, specs: T.List[ChildSpec], why: str) -> None:  #457 (line in Coconut source)
    @do  #458 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #459 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #459 (line in Coconut source)
        waits = await spawnLocal(  #460 (line in Coconut source)
            expect(str).__bind__(lambda _: run_(restartOne, sequential, specs)))  #461 (line in Coconut source)
        return end_of(waits, send(waits, "go"))  #463 (line in Coconut source)


    assert why in repr(on(talk()))  #465 (line in Coconut source)



@remotable  #468 (line in Coconut source)
@_coconut_lazy_annotated  #469 (line in Coconut source)
def creates(who: ProcessId) -> (_coconut.typing.Callable[[ProcessId], Process[(_coconut.typing.Tuple[ProcessId, Message])]]):  #469 (line in Coconut source)
    return lambda sup: (  #469 (line in Coconut source)
        spawnLocal(link(sup).__bind__(lambda _: child(who, "made"))).__fmap__(  #470 (line in Coconut source)
            lambda pid: (pid, UnencodedMessage("extra"))))  #471 (line in Coconut source)



def test_children_that_start_by_themselves(on) -> None:  #476 (line in Coconut source)
    @do  #477 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #478 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #478 (line in Coconut source)
        us = await getSelfPid  #479 (line in Coconut source)
        sup = await start(RestartOne(many), sequential, [  #480 (line in Coconut source)
            ChildSpec("made", CreateHandle(mkClosure(creates)(us))),])  #481 (line in Coconut source)
        pid = await started("made")  #483 (line in Coconut source)
        there: T.Any = await lookupChild(sup, "made")  #484 (line in Coconut source)
        await send(pid, "crash")  #485 (line in Coconut source)
        new = await started("made")  #486 (line in Coconut source)
        await shutdownAndWait(sup)  #487 (line in Coconut source)
        return pure((  #488 (line in Coconut source)
            there.x[0].pid == pid,  #489 (line in Coconut source)
            unwrapMessage(str, there.x[0].extra),  #490 (line in Coconut source)
            await isProcessAlive(new)))  #491 (line in Coconut source)


    assert on(talk()) == (True, Just("extra"), False)  #494 (line in Coconut source)


# Shutting down:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_children_that_start_by_themselves)  #476 (line in Coconut source)


@pytest.mark.parametrize("mode", [  #500 (line in Coconut source)
    SequentialShutdown(LeftToRight()),  #501 (line in Coconut source)
    SequentialShutdown(RightToLeft()),  #502 (line in Coconut source)
    ParallelShutdown()],  #503 (line in Coconut source)
    ids=["left", "right", "parallel"])  #504 (line in Coconut source)
@_coconut_lazy_annotated  #505 (line in Coconut source)
def test_shutting_down(on, mode: ShutdownMode) -> None:  #505 (line in Coconut source)
    @do  #506 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #507 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #507 (line in Coconut source)
        us = await getSelfPid  #508 (line in Coconut source)
        sup = await start(RestartOne(many), mode, [spec(us, name) for name in "abc"])  #509 (line in Coconut source)
        pids = await mapM(started, [*"abc",])  #510 (line in Coconut source)
        refs = await mapM(monitor, pids)  #511 (line in Coconut source)
        reason = await end_of(sup, shutdown(sup))  #512 (line in Coconut source)
        gone = await mapM(  #513 (line in Coconut source)
            lambda _: receiveWait([matchIf(ProcessMonitorNotification, lambda _: True, pure),]),  #514 (line in Coconut source)
            pids)  #515 (line in Coconut source)
        return pure((reason, [[*pids,].index(msg.pid) for msg in gone]))  #517 (line in Coconut source)


    reason, order = on(talk())  #519 (line in Coconut source)
    assert reason == DiedNormal() and sorted(order) == [0, 1, 2]  #520 (line in Coconut source)
    assert mode == ParallelShutdown() or order == (  #521 (line in Coconut source)
        [0, 1, 2] if mode == SequentialShutdown(LeftToRight()) else [2, 1, 0])  #522 (line in Coconut source)



@pytest.mark.parametrize(  #526 (line in Coconut source)
    "policy",  #527 (line in Coconut source)
    [StopTimeout(Delay(milliSeconds(50))), StopImmediately()],  #528 (line in Coconut source)
    ids=["asked", "killed"])  #529 (line in Coconut source)
@_coconut_lazy_annotated  #531 (line in Coconut source)
def test_a_child_that_does_not_stop(on, policy: ChildStopPolicy) -> None:  #531 (line in Coconut source)
    @do  #532 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #533 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #533 (line in Coconut source)
        us = await getSelfPid  #534 (line in Coconut source)
        sup = await start(restartOne, sequential, [  #535 (line in Coconut source)
            ChildSpec("s", mkClosure(stubborn)(us), childStop=policy),])  #536 (line in Coconut source)
        pid = await started("stubborn")  #538 (line in Coconut source)
        reason = await end_of(pid, stopChild(sup, "s"))  #539 (line in Coconut source)
        await shutdownAndWait(sup)  #540 (line in Coconut source)
        return pure(reason)  #541 (line in Coconut source)


    assert "StoppedBySupervisor" in repr(on(talk()))  #543 (line in Coconut source)


# Together with managed processes:



@remotable  #549 (line in Coconut source)
@_coconut_tco  #550 (line in Coconut source)
@_coconut_lazy_annotated  #550 (line in Coconut source)
def echo_server(name: str) -> Process[Unit]:  #550 (line in Coconut source)
    return _coconut_tail_call_of(serve)((),  #550 (line in Coconut source)
        lambda _: Process.__pure__(  #552 (line in Coconut source)
            InitStop("bad name") if name == "bad" else InitOk((), Infinity())),  #553 (line in Coconut source)
        ProcessDefinition(  #555 (line in Coconut source)
            apiHandlers=[handleCall_(str, lambda s: pure(s + "!")),],  #556 (line in Coconut source)
            infoHandlers=[handleInfo(int, lambda _, n: stop(  #557 (line in Coconut source)
                ExitNormal() if n == 0 else ExitOther("told to"))),]))  #558 (line in Coconut source)



@remotable  #564 (line in Coconut source)
@_coconut_tco  #565 (line in Coconut source)
@_coconut_lazy_annotated  #565 (line in Coconut source)
def tree(_: Unit) -> Process[Unit]:  #565 (line in Coconut source)
    return _coconut_tail_call_of(run_)(RestartOne(many), ParallelShutdown(), [  #565 (line in Coconut source)
        ChildSpec(  #566 (line in Coconut source)
            "echo",  #567 (line in Coconut source)
            mkClosure(echo_server)("echo"),  #568 (line in Coconut source)
            childRegName=Just(LocalName("echo")),  #569 (line in Coconut source)
            childRestart=Transient()),])  #570 (line in Coconut source)



@_coconut_tco  #575 (line in Coconut source)
def named(name: str, old: Maybe[ProcessId]=nothing) -> Process[Maybe[ProcessId]]:  #575 (line in Coconut source)
    """Waits until a process other than the old one has a name."""  #576 (line in Coconut source)
    return _coconut_tail_call_of(whereis(name).__bind__)(lambda pid: (  #577 (line in Coconut source)
        pure(pid)  #578 (line in Coconut source)
        if isJust(pid) and pid != old  #579 (line in Coconut source)
        else seqM(sleep(milliSeconds(5)), named(name, old))))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #575 (line in Coconut source)


def test_a_tree_with_a_server(on) -> None:  #584 (line in Coconut source)
    @do  #585 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #586 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #586 (line in Coconut source)
        sup = await start(  #587 (line in Coconut source)
            RestartOne(many),  #588 (line in Coconut source)
            sequential,  #589 (line in Coconut source)
            [ChildSpec("t", mkClosure(tree)(()), childType=Supervisor()),])  #590 (line in Coconut source)
        old: T.Any = await named("echo")  #592 (line in Coconut source)
        first = await call(str, Registered("echo"), "a")  #593 (line in Coconut source)
        # (an ExitOther isn't a normal end, so it's there again)
        await send(old.x, 1)  #595 (line in Coconut source)
        new: T.Any = await named("echo", old)  #596 (line in Coconut source)
        second = await call(str, Registered("echo"), "b")  #597 (line in Coconut source)
        await shutdownAndWait(sup)  #598 (line in Coconut source)
        await sleep(milliSeconds(50))  #599 (line in Coconut source)
        return pure((first, second, old == new, await isProcessAlive(new.x)))  #600 (line in Coconut source)


    assert on(talk()) == ("a!", "b!", False, False)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_tree_with_a_server)  #584 (line in Coconut source)


def test_how_many() -> None:  #605 (line in Coconut source)
    assert maxRestarts(3) == MaxRestarts(3)  #606 (line in Coconut source)
    assert getRestartIntensity(restartLeft) == defaultLimits  #607 (line in Coconut source)
    with pytest.raises(ErrorCall):  #608 (line in Coconut source)
        maxRestarts(-1)  #609 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_how_many)  #605 (line in Coconut source)
