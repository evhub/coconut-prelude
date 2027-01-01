#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x864494d2

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/EventLoop.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript.EventLoop (the threepenny-gui package): what goes on between
the server and one window, for as long as it's open.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #22 (line in Coconut source)
from prelude.Control.Exception import catch  #23 (line in Coconut source)
from prelude.Control.Exception import finally_  #23 (line in Coconut source)
from prelude.Control.Exception import onException  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Control.Monad import forever  #24 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #25 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #25 (line in Coconut source)
from prelude.Foreign.JavaScript.CallBuffer import flushCallBuffer  #26 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import CallEval  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import ClientMsg  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import clientMsg  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Comm  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Debug  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Event  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Exception_  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import JavaScriptException  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import newPartialWindow  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Quit  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import readComm  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import RequestInfo  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Result  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import RunEval  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Server  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import ServerMsg  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Timestamp  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Window  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import WindowClosed  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import writeServer  #27 (line in Coconut source)
from prelude.Foreign.RemotePtr import lookup  #49 (line in Coconut source)
from prelude.Foreign.RemotePtr import withRemotePtr  #49 (line in Coconut source)


#: type EventLoop = Server -> RequestInfo -> Comm -> IO ()
if TYPE_CHECKING:  #53 (line in Coconut source)
    EventLoop = _coconut.TypeAliasType("EventLoop", '_coconut.typing.Callable[[Server, RequestInfo, Comm], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    EventLoop = _coconut_type_alias('EventLoop', '_coconut.typing.Callable[[Server, RequestInfo, Comm], IO[T.Any]]', _coconut.globals())  #53 (line in Coconut source)



#: how often everything that's waiting is sent, in microseconds
flushPeriod = 300000  #57 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    _Answer = _coconut.TypeAliasType("_Answer", 'Either[str, T.Any]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _Answer = _coconut_type_alias('_Answer', 'Either[str, T.Any]', _coconut.globals())  #60 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def _if_open(comm: Comm, action: STM[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #63 (line in Coconut source)
    """Do action, or throw an error once the connection is closed."""  #64 (line in Coconut source)
    return _coconut_tail_call_of(atomically(readTVar(comm.commOpen).__bind__(  #65 (line in Coconut source)
        lambda still_open: action.__fmap__(Just) if still_open else STM.__pure__(nothing)  #66 (line in Coconut source)
        )).__bind__)(_or_broken)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_open)  #63 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _or_broken(result: Maybe[T.Any]) -> IO[T.Any]:  #70 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #72 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #72 (line in Coconut source)
            return IO.__pure__(x)  #72 (line in Coconut source)
        return throwIO(WindowClosed(  #73 (line in Coconut source)
            "Foreign.JavaScript: Browser <-> Server communication broken."))  #74 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Maybe[T.Any]', "return": 'IO[T.Any]'})  #70 (line in Coconut source)
    def _or_broken(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(WindowClosed(  #73 (line in Coconut source)
                    "Foreign.JavaScript: Browser <-> Server communication broken."))  #74 (line in Coconut source)



        if not _coconut_match_check_0:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_broken', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)




def eventLoop(initialize: _coconut.typing.Callable[[Window], IO[T.Any]]) -> EventLoop:  #78 (line in Coconut source)
    """
    eventLoop :: (Window -> IO void) -> EventLoop
    -- initialize a window, and then run its handlers for events, one after
    --  another, until it's closed or one of them throws an exception
    """  #83 (line in Coconut source)
    return _coconut_partial(_event_loop, initialize)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventLoop)  #78 (line in Coconut source)


