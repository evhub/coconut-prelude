#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfbd7ca64

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/ManagedProcess/Client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.ManagedProcess.Client: talking to servers. The
functions that wait for a reply take its type first.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import catchesExit  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import die  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import finally_  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import handleMessageIf  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import liftIO  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import matchChan  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import matchSTM  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import newChan  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import ReceivePort  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import sendChan  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import terminate  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import unmonitor  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import Async  #32 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import async_  #32 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import task  #32 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import awaitResponse  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitOther  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import resolveOrDie  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import sendTo  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import Shutdown  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import AnyDelay  #36 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Delay  #36 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Infinity  #36 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import TimeInterval  #36 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import waitFor  #39 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallRef  #40 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallRejected  #40 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallResponse  #40 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CastMessage  #40 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ChanMessage  #40 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import initCall  #40 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server import ControlPort  #43 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import fits  #44 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #45 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #45 (line in Coconut source)
from prelude.typevars import TypeForm  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def sendControlMessage(port: ControlPort[_coconut_typevar_A_0], x: _coconut_typevar_A_0) -> Process[Unit]:  #49 (line in Coconut source)
    """
    sendControlMessage :: Serializable m => ControlPort m -> m -> Process ()
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(sendChan)(port.unPort, CastMessage(x))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendControlMessage)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def shutdown(pid: T.Any) -> Process[Unit]:  #56 (line in Coconut source)
    """
    shutdown :: ProcessId -> Process ()
    -- asks a server to stop, once it has done what it was asked before
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(cast)(pid, Shutdown())  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shutdown)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def cast(server: T.Any, x: T.Any) -> Process[Unit]:  #64 (line in Coconut source)
    """
    cast :: (Addressable a, Serializable m) => a -> m -> Process ()
    -- tells a server something, without waiting for it
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(sendTo)(server, CastMessage(x))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)

@do  #72 (line in Coconut source)
@_coconut_lazy_annotated  #73 (line in Coconut source)
async def _response(  #73 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #74 (line in Coconut source)
    delay: AnyDelay,  #75 (line in Coconut source)
    server: T.Any,  #76 (line in Coconut source)
    x: T.Any  #77 (line in Coconut source)
    ) -> Process[Maybe[Either[ExitReason, _coconut_typevar_A_1]]]:  #78 (line in Coconut source)
    """What a server says, if it says something in time."""  #79 (line in Coconut source)
    pid = await resolveOrDie(server, "call:")  #80 (line in Coconut source)
    ref: CallRef[_coconut_typevar_A_1] = await initCall(pid, x)  #81 (line in Coconut source)
    return (finally_)(waitFor(delay, [  #82 (line in Coconut source)
        matchIf(CallResponse, lambda msg: msg.tag == ref.tag, lambda msg: _typed(tp, msg.result)),  #83 (line in Coconut source)
        matchIf(  #84 (line in Coconut source)
            CallRejected,  #85 (line in Coconut source)
            lambda msg: msg.tag == ref.tag,  #86 (line in Coconut source)
            lambda msg: pure(Left(ExitOther(msg.reason)))),  #87 (line in Coconut source)
        matchIf(  #89 (line in Coconut source)
            ProcessMonitorNotification,  #90 (line in Coconut source)
            lambda gone: gone.ref == ref.tag,  #91 (line in Coconut source)
            lambda gone: pure(Left(ExitOther(repr(gone.reason)))))]),  #92 (line in Coconut source)
        unmonitor(ref.tag))  #94 (line in Coconut source)



@_coconut_tco  #97 (line in Coconut source)
def _typed(tp: T.Any, x: T.Any) -> Process[T.Any]:  #97 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(  #97 (line in Coconut source)
        Right(x) if fits(tp, x)  #98 (line in Coconut source)
        else Left(ExitOther(f"the reply isn't of the type that was asked for: {x!r}")))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #97 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _result_or_die(result: T.Any) -> Process[T.Any]:  #103 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #105 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Right)  #105 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_0))[0]  #105 (line in Coconut source)
            return Process.__pure__(x)  #105 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Left)  #106 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_1))[0]  #106 (line in Coconut source)
            return die(reason)  #106 (line in Coconut source)
        return terminate  #107 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'Process[T.Any]'})  #103 (line in Coconut source)
    def _result_or_die(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if not TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 1 else False  #105 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #105 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #105 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #105 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #105 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #105 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #105 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #105 (line in Coconut source)
                                    _coconut_match_check_0 = None  #105 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #105 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #105 (line in Coconut source)
                            _coconut_match_check_0 = None  #105 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)

                    return _coconut_tail_call_of(Process.__pure__)(x)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #106 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #106 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #106 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #106 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #106 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #106 (line in Coconut source)
                                    _coconut_match_set_name_reason = _coconut_match_temp_7[0]  #106 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                        _coconut_match_check_0 = True  #106 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #106 (line in Coconut source)
                                    _coconut_match_check_0 = None  #106 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #106 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #106 (line in Coconut source)
                            _coconut_match_check_0 = None  #106 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    reason = _coconut_match_set_name_reason  #106 (line in Coconut source)

                    return _coconut_tail_call_of(die)(reason)  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)

                return terminate  #107 (line in Coconut source)



        if not _coconut_match_check_0:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_or_die', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #103 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def call(tp: TypeForm[_coconut_typevar_A_2], server: T.Any, x: T.Any) -> Process[_coconut_typevar_A_2]:  #110 (line in Coconut source)
    """
    call :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process b
    -- asks a server something, and waits for its reply. Ends this process if
    --  there won't be any
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_response(tp, Infinity(), server, x).__bind__)(_result_or_die)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(call)  #110 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #120 (line in Coconut source)

