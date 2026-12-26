#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47df75a9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.IO: using InputT a line at a time from IO, for
programs that can't run in it. A thread runs it, until it's told to end:

    inputs = await initializeInput(defaultSettings)
    name = await onException(queryInput(inputs, getInputLine("Name: ")), cancelInput(inputs))
    await closeInput(inputs)

(In Python, only the main thread gets control-C, so it won't end a
queryInput.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import liftIO  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #19 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #19 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #20 (line in Coconut source)
from prelude.Control.Exception import finally_  #21 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import InputT  #22 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Settings  #22 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import asInputT  #22 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputT  #22 (line in Coconut source)


class InputState(_coconut.NamedTuple("InputState", [("forkedThread", 'ThreadId'), ("requestVar", 'MVar[T.Any]'), ("subthreadFinished", 'MVar[Unit]')])):  #25 (line in Coconut source)
    """
    data InputState
    """  #32 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('forkedThread', 'requestVar', 'subthreadFinished')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        forkedThread: ThreadId  #25 (line in Coconut source)
        requestVar: MVar[T.Any]  #25 (line in Coconut source)
        subthreadFinished: MVar[Unit]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forkedThread, requestVar, subthreadFinished,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forkedThread', 'requestVar', 'subthreadFinished'))  #25 (line in Coconut source)

@do  #35 (line in Coconut source)
async def _serve(requests: MVar[T.Any]) -> InputT[IO, Unit]:  #36 (line in Coconut source)
    request = await liftIO(takeMVar(requests))  #37 (line in Coconut source)
    _coconut_case_match_to_0 = request  #38 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_sentinel  #39 (line in Coconut source)
        _coconut_match_set_name_answer = _coconut_sentinel  #39 (line in Coconut source)
        m = _coconut_sentinel  #39 (line in Coconut source)
        answer = _coconut_sentinel  #39 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #39 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #39 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #39 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #39 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_1[0]  #39 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_temp_1[1]  #39 (line in Coconut source)
                _coconut_case_match_check_0 = True  #39 (line in Coconut source)
    if _coconut_case_match_check_0:  #39 (line in Coconut source)
        m = _coconut_match_set_name_m  #39 (line in Coconut source)
        answer = _coconut_match_set_name_answer  #39 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #39 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((m, answer))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #39 (line in Coconut source)
        x = await asInputT(m)  #40 (line in Coconut source)
        await liftIO(putMVar(answer, x))  #41 (line in Coconut source)
        return _serve(requests)  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        return pure(())  #44 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #35 (line in Coconut source)


@do  #47 (line in Coconut source)
async def initializeInput(settings: Settings) -> IO[InputState]:  #48 (line in Coconut source)
    """
    initializeInput :: Settings IO -> IO InputState
    """  #51 (line in Coconut source)
    requests: MVar[T.Any] = await newEmptyMVar  #52 (line in Coconut source)
    finished: MVar[Unit] = await newEmptyMVar  #53 (line in Coconut source)
    thread = await forkIO(  #54 (line in Coconut source)
        finally_(runInputT(settings, _serve(requests)), putMVar(finished, ())))  #55 (line in Coconut source)
    return pure(InputState(thread, requests, finished))  #57 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(initializeInput)  #47 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def closeInput(state: InputState) -> IO[Unit]:  #60 (line in Coconut source)
    """
    closeInput :: InputState -> IO ()
    -- wait for the lines that have been asked for, and then stop
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(putMVar(state.requestVar, Nothing()).__bind__)(lambda _: takeMVar(state.subthreadFinished))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeInput)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def cancelInput(state: InputState) -> IO[Unit]:  #68 (line in Coconut source)
    """
    cancelInput :: InputState -> IO ()
    -- stop, even if a line is being read
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(killThread(state.forkedThread).__bind__)(lambda _: takeMVar(state.subthreadFinished))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelInput)  #68 (line in Coconut source)


@do  #76 (line in Coconut source)
async def queryInput(state: InputState, m: T.Any) -> IO[T.Any]:  #77 (line in Coconut source)
    """
    queryInput :: InputState -> InputT IO a -> IO a
    -- run something, such as getInputLine
    """  #81 (line in Coconut source)
    answer: MVar[T.Any] = await newEmptyMVar  #82 (line in Coconut source)
    await putMVar(state.requestVar, Just((m, answer)))  #83 (line in Coconut source)
    return takeMVar(answer)  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryInput)  #76 (line in Coconut source)


__all__ = [  #87 (line in Coconut source)
    "queryInput",  #88 (line in Coconut source)
    "InputState",  #89 (line in Coconut source)
    "initializeInput",  #90 (line in Coconut source)
    "closeInput",  #91 (line in Coconut source)
    "cancelInput"]  #92 (line in Coconut source)