@do  #87 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
async def _event_loop(  #88 (line in Coconut source)
    initialize: _coconut.typing.Callable[[Window], IO[T.Any]],  #89 (line in Coconut source)
    server: Server,  #90 (line in Coconut source)
    info: RequestInfo,  #91 (line in Coconut source)
    comm: Comm  #92 (line in Coconut source)
    ) -> IO[T.Any]:  #93 (line in Coconut source)
    events: TQueue[Event] = await newTQueueIO  #94 (line in Coconut source)
    answers: TQueue[_Answer] = await newTQueueIO  #95 (line in Coconut source)
    calls: TQueue[(_coconut.typing.Tuple[Maybe[TMVar[_Answer]], ServerMsg])] = await newTQueueIO  #96 (line in Coconut source)
    disconnected = await newTVarIO(IO.__pure__(()))  #97 (line in Coconut source)
    partial = await newPartialWindow  #98 (line in Coconut source)

    @_coconut_tco  #100 (line in Coconut source)
    def run(msg: ServerMsg) -> IO[T.Any]:  #100 (line in Coconut source)
        return _coconut_tail_call_of(_if_open)(  #100 (line in Coconut source)
            comm, writeTQueue(calls, (nothing, msg)))  #101 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"ServerMsg": lambda: ServerMsg, "IO": lambda: IO, "T": lambda: T})  #100 (line in Coconut source)


    window = partial._replace(  #104 (line in Coconut source)
        getServer=server,  #105 (line in Coconut source)
        getCookies=info,  #106 (line in Coconut source)
        runEval=_coconut_base_compose(RunEval, (run, 0, False)),  #107 (line in Coconut source)
        callEval=_coconut_base_compose(CallEval, (_coconut_partial(_call, comm, calls), 0, False)),  #108 (line in Coconut source)
        debug=_coconut_base_compose(Debug, (_coconut_partial(writeServer, comm), 0, False), (_coconut_partial(_if_open, comm), 0, False)),  #109 (line in Coconut source)
        timestamp=run(Timestamp()),  #110 (line in Coconut source)
        onDisconnect=_coconut_base_compose(_coconut_partial(writeTVar, disconnected), (atomically, 0, False)))  #111 (line in Coconut source)
    # (one at a time, so that the answers are in the order of the calls)
    speaking = forever(atomically(_next_call(comm, calls)).__bind__(  #114 (line in Coconut source)
        lambda waiting: atomically(_answer(waiting, answers))))  #115 (line in Coconut source)
    listening = forever(  #117 (line in Coconut source)
        atomically(readComm(comm)).__bind__(_coconut_partial(_heard, server, events, answers)))  #118 (line in Coconut source)
    flushing = forever(threadDelay(flushPeriod).__bind__(lambda _: flushCallBuffer(window)))  #120 (line in Coconut source)
    everything = (  #121 (line in Coconut source)
        (finally_)(  #125 (line in Coconut source)
        (finally_)(  #124 (line in Coconut source)
        (finally_)(  #123 (line in Coconut source)
        initialize(window).__bind__(lambda _: _handle_events(window, comm, events)),  #122 (line in Coconut source)
        comm.commClose),  #123 (line in Coconut source)
        server.sLog("Foreign.JavaScript: Browser window disconnected.")),  #124 (line in Coconut source)
        atomically(readTVar(disconnected)).__bind__(ident)))  #125 (line in Coconut source)
    return _logging_errors(server, withRemotePtr(window.root, lambda _, _unit: (  #127 (line in Coconut source)
        withAsync(  #128 (line in Coconut source)
            listening,  #129 (line in Coconut source)
            lambda _: withAsync(  #130 (line in Coconut source)
                speaking, lambda _: withAsync(flushing, lambda _: everything))))))  #131 (line in Coconut source)



@_coconut_tco  #137 (line in Coconut source)
def _logging_errors(server: Server, action: IO[T.Any]) -> IO[T.Any]:  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def logged(exc: Exception) -> IO[T.Any]:  #138 (line in Coconut source)
        if (isinstance)(exc, WindowClosed):  #139 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(())  #139 (line in Coconut source)
        return _coconut_tail_call_of(server.sLog)(f"{type(exc).__name__}: {exc}")  #140 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged, None, lambda: {"Exception": lambda: Exception, "IO": lambda: IO, "T": lambda: T})  #138 (line in Coconut source)


    return _coconut_tail_call_of((catch))(action, logged)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logging_errors)  #137 (line in Coconut source)


