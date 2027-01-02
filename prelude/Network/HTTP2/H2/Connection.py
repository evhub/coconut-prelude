#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7afa544

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Connection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Connection: a connection from its first frame to its last.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.ioerror import isResourceVanishedError  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import registerDelay  #12 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #13 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #13 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Monad.STM import check  #13 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #13 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #13 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #13 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #13 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #13 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ErrorCode  #16 (line in Coconut source)
from prelude.Network.HTTP2.Frame import InternalError  #16 (line in Coconut source)
from prelude.Network.HTTP2.Frame import NoError  #16 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Context  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import endStreams  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import goAway  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import sendPing  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import stopWorkers  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import within  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Receiver import receive  #20 (line in Coconut source)
from prelude.Network.HTTP2.H2.Sender import send  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import BadThingHappen  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionErrorIsReceived  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionErrorIsSent  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsReset  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import HTTP2Error  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import StreamErrorIsSent  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import sendAllGivingUp  #22 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import isIdling  #33 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import watch  #33 (line in Coconut source)


@do  #36 (line in Coconut source)
@_coconut_lazy_annotated  #37 (line in Coconut source)
async def _received(  #37 (line in Coconut source)
    ctx: Context,  #38 (line in Coconut source)
    done: TVar[Maybe[BaseException]],  #39 (line in Coconut source)
    err: BaseException  #40 (line in Coconut source)
    ) -> STM[T.Any]:  #41 (line in Coconut source)
    await writeTVar(done, Just(err))  #42 (line in Coconut source)
    return modifyTVar(ctx.outgoing, ((lambda _coconut_obj: _coconut_obj._replace(isDone=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", isDone=True)))  #43 (line in Coconut source)



@_coconut_tco  #46 (line in Coconut source)
def finish(ctx: Context) -> STM[T.Any]:  #46 (line in Coconut source)
    """Ends a connection once everything is sent."""  #47 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(ctx.outgoing, ((lambda _coconut_obj: _coconut_obj._replace(isDone=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", isDone=True)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish)  #46 (line in Coconut source)


def runConnection(ctx: Context, conclude: _coconut.typing.Callable[[_coconut.typing.Optional[BaseException]], T.Any]) -> T.Any:  #51 (line in Coconut source)
    """
    Runs a connection, with the sender in this thread. conclude is called
    with why it's over, or None if finish was, and with everything still
    there; what it gives (or raises) is the result, once the threads are
    done.
    """  #57 (line in Coconut source)
    done = unIO(newTVarIO(_RUNNING))  #58 (line in Coconut source)
    receiver = unIO(forkIO(  #59 (line in Coconut source)
        IO(lambda: receive(ctx)).__bind__(lambda err: atomically(_received(ctx, done, err)))))  #60 (line in Coconut source)
    guard = (  #62 (line in Coconut source)
        Just(unIO(forkIO(watch(  #63 (line in Coconut source)
            ctx.watchdog, lambda: unIO(atomically(sendPing(ctx, b"keepaliv")))))))  #64 (line in Coconut source)
        if ctx.watchdog.isWatching  #66 (line in Coconut source)
        else nothing)  #67 (line in Coconut source)
    try:  #69 (line in Coconut source)
        try:  #70 (line in Coconut source)
            failure = send(ctx)  #71 (line in Coconut source)
            ended = unIO(readTVarIO(done))  #72 (line in Coconut source)
            return conclude(  #73 (line in Coconut source)
                ((ended.x if (isinstance)(ended, Just) else None) if failure is None else failure))  #74 (line in Coconut source)
        except BaseException as err:  #76 (line in Coconut source)
            if not (_coconut.isinstance)(err, Exception):  #77 (line in Coconut source)
                farewell(ctx, NoError, b"maybe timeout by manager")  #78 (line in Coconut source)
            unIO(atomically(endStreams(ctx, err)))  #79 (line in Coconut source)
            raise  #80 (line in Coconut source)
    finally:  #81 (line in Coconut source)
        unIO(atomically(endStreams(ctx, ConnectionIsClosed())))  #82 (line in Coconut source)
        if (isinstance)(guard, Just):  #83 (line in Coconut source)
            unIO(forkIO(killThread(guard.x)))  #84 (line in Coconut source)
        stopWorkers(ctx)  #85 (line in Coconut source)
        if not within(1000000  #86 (line in Coconut source)
            , readTVar(done).__bind__(lambda err: check((isinstance)(err, Just)))):  #87 (line in Coconut source)
            # (it can't be interrupted, so it ends whenever it can)
            unIO(forkIO(killThread(receiver)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConnection)  #51 (line in Coconut source)


_RUNNING: Maybe[BaseException] = Nothing()  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


def farewell(ctx: Context, code: ErrorCode, reason: bytes) -> None:  #96 (line in Coconut source)
    """Says goodbye, if the other side takes it within a second."""  #97 (line in Coconut source)
    late = unIO(registerDelay(1000000))  #98 (line in Coconut source)
    frames = goAway(ctx, unIO(readTVarIO(ctx.table)).admitted, code, reason)  #99 (line in Coconut source)
    safe_call(sendAllGivingUp, ctx.config, frames, readTVar(late).__bind__(check))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(farewell)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def isNormal(ctx: Context, err: _coconut.typing.Optional[BaseException]) -> bool:  #103 (line in Coconut source)
    """Whether a connection ended as it should."""  #104 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        return (err is None  #106 (line in Coconut source)
            or (isinstance)(err, ConnectionIsClosed) or  #107 (line in Coconut source)
            ((isinstance)(err, ConnectionIsTimeout) and isIdling(ctx.watchdog)))  #108 (line in Coconut source)
    else:  #106 (line in Coconut source)
        if err is None:  #106 (line in Coconut source)
            return True  #106 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(err, ConnectionIsClosed)  #107 (line in Coconut source)
        if _coconut_tail_operand_0:  #108 (line in Coconut source)
            return _coconut_tail_operand_0  #108 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(err, ConnectionIsTimeout)  #108 (line in Coconut source)
        if not _coconut_tail_operand_0:  #108 (line in Coconut source)
            return _coconut_tail_operand_0  #108 (line in Coconut source)
        return _coconut_tail_call_of(isIdling)(ctx.watchdog)  #108 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNormal)  #103 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    def _farewell_of(err: BaseException) -> (_coconut.typing.Tuple[ErrorCode, bytes]):  #112 (line in Coconut source)
        """The code and reason to go away with after an error."""  #112 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ConnectionIsClosed, 'ConnectionIsClosed', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ConnectionIsTimeout, 'ConnectionIsTimeout', 0)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ConnectionErrorIsReceived, 'ConnectionErrorIsReceived', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ConnectionErrorIsSent, 'ConnectionErrorIsSent', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StreamErrorIsSent, 'StreamErrorIsSent', 3)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ConnectionIsClosed, _coconut.typing.cast(ConnectionIsClosed, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_0):  #115 (line in Coconut source)
            return (NoError, b"no error")  #115 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ConnectionIsTimeout, _coconut.typing.cast(ConnectionIsTimeout, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_1):  #116 (line in Coconut source)
            return (NoError, b"timeout")  #116 (line in Coconut source)
        if _coconut.isinstance(err, ConnectionErrorIsReceived):  #117 (line in Coconut source)
            _coconut_case_reason_0 = _coconut.data_fields_tuple(_coconut.fields_of(ConnectionErrorIsReceived)(err))[2]  #117 (line in Coconut source)
            return (NoError, _coconut_case_reason_0)  #117 (line in Coconut source)
        if _coconut.isinstance(err, ConnectionErrorIsSent):  #118 (line in Coconut source)
            _coconut_case_code_0 = _coconut.data_fields_tuple(_coconut.fields_of(ConnectionErrorIsSent)(err))[0]  #118 (line in Coconut source)
            _coconut_case_reason_1 = _coconut.data_fields_tuple(_coconut.fields_of(ConnectionErrorIsSent)(err))[2]  #118 (line in Coconut source)
            return (_coconut_case_code_0, _coconut_case_reason_1)  #118 (line in Coconut source)
        if _coconut.isinstance(err, StreamErrorIsSent):  #119 (line in Coconut source)
            _coconut_case_code_1 = _coconut.data_fields_tuple(_coconut.fields_of(StreamErrorIsSent)(err))[0]  #119 (line in Coconut source)
            _coconut_case_reason_2 = _coconut.data_fields_tuple(_coconut.fields_of(StreamErrorIsSent)(err))[2]  #119 (line in Coconut source)
            return (_coconut_case_code_1, _coconut_case_reason_2)  #119 (line in Coconut source)
        return (InternalError, b"Internal error")  #120 (line in Coconut source)


else:  #112 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'BaseException', "return": '(_coconut.typing.Tuple[ErrorCode, bytes])'})  #112 (line in Coconut source)
    def _farewell_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """The code and reason to go away with after an error."""  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ConnectionIsClosed if TYPE_CHECKING or _coconut_type(ConnectionIsClosed) is _coconut_type else _coconut_checkable(ConnectionIsClosed)):  #115 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ConnectionIsClosed, 'ConnectionIsClosed', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #115 (line in Coconut source)
                        _coconut_match_check_0 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ConnectionIsClosed, 'ConnectionIsClosed', 0, ())  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)

                return (NoError, b"no error")  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ConnectionIsTimeout if TYPE_CHECKING or _coconut_type(ConnectionIsTimeout) is _coconut_type else _coconut_checkable(ConnectionIsTimeout)):  #116 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ConnectionIsTimeout, 'ConnectionIsTimeout', 0)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #116 (line in Coconut source)
                        _coconut_match_check_0 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ConnectionIsTimeout, 'ConnectionIsTimeout', 0, ())  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)

                return (NoError, b"timeout")  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ConnectionErrorIsReceived if TYPE_CHECKING or _coconut_type(ConnectionErrorIsReceived) is _coconut_type else _coconut_checkable(ConnectionErrorIsReceived)):  #117 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ConnectionErrorIsReceived, 'ConnectionErrorIsReceived', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_5[2]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #117 (line in Coconut source)
                        _coconut_match_check_0 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ConnectionErrorIsReceived, 'ConnectionErrorIsReceived', 3, ())  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #117 (line in Coconut source)

                return (NoError, reason)  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ConnectionErrorIsSent if TYPE_CHECKING or _coconut_type(ConnectionErrorIsSent) is _coconut_type else _coconut_checkable(ConnectionErrorIsSent)):  #118 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ConnectionErrorIsSent, 'ConnectionErrorIsSent', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_7[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_7[2]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #118 (line in Coconut source)
                        _coconut_match_check_0 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, ConnectionErrorIsSent, 'ConnectionErrorIsSent', 3, ())  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                code = _coconut_match_set_name_code  #118 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #118 (line in Coconut source)

                return (code, reason)  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, StreamErrorIsSent if TYPE_CHECKING or _coconut_type(StreamErrorIsSent) is _coconut_type else _coconut_checkable(StreamErrorIsSent)):  #119 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, StreamErrorIsSent, 'StreamErrorIsSent', 3)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_9[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_9[2]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, StreamErrorIsSent, 'StreamErrorIsSent', 3, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                code = _coconut_match_set_name_code  #119 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #119 (line in Coconut source)

                return (code, reason)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)

                return (InternalError, b"Internal error")  #120 (line in Coconut source)



        if not _coconut_match_check_0:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _farewell_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #112 (line in Coconut source)




@_coconut_tco  #123 (line in Coconut source)
def asHTTP2Error(err: BaseException) -> HTTP2Error:  #123 (line in Coconut source)
    """What's raised for whatever went wrong."""  #124 (line in Coconut source)
    if (isinstance)(err, HTTP2Error):  #127 (line in Coconut source)
        return err  #127 (line in Coconut source)
    if (_coconut.isinstance)(err, OSError) and isResourceVanishedError(err):  #129 (line in Coconut source)
        return _coconut_tail_call_of(ConnectionIsReset)()  #128 (line in Coconut source)
    return _coconut_tail_call_of(BadThingHappen)(err)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHTTP2Error)  #123 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def failure(ctx: Context, err: BaseException) -> HTTP2Error:  #134 (line in Coconut source)
    """Goes away because of an error, and gives what to raise."""  #135 (line in Coconut source)
    code, reason = _farewell_of(err)  #136 (line in Coconut source)
    farewell(ctx, code, reason)  #137 (line in Coconut source)
    return _coconut_tail_call_of(asHTTP2Error)(err)  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #134 (line in Coconut source)
