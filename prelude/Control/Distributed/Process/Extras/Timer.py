#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fc00527

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Extras/Timer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Extras.Timer (the distributed-process-extras
package): doing things later, or again and again. A timer is a process of its own.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Distributed.Process import exit  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import expectTimeout  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import kill  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import match  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveTimeout  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #11 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import AnyDelay  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import asTimeout  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Delay  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Infinity  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import NoDelay  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import TimeInterval  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import TimeUnit  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import within  #26 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    TimerRef = _coconut.TypeAliasType("TimerRef", 'ProcessId')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    TimerRef = _coconut_type_alias('TimerRef', 'ProcessId', _coconut.globals())  #30 (line in Coconut source)


class Tick(_coconut.collections.namedtuple("Tick", ())):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class _SleepingPill(_coconut.collections.namedtuple("_SleepingPill", ())):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class _Reset(_coconut.collections.namedtuple("_Reset", ())):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class _Cancel(_coconut.collections.namedtuple("_Cancel", ())):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    _Config = _coconut.TypeAliasType("_Config", '_coconut.typing.Union[_Reset, _Cancel]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _Config = _coconut_type_alias('_Config', '_coconut.typing.Union[_Reset, _Cancel]', _coconut.globals())  #36 (line in Coconut source)



@_coconut_tco  #39 (line in Coconut source)
def sleep(interval: TimeInterval) -> Process[Unit]:  #39 (line in Coconut source)
    """
    sleep :: TimeInterval -> Process ()
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(receiveTimeout(  #43 (line in Coconut source)
        asTimeout(interval), [match(_SleepingPill, lambda _: pure(())),]  #44 (line in Coconut source)
        ).__fmap__)(const(()))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sleep)  #39 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def sleepFor(n: int, unit: TimeUnit) -> Process[Unit]:  #48 (line in Coconut source)
    """
    sleepFor :: Int -> TimeUnit -> Process ()
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(sleep)(within(n, unit))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sleepFor)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def sendAfter(interval: TimeInterval, pid: ProcessId, msg: T.Any) -> Process[TimerRef]:  #55 (line in Coconut source)
    """
    sendAfter :: Serializable a => TimeInterval -> ProcessId -> a -> Process TimerRef
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(runAfter)(interval, send(pid, msg))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendAfter)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def runAfter(interval: TimeInterval, proc: Process[T.Any]) -> Process[TimerRef]:  #62 (line in Coconut source)
    """
    runAfter :: TimeInterval -> Process () -> Process TimerRef
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(spawnLocal)(_run_timer(interval, proc, True))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAfter)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def exitAfter(  #69 (line in Coconut source)
    interval: TimeInterval,  #70 (line in Coconut source)
    pid: ProcessId,  #71 (line in Coconut source)
    reason: T.Any  #72 (line in Coconut source)
    ) -> Process[TimerRef]:  #73 (line in Coconut source)
    """
    exitAfter :: Serializable a => TimeInterval -> ProcessId -> a -> Process TimerRef
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(runAfter)(interval, exit(pid, reason))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitAfter)  #69 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def killAfter(interval: TimeInterval, pid: ProcessId, reason: str) -> Process[TimerRef]:  #80 (line in Coconut source)
    """
    killAfter :: TimeInterval -> ProcessId -> String -> Process TimerRef
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(runAfter)(interval, kill(pid, reason))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killAfter)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def startTimer(interval: TimeInterval, pid: ProcessId, msg: T.Any) -> Process[TimerRef]:  #87 (line in Coconut source)
    """
    startTimer :: Serializable a => TimeInterval -> ProcessId -> a -> Process TimerRef
    -- sends it a message again and again
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(periodically)(interval, send(pid, msg))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startTimer)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def periodically(interval: TimeInterval, proc: Process[T.Any]) -> Process[TimerRef]:  #95 (line in Coconut source)
    """
    periodically :: TimeInterval -> Process () -> Process TimerRef
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(spawnLocal)(_run_timer(interval, proc, False))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodically)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def resetTimer(timer: TimerRef) -> Process[Unit]:  #102 (line in Coconut source)
    """
    resetTimer :: TimerRef -> Process ()
    -- waits for the whole interval again. (In Haskell, this cancels a timer that
    --  does something once)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(send)(timer, _Reset())  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetTimer)  #102 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def cancelTimer(timer: TimerRef) -> Process[Unit]:  #111 (line in Coconut source)
    """
    cancelTimer :: TimerRef -> Process ()
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(send)(timer, _Cancel())  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelTimer)  #111 (line in Coconut source)