@do  #146 (line in Coconut source)
@_coconut_lazy_annotated  #147 (line in Coconut source)
async def _call(  #147 (line in Coconut source)
    comm: Comm,  #148 (line in Coconut source)
    calls: TQueue[(_coconut.typing.Tuple[Maybe[TMVar[_Answer]], ServerMsg])],  #149 (line in Coconut source)
    msg: ServerMsg  #150 (line in Coconut source)
    ) -> IO[T.Any]:  #151 (line in Coconut source)
    ref: TMVar[_Answer] = await newEmptyTMVarIO  #152 (line in Coconut source)
    await _if_open(comm, writeTQueue(calls, (Just(ref), msg)))  #153 (line in Coconut source)
    answer = await _if_open(comm, takeTMVar(ref))  #154 (line in Coconut source)
    return _answered(answer)  #155 (line in Coconut source)



if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _answered(answer: _Answer) -> IO[T.Any]:  #158 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #158 (line in Coconut source)
            if _coconut.isinstance(answer, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(answer, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #158 (line in Coconut source)
                pass  #158 (line in Coconut source)
            else:  #158 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #158 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut.isinstance(answer, Left):  #160 (line in Coconut source)
            error = _coconut.data_fields_tuple(_coconut.fields_of(Left)(answer))[0]  #160 (line in Coconut source)
            return throwIO(JavaScriptException(error))  #160 (line in Coconut source)
        if _coconut.isinstance(answer, Right):  #161 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(answer))[0]  #161 (line in Coconut source)
            return IO.__pure__(x)  #161 (line in Coconut source)


        raise _coconut.NotImplementedError  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": '_Answer', "return": 'IO[T.Any]'})  #158 (line in Coconut source)
    def _answered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_1:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #160 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_error = _coconut_match_temp_3[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #160 (line in Coconut source)
                        _coconut_match_check_1 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                error = _coconut_match_set_name_error  #160 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(JavaScriptException(error))  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #161 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #161 (line in Coconut source)
                        _coconut_match_check_1 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #161 (line in Coconut source)



        if not _coconut_match_check_1:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answered', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #158 (line in Coconut source)




@_coconut_tco  #164 (line in Coconut source)
def _next_call(comm: Comm, calls: TQueue[T.Any]) -> STM[T.Any]:  #164 (line in Coconut source)
    return _coconut_tail_call_of(readTQueue(calls).__bind__)(  #165 (line in Coconut source)
        lambda asked: writeServer(comm, asked[1]).__fmap__(const(asked[0])))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_call)  #164 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _answer(waiting: Maybe[TMVar[_Answer]], answers: TQueue[_Answer]) -> STM[T.Any]:  #170 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if _coconut.isinstance(waiting, Just):  #172 (line in Coconut source)
            ref = _coconut.data_fields_tuple(_coconut.fields_of(Just)(waiting))[0]  #172 (line in Coconut source)
            return readTQueue(answers).__bind__(_coconut_partial(putTMVar, ref))  #172 (line in Coconut source)
        return STM.__pure__(())  #173 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('1 waiting, answers', {"waiting": 'Maybe[TMVar[_Answer]]', "answers": 'TQueue[_Answer]', "return": 'STM[T.Any]'})  #170 (line in Coconut source)
    def _answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("answers" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("answers")  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #172 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    _coconut_match_set_name_answers = _coconut_match_temp_7  #172 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_8[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_2 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #172 (line in Coconut source)
                        _coconut_match_check_2 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #172 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #172 (line in Coconut source)

                return _coconut_tail_call_of(readTQueue(answers).__bind__)(_coconut_partial(putTMVar, ref))  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2:  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)(())  #173 (line in Coconut source)



        if not _coconut_match_check_2:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #170 (line in Coconut source)




@_coconut_tco  #176 (line in Coconut source)
def _heard(  #176 (line in Coconut source)
    server: Server,  #177 (line in Coconut source)
    events: TQueue[Event],  #178 (line in Coconut source)
    answers: TQueue[_Answer],  #179 (line in Coconut source)
    value: T.Any  #180 (line in Coconut source)
    ) -> IO[T.Any]:  #181 (line in Coconut source)
    """Pass on a message from the browser. If it's not one that this knows, say so, and go on."""  #182 (line in Coconut source)
    try:  #183 (line in Coconut source)
        msg = clientMsg(value)  #184 (line in Coconut source)
    except ValueError as exc:  #185 (line in Coconut source)
        return _coconut_tail_call_of(server.sLog)(str(exc))  #186 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)(events, answers, msg)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heard)  #176 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _sorted(events: TQueue[Event], answers: TQueue[_Answer], msg: ClientMsg) -> IO[T.Any]:  #190 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #190 (line in Coconut source)
            if _coconut.isinstance(msg, _coconut.unhandled_data_type(Event, 2)[0] or Event) or _coconut.isinstance(msg, _coconut.unhandled_data_type(Result, 1)[0] or Result) or _coconut.isinstance(msg, _coconut.unhandled_data_type(Exception_, 1)[0] or Exception_) or _coconut.isinstance(msg, _coconut.unhandled_data_type(Quit, 0)[0] or Quit):  #190 (line in Coconut source)
                pass  #190 (line in Coconut source)
            else:  #190 (line in Coconut source)
                _coconut.match_must_be_total(msg)  #190 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Event, 'Event', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Result, 'Result', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Exception_, 'Exception_', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Quit, 'Quit', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        if _coconut.isinstance(msg, Event):  #192 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Event)(msg))[0]  #192 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Event)(msg))[1]  #192 (line in Coconut source)
            return atomically(  #192 (line in Coconut source)
                writeTQueue(events, Event(name, args)))  #193 (line in Coconut source)
        if _coconut.isinstance(msg, Result):  #195 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Result)(msg))[0]  #195 (line in Coconut source)
            return atomically(writeTQueue(answers, Right(x)))  #195 (line in Coconut source)
        if _coconut.isinstance(msg, Exception_):  #196 (line in Coconut source)
            error = _coconut.data_fields_tuple(_coconut.fields_of(Exception_)(msg))[0]  #196 (line in Coconut source)
            return atomically(writeTQueue(answers, Left(error)))  #196 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Quit, _coconut.typing.cast(Quit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #197 (line in Coconut source)
        if _coconut.is_instance(msg, _coconut_case_instance_0):  #197 (line in Coconut source)
            return IO.__pure__(())  #197 (line in Coconut source)


        raise _coconut.NotImplementedError  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('3 events, answers, msg', {"events": 'TQueue[Event]', "answers": 'TQueue[_Answer]', "msg": 'ClientMsg', "return": 'IO[T.Any]'})  #190 (line in Coconut source)
    def _sorted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        if not _coconut_match_check_3:  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("events" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Event if TYPE_CHECKING or _coconut_type(Event) is _coconut_type else _coconut_checkable(Event)):  #192 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Event, 'Event', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #192 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_10[1]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_3 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #192 (line in Coconut source)
                        _coconut_match_check_3 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_9, Event, 'Event', 2, ())  #192 (line in Coconut source)
            if _coconut_match_check_3:  #192 (line in Coconut source)
                events = _coconut_match_set_name_events  #192 (line in Coconut source)
                name = _coconut_match_set_name_name  #192 (line in Coconut source)
                args = _coconut_match_set_name_args  #192 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(  #192 (line in Coconut source)
                    writeTQueue(events, Event(name, args)))  #193 (line in Coconut source)

        if not _coconut_match_check_3:  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("answers" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_answers = _coconut_match_args[1]  #195 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result)):  #195 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Result, 'Result', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_3 = True  #195 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #195 (line in Coconut source)
                        _coconut_match_check_3 = None  #195 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_11, Result, 'Result', 1, ())  #195 (line in Coconut source)
            if _coconut_match_check_3:  #195 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(writeTQueue(answers, Right(x)))  #195 (line in Coconut source)

        if not _coconut_match_check_3:  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("answers" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_answers = _coconut_match_args[1]  #196 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Exception_ if TYPE_CHECKING or _coconut_type(Exception_) is _coconut_type else _coconut_checkable(Exception_)):  #196 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Exception_, 'Exception_', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_error = _coconut_match_temp_14[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_3 = True  #196 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #196 (line in Coconut source)
                        _coconut_match_check_3 = None  #196 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_13, Exception_, 'Exception_', 1, ())  #196 (line in Coconut source)
            if _coconut_match_check_3:  #196 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #196 (line in Coconut source)
                error = _coconut_match_set_name_error  #196 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(writeTQueue(answers, Left(error)))  #196 (line in Coconut source)

        if not _coconut_match_check_3:  #197 (line in Coconut source)
            if _coconut_match_args_len == 3:  #197 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Quit if TYPE_CHECKING or _coconut_type(Quit) is _coconut_type else _coconut_checkable(Quit)):  #197 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Quit, 'Quit', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_3 = True  #197 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #197 (line in Coconut source)
                        _coconut_match_check_3 = None  #197 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_15, Quit, 'Quit', 0, ())  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #197 (line in Coconut source)



        if not _coconut_match_check_3:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sorted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #190 (line in Coconut source)




@_coconut_tco  #200 (line in Coconut source)
def _handle_events(window: Window, comm: Comm, events: TQueue[Event]) -> IO[T.Any]:  #200 (line in Coconut source)
    return _coconut_tail_call_of(atomically(readTVar(comm.commOpen).__bind__(  #201 (line in Coconut source)
            lambda still_open: readTQueue(events).__fmap__(Just) if still_open else STM.__pure__(  #202 (line in Coconut source)
                nothing)  #203 (line in Coconut source)
        )).__bind__)(lambda found: _handle_next(window, comm, events, found))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_events)  #200 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _handle_next(window: Window, comm: Comm, events: TQueue[Event], found: Maybe[Event]) -> IO[T.Any]:  #209 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #216 (line in Coconut source)
            event = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #216 (line in Coconut source)
            return (((onException)(_handle_event(window, event), comm.commClose))  #217 (line in Coconut source)
                .__bind__(lambda _: _handle_events(window, comm, events)))  #218 (line in Coconut source)
        return IO.__pure__(())  #220 (line in Coconut source)


else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('4 window, comm, events, found', {"window": 'Window', "comm": 'Comm', "events": 'TQueue[Event]', "found": 'Maybe[Event]', "return": 'IO[T.Any]'})  #209 (line in Coconut source)
    def _handle_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_4:  #216 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("window" not in _coconut_match_kwargs) and ("comm" not in _coconut_match_kwargs) and ("events" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_set_name_comm = _coconut_match_args[1]  #216 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_args[2]  #216 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #216 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_18[0]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_4 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #216 (line in Coconut source)
                        _coconut_match_check_4 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #216 (line in Coconut source)
            if _coconut_match_check_4:  #216 (line in Coconut source)
                window = _coconut_match_set_name_window  #216 (line in Coconut source)
                comm = _coconut_match_set_name_comm  #216 (line in Coconut source)
                events = _coconut_match_set_name_events  #216 (line in Coconut source)
                event = _coconut_match_set_name_event  #216 (line in Coconut source)

                return _coconut_tail_call_of(((onException)(_handle_event(window, event), comm.commClose))  #217 (line in Coconut source)
                    .__bind__)(lambda _: _handle_events(window, comm, events))  #218 (line in Coconut source)

        if not _coconut_match_check_4:  #220 (line in Coconut source)
            if _coconut_match_args_len == 4:  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_4 = True  #220 (line in Coconut source)
            if _coconut_match_check_4:  #220 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #220 (line in Coconut source)



        if not _coconut_match_check_4:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle_next', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #209 (line in Coconut source)




@_coconut_tco  #223 (line in Coconut source)
def _handle_event(window: Window, event: Event) -> IO[T.Any]:  #223 (line in Coconut source)
    return _coconut_tail_call_of(lookup(event.name, window.wEventHandlers).__bind__)(lambda found: (  #224 (line in Coconut source)
        withRemotePtr(found.x, lambda _, handler: handler(event.arguments))  #225 (line in Coconut source)
        if (isinstance)(found, Just)  #226 (line in Coconut source)
        else IO.__pure__(())))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_event)  #223 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "EventLoop",  #232 (line in Coconut source)
    "eventLoop",  #233 (line in Coconut source)
    "flushPeriod"]  #234 (line in Coconut source)