@do  #119 (line in Coconut source)
@_coconut_lazy_annotated  #120 (line in Coconut source)
async def safeCall(  #120 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3],  #121 (line in Coconut source)
    server: T.Any,  #122 (line in Coconut source)
    x: T.Any  #123 (line in Coconut source)
    ) -> Process[Either[ExitReason, _coconut_typevar_A_3]]:  #124 (line in Coconut source)
    """
    safeCall :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process (Either ExitReason b)
    """  #127 (line in Coconut source)
    us = await getSelfPid  #128 (line in Coconut source)
    return catchesExit(  #129 (line in Coconut source)
        _response(tp, Infinity(), server, x).__fmap__(lambda found: T.cast(T.Any, found).x), [  #130 (line in Coconut source)
            # (when there's no such server)
            lambda pid, msg: handleMessageIf(  #133 (line in Coconut source)
                ExitOther, msg, const(pid == us), lambda reason: pure(Left(reason))),])  #134 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def tryCall(tp: TypeForm[_coconut_typevar_A_4], server: T.Any, x: T.Any) -> Process[Maybe[_coconut_typevar_A_4]]:  #140 (line in Coconut source)
    """
    tryCall :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process (Maybe b)
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_response(tp, Infinity(), server, x).__fmap__)(_if_right)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryCall)  #140 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _if_right(result: T.Any) -> Maybe[T.Any]:  #147 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #149 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Right)  #149 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_2))[0]  #149 (line in Coconut source)
            return Just(x)  #149 (line in Coconut source)
        return nothing  #150 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'Maybe[T.Any]'})  #147 (line in Coconut source)
    def _if_right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_1:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #149 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #149 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #149 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #149 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Right, 'Right', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #149 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #149 (line in Coconut source)
                                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                    _coconut_match_check_1 = True  #149 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #149 (line in Coconut source)
                                _coconut_match_check_1 = None  #149 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_10, Right, 'Right', 1, ())  #149 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #149 (line in Coconut source)
                        _coconut_match_check_1 = None  #149 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)

                return nothing  #150 (line in Coconut source)



        if not _coconut_match_check_1:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_right', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #147 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def callTimeout(  #153 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #154 (line in Coconut source)
    server: T.Any,  #155 (line in Coconut source)
    x: T.Any,  #156 (line in Coconut source)
    interval: TimeInterval  #157 (line in Coconut source)
    ) -> Process[Maybe[_coconut_typevar_A_5]]:  #158 (line in Coconut source)
    """
    callTimeout :: (Addressable s, Serializable a, Serializable b) => s -> a -> TimeInterval -> Process (Maybe b)
    -- the reply can still come after that, which flushPendingCalls is for
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_response(tp, Delay(interval), server, x).__bind__)(  #163 (line in Coconut source)
        lambda found: pure(nothing) if found == nothing else (  #164 (line in Coconut source)
            _result_or_die(found).__fmap__(Just)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callTimeout)  #153 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def flushPendingCalls(  #170 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #171 (line in Coconut source)
    interval: TimeInterval,  #172 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_6], Process[_coconut_typevar_A_6]]  #173 (line in Coconut source)
    ) -> Process[Maybe[_coconut_typevar_A_6]]:  #174 (line in Coconut source)
    """
    flushPendingCalls :: Serializable b => TimeInterval -> (b -> Process b) -> Process (Maybe b)
    -- does something with a reply that came too late
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(waitFor)(Delay(interval), [  #179 (line in Coconut source)
        matchIf(CallResponse, lambda msg: fits(tp, msg.result), lambda msg: handler(msg.result)),])  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushPendingCalls)  #170 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def callAsync(tp: TypeForm[_coconut_typevar_A_7], server: T.Any, x: T.Any) -> Process[Async[_coconut_typevar_A_7]]:  #184 (line in Coconut source)
    """
    callAsync :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process (Async b)
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(async_)(task(call(tp, server, x)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callAsync)  #184 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #192 (line in Coconut source)

@do  #191 (line in Coconut source)
@_coconut_lazy_annotated  #192 (line in Coconut source)
async def callChan(  #192 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_8],  #193 (line in Coconut source)
    server: T.Any,  #194 (line in Coconut source)
    x: T.Any  #195 (line in Coconut source)
    ) -> Process[ReceivePort[_coconut_typevar_A_8]]:  #196 (line in Coconut source)
    """
    callChan :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process (ReceivePort b)
    -- where a server can send any number of replies
    """  #200 (line in Coconut source)
    there, here = await newChan(tp)  #201 (line in Coconut source)
    await sendTo(server, ChanMessage(x, there))  #202 (line in Coconut source)
    return pure(here)  #203 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def syncCallChan(tp: TypeForm[_coconut_typevar_A_9], server: T.Any, x: T.Any) -> Process[_coconut_typevar_A_9]:  #206 (line in Coconut source)
    """
    syncCallChan :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process b
    -- the first of them
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(syncSafeCallChan(tp, server, x).__bind__)(_coconut_base_compose(Just, (_result_or_die, 0, False)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(syncCallChan)  #206 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def syncSafeCallChan(  #214 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10],  #215 (line in Coconut source)
    server: T.Any,  #216 (line in Coconut source)
    x: T.Any  #217 (line in Coconut source)
    ) -> Process[Either[ExitReason, _coconut_typevar_A_10]]:  #218 (line in Coconut source)
    """
    syncSafeCallChan :: (Addressable s, Serializable a, Serializable b) => s -> a -> Process (Either ExitReason b)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(callChan(tp, server, x).__bind__)(  #222 (line in Coconut source)
        lambda port: awaitResponse(server, [matchChan(port, lambda y: pure(Right(y))),]))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(syncSafeCallChan)  #214 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #228 (line in Coconut source)

@do  #227 (line in Coconut source)
@_coconut_lazy_annotated  #228 (line in Coconut source)
async def callSTM(  #228 (line in Coconut source)
    server: T.Any,  #229 (line in Coconut source)
    write: _coconut.typing.Callable[[_coconut_typevar_A_11], STM[T.Any]],  #230 (line in Coconut source)
    read: STM[_coconut_typevar_B_0],  #231 (line in Coconut source)
    x:  #232 (line in Coconut source)
    _coconut_typevar_A_11) -> Process[Either[ExitReason, _coconut_typevar_B_0]]:  #233 (line in Coconut source)
    """
    callSTM :: Addressable s => s -> (a -> STM ()) -> STM b -> a -> Process (Either ExitReason b)
    -- by way of STM, for a server on this node with a handleCallExternal
    """  #237 (line in Coconut source)
    ref = await monitor(await resolveOrDie(server, "callSTM:"))  #238 (line in Coconut source)
    await liftIO(atomically(write(x)))  #239 (line in Coconut source)
    return (finally_)(receiveWait([  #240 (line in Coconut source)
        matchIf(  #241 (line in Coconut source)
            ProcessMonitorNotification,  #242 (line in Coconut source)
            lambda gone: gone.ref == ref,  #243 (line in Coconut source)
            lambda gone: pure(Left(ExitOther(repr(gone.reason))))),  #244 (line in Coconut source)
        matchSTM(read, lambda y: pure(Right(y)))]),  #246 (line in Coconut source)
        unmonitor(ref))  #247 (line in Coconut source)



__all__ = [  #250 (line in Coconut source)
    "sendControlMessage",  #251 (line in Coconut source)
    "shutdown",  #252 (line in Coconut source)
    "cast",  #253 (line in Coconut source)
    "call",  #254 (line in Coconut source)
    "safeCall",  #255 (line in Coconut source)
    "tryCall",  #256 (line in Coconut source)
    "callTimeout",  #257 (line in Coconut source)
    "flushPendingCalls",  #258 (line in Coconut source)
    "callAsync",  #259 (line in Coconut source)
    "callChan",  #260 (line in Coconut source)
    "syncCallChan",  #261 (line in Coconut source)
    "syncSafeCallChan",  #262 (line in Coconut source)
    "callSTM"]  #263 (line in Coconut source)