@do  #118 (line in Coconut source)
@_coconut_lazy_annotated  #119 (line in Coconut source)
async def flushTimer(timer: TimerRef, ignore: T.Any, delay: AnyDelay) -> Process[Unit]:  #119 (line in Coconut source)
    """
    flushTimer :: (Serializable a, Eq a) => TimerRef -> a -> Delay -> Process ()
    -- cancels a timer, and takes the message that it may have sent already
    """  #123 (line in Coconut source)
    ref = await monitor(timer)  #124 (line in Coconut source)
    await cancelTimer(timer)  #125 (line in Coconut source)
    matches = [  #126 (line in Coconut source)
        matchIf(type(ignore), (_coconut_complex_partial(_coconut.operator.eq, {1: ignore}, 2, ())), lambda _: pure(())),  #127 (line in Coconut source)
        matchIf(ProcessMonitorNotification, lambda gone: gone.ref == ref, lambda _: pure(()))]  #128 (line in Coconut source)
    return waitFor(delay, matches).__fmap__(const(()))  #130 (line in Coconut source)



if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def waitFor(delay: AnyDelay, matches: T.Any) -> Process[Maybe[T.Any]]:  #133 (line in Coconut source)
        """
    waitFor :: Delay -> [Match a] -> Process (Maybe a)
    -- as receiveTimeout, up to a Delay
    """  #133 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #133 (line in Coconut source)
            if _coconut.isinstance(delay, _coconut.unhandled_data_type(Infinity, 0)[0] or Infinity) or _coconut.isinstance(delay, _coconut.unhandled_data_type(NoDelay, 0)[0] or NoDelay) or _coconut.isinstance(delay, _coconut.unhandled_data_type(Delay, 1)[0] or Delay):  #133 (line in Coconut source)
                pass  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                _coconut.match_must_be_total(delay)  #133 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Infinity, 'Infinity', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NoDelay, 'NoDelay', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Delay, 'Delay', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Infinity, _coconut.typing.cast(Infinity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.is_instance(delay, _coconut_case_instance_0):  #139 (line in Coconut source)
            return receiveWait(matches).__fmap__(Just)  #139 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NoDelay, _coconut.typing.cast(NoDelay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #140 (line in Coconut source)
        if _coconut.is_instance(delay, _coconut_case_instance_1):  #140 (line in Coconut source)
            return receiveTimeout(0, matches)  #140 (line in Coconut source)
        if _coconut.isinstance(delay, Delay):  #141 (line in Coconut source)
            interval = _coconut.data_fields_tuple(_coconut.fields_of(Delay)(delay))[0]  #141 (line in Coconut source)
            return receiveTimeout(asTimeout(interval), matches)  #141 (line in Coconut source)


        raise _coconut.NotImplementedError  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('1 delay, matches', {"delay": 'AnyDelay', "matches": 'T.Any', "return": 'Process[Maybe[T.Any]]'})  #133 (line in Coconut source)
    def waitFor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    waitFor :: Delay -> [Match a] -> Process (Maybe a)
    -- as receiveTimeout, up to a Delay
    """  #133 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("matches" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("matches")  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Infinity if TYPE_CHECKING or _coconut_type(Infinity) is _coconut_type else _coconut_checkable(Infinity)):  #139 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Infinity, 'Infinity', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    _coconut_match_set_name_matches = _coconut_match_temp_1  #139 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #139 (line in Coconut source)
                        _coconut_match_check_0 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Infinity, 'Infinity', 0, ())  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                matches = _coconut_match_set_name_matches  #139 (line in Coconut source)

                return _coconut_tail_call_of(receiveWait(matches).__fmap__)(Just)  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("matches" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("matches")  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NoDelay if TYPE_CHECKING or _coconut_type(NoDelay) is _coconut_type else _coconut_checkable(NoDelay)):  #140 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, NoDelay, 'NoDelay', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    _coconut_match_set_name_matches = _coconut_match_temp_4  #140 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #140 (line in Coconut source)
                        _coconut_match_check_0 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, NoDelay, 'NoDelay', 0, ())  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                matches = _coconut_match_set_name_matches  #140 (line in Coconut source)

                return _coconut_tail_call_of(receiveTimeout)(0, matches)  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("matches" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("matches")  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Delay if TYPE_CHECKING or _coconut_type(Delay) is _coconut_type else _coconut_checkable(Delay)):  #141 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Delay, 'Delay', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_set_name_matches = _coconut_match_temp_7  #141 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_interval = _coconut_match_temp_8[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #141 (line in Coconut source)
                        _coconut_match_check_0 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Delay, 'Delay', 1, ())  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                interval = _coconut_match_set_name_interval  #141 (line in Coconut source)
                matches = _coconut_match_set_name_matches  #141 (line in Coconut source)

                return _coconut_tail_call_of(receiveTimeout)(asTimeout(interval), matches)  #141 (line in Coconut source)



        if not _coconut_match_check_0:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def waitFor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #133 (line in Coconut source)




@_coconut_tco  #144 (line in Coconut source)
def ticker(interval: TimeInterval, pid: ProcessId) -> Process[TimerRef]:  #144 (line in Coconut source)
    """
    ticker :: TimeInterval -> ProcessId -> Process TimerRef
    -- sends it a Tick again and again
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(startTimer)(interval, pid, Tick())  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ticker)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _run_timer(  #152 (line in Coconut source)
    interval: TimeInterval,  #153 (line in Coconut source)
    proc: Process[T.Any],  #154 (line in Coconut source)
    once: bool  #155 (line in Coconut source)
    ) -> Process[Unit]:  #156 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _Config  #157 (line in Coconut source)
    return _coconut_tail_call_of(expectTimeout(asTimeout(interval), _coconut.Annotated['_Config', _coconut_type_expr_0]).__bind__)(_coconut_partial(  #157 (line in Coconut source)
            _next, interval, proc, once))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_timer)  #152 (line in Coconut source)


if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def _next(interval: TimeInterval, proc: Process[T.Any], once: bool, config: Maybe[_Config]) -> Process[Unit]:  #163 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut.isinstance(config, Just) and _coconut.bool():  #170 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(config))[0]  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Cancel)  #170 (line in Coconut source)
            return pure(())  #170 (line in Coconut source)
        if _coconut.isinstance(config, Just) and _coconut.bool():  #171 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(config))[0]  #171 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Reset)  #171 (line in Coconut source)
            return _run_timer(interval, proc, once)  #171 (line in Coconut source)
        if _coconut.isinstance(once, _coconut.bool) and once is True:  #172 (line in Coconut source)
            return proc.__fmap__(const(()))  #172 (line in Coconut source)
        return proc.__bind__(lambda _: _run_timer(interval, proc, once))  #173 (line in Coconut source)


else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('4 interval, proc, once, config', {"interval": 'TimeInterval', "proc": 'Process[T.Any]', "once": 'bool', "config": 'Maybe[_Config]', "return": 'Process[Unit]'})  #163 (line in Coconut source)
    def _next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        if not TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_sentinel  #163 (line in Coconut source)
        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if not TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 4 else False  #170 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #170 (line in Coconut source)
                if _coconut_match_args_len == 4:  #170 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[3]  #170 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #170 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #170 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_9[0]  #170 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_11, _Cancel):  #170 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Cancel and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, _Cancel, '_Cancel', 0)  #170 (line in Coconut source)
                                if _coconut_match_temp_12 is not None:  #170 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                        _coconut_match_check_1 = True  #170 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #170 (line in Coconut source)
                            _coconut_match_check_1 = None  #170 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #170 (line in Coconut source)
                if _coconut_match_check_1:  #170 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(())  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #171 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("interval" not in _coconut_match_kwargs) and ("proc" not in _coconut_match_kwargs) and ("once" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                    _coconut_match_set_name_interval = _coconut_match_args[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_proc = _coconut_match_args[1]  #171 (line in Coconut source)
                    _coconut_match_set_name_once = _coconut_match_args[2]  #171 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3]  #171 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #171 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #171 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #171 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #171 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, _Reset):  #171 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Reset and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, _Reset, '_Reset', 0)  #171 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #171 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                        _coconut_match_check_1 = True  #171 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #171 (line in Coconut source)
                            _coconut_match_check_1 = None  #171 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #171 (line in Coconut source)
                if _coconut_match_check_1:  #171 (line in Coconut source)
                    interval = _coconut_match_set_name_interval  #171 (line in Coconut source)
                    proc = _coconut_match_set_name_proc  #171 (line in Coconut source)
                    once = _coconut_match_set_name_once  #171 (line in Coconut source)

                    return _coconut_tail_call_of(_run_timer)(interval, proc, once)  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("proc" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                if _coconut_match_args[2] is True:  #172 (line in Coconut source)
                    _coconut_match_set_name_proc = _coconut_match_args[1]  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                proc = _coconut_match_set_name_proc  #172 (line in Coconut source)

                return _coconut_tail_call_of(proc.__fmap__)(const(()))  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("interval" not in _coconut_match_kwargs) and ("proc" not in _coconut_match_kwargs) and ("once" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_interval = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_set_name_proc = _coconut_match_args[1]  #173 (line in Coconut source)
                _coconut_match_set_name_once = _coconut_match_args[2]  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                interval = _coconut_match_set_name_interval  #173 (line in Coconut source)
                proc = _coconut_match_set_name_proc  #173 (line in Coconut source)
                once = _coconut_match_set_name_once  #173 (line in Coconut source)

                return _coconut_tail_call_of(proc.__bind__)(lambda _: _run_timer(interval, proc, once))  #173 (line in Coconut source)



        if not _coconut_match_check_1:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #163 (line in Coconut source)




__all__ = [  #176 (line in Coconut source)
    "TimerRef",  #177 (line in Coconut source)
    "Tick",  #178 (line in Coconut source)
    "sleep",  #179 (line in Coconut source)
    "sleepFor",  #180 (line in Coconut source)
    "sendAfter",  #181 (line in Coconut source)
    "runAfter",  #182 (line in Coconut source)
    "exitAfter",  #183 (line in Coconut source)
    "killAfter",  #184 (line in Coconut source)
    "startTimer",  #185 (line in Coconut source)
    "periodically",  #186 (line in Coconut source)
    "resetTimer",  #187 (line in Coconut source)
    "cancelTimer",  #188 (line in Coconut source)
    "flushTimer",  #189 (line in Coconut source)
    "waitFor",  #190 (line in Coconut source)
    "ticker"]  #191 (line in Coconut source)
