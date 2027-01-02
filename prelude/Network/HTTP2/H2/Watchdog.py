#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x114b06aa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Watchdog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Watchdog: notices that the other side of a connection is
gone.

Whatever the connection is waiting for has to go on within the timeout:

1. a write in progress,
2. the other side, while a body is waited for, or a window that it has shut,
3. the other side, while an application is running: that can take as long as it
   likes, so after half of the timeout a PING asks whether anybody is there,
4. otherwise the other side too, since the connection is idle.

Anything that goes on, and any change from one of these to another, starts the
time again.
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



import time as _time  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import unIO  #20 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #22 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #23 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #23 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #23 (line in Coconut source)
from prelude.Control.Monad.STM import check  #23 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #23 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #23 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #23 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #23 (line in Coconut source)
from prelude.Data.IORef import IORef  #33 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #33 (line in Coconut source)
from prelude.Data.IORef import newIORef  #33 (line in Coconut source)
from prelude.Data.IORef import readIORef  #33 (line in Coconut source)


class Activity(_coconut.NamedTuple("Activity", [("received", 'int'), ("sent", 'int'), ("isSending", 'bool'), ("isStalled", 'bool'), ("waiting", 'int'), ("running", 'int'), ("since", 'float')])):  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    __slots__ = ()  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    _coconut_is_data = True  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    __match_args__ = ('received', 'sent', 'isSending', 'isStalled', 'waiting', 'running', 'since')  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    def __eq__(self, other):  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    def __hash__(self):  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    if not TYPE_CHECKING:  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        received: int  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        sent: int  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        isSending: bool  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        isStalled: bool  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        waiting: int  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        running: int  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        since: float  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (received, sent, isSending, isStalled, waiting, running, since,) = _coconut.data_field_getters(7)  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    def __new__(cls,  #36 (line in Coconut source)
        received: int=0,  # how many frames have come  #37 (line in Coconut source)
        sent: int=0,  # how many writes are done  #38 (line in Coconut source)
        isSending: bool=False,  #39 (line in Coconut source)
        isStalled: bool=False,  # whether anything waits for a window  #40 (line in Coconut source)
        waiting: int=0,  # how many applications wait for a body  #41 (line in Coconut source)
        running: int=0,  # how many applications are running  #42 (line in Coconut source)
        since: float=0.0):  # when anything last went on  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (received, sent, isSending, isStalled, waiting, running, since))  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    if not TYPE_CHECKING:  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
        _field_defaults = {"received": __new__.__defaults__[0], "sent": __new__.__defaults__[1], "isSending": __new__.__defaults__[2], "isStalled": __new__.__defaults__[3], "waiting": __new__.__defaults__[4], "running": __new__.__defaults__[5], "since": __new__.__defaults__[6]}  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('received', 'sent', 'isSending', 'isStalled', 'waiting', 'running', 'since'))  # how many frames have come  # how many writes are done  # whether anything waits for a window  # how many applications wait for a body  # how many applications are running  # when anything last went on  #36 (line in Coconut source)


class Watchdog(_coconut.NamedTuple("Watchdog", [("limit", 'TVar[float]'), ("activity", 'IORef[Activity]'), ("timedOut", 'TVar[bool]'), ("isWatching", 'bool')])):  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    __slots__ = ()  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    _coconut_is_data = True  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    __match_args__ = ('limit', 'activity', 'timedOut', 'isWatching')  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    def __eq__(self, other):  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    def __hash__(self):  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    if not TYPE_CHECKING:  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        limit: TVar[float]  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        activity: IORef[Activity]  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        timedOut: TVar[bool]  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        isWatching: bool  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, activity, timedOut, isWatching,) = _coconut.data_field_getters(4)  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'activity', 'timedOut', 'isWatching'))  # in seconds, or 0 as long as there's none  #47 (line in Coconut source)


_SENDING, _READING, _RUNNING, _IDLE = range(4)  #55 (line in Coconut source)


def _rule(a: Activity) -> (_coconut.typing.Tuple[int, int]):  #58 (line in Coconut source)
    return ((_SENDING, a.sent)  #59 (line in Coconut source)
        if a.isSending  #60 (line in Coconut source)
        else (  #61 (line in Coconut source)
            _READING  #62 (line in Coconut source)
            if a.isStalled or a.waiting > 0  #63 (line in Coconut source)
            else _RUNNING  #64 (line in Coconut source)
            if a.running > 0  #65 (line in Coconut source)
            else _IDLE,  #66 (line in Coconut source)
            a.received))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rule)  #58 (line in Coconut source)


def newWatchdog(microseconds: int, canBeLimited: bool) -> Watchdog:  #72 (line in Coconut source)
    return Watchdog(  #72 (line in Coconut source)
        unIO(newTVarIO(max(0, microseconds) / 1000000)),  #73 (line in Coconut source)
        unIO(newIORef(Activity(since=_time.monotonic()))),  #74 (line in Coconut source)
        unIO(newTVarIO(False)),  #75 (line in Coconut source)
        microseconds > 0 or canBeLimited)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newWatchdog)  #72 (line in Coconut source)


def _moved(change: _coconut.typing.Callable[[Activity], Activity], now: float, old: Activity) -> (_coconut.typing.Tuple[Activity, Unit]):  #80 (line in Coconut source)
    _coconut_where_new_0 = change(old)  #82 (line in Coconut source)


    return (_coconut_where_new_0 if _rule(_coconut_where_new_0) == _rule(old) else _coconut_where_new_0._replace(since=now), ())  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #80 (line in Coconut source)


def noting(watchdog: Watchdog, change: _coconut.typing.Callable[[Activity], Activity]) -> None:  #85 (line in Coconut source)
    """Changes what's known of the connection's activity."""  #86 (line in Coconut source)
    if watchdog.isWatching:  #87 (line in Coconut source)
        unIO(atomicModifyIORef(watchdog.activity, _coconut_partial(_moved, change, _time.monotonic())))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noting)  #85 (line in Coconut source)


def received(watchdog: Watchdog) -> None:  #91 (line in Coconut source)
    noting(watchdog, lambda a: a._replace(received=a.received + 1))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(received)  #91 (line in Coconut source)


def sending(watchdog: Watchdog, send: _coconut.typing.Callable[[], bool]) -> bool:  #95 (line in Coconut source)
    noting(watchdog, ((lambda _coconut_obj: _coconut_obj._replace(isSending=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", isSending=True)))  #96 (line in Coconut source)
    result = send()  #97 (line in Coconut source)
    noting(watchdog, lambda a: a._replace(isSending=False, sent=a.sent + 1))  #98 (line in Coconut source)
    return result  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sending)  #95 (line in Coconut source)


def stalled(watchdog: Watchdog, isStalled: bool) -> None:  #102 (line in Coconut source)
    if watchdog.isWatching and unIO(readIORef(watchdog.activity)).isStalled != isStalled:  #103 (line in Coconut source)
        noting(watchdog, _coconut.operator.methodcaller("_replace", isStalled=isStalled))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stalled)  #102 (line in Coconut source)


def appsChanged(watchdog: Watchdog, by: int) -> None:  #107 (line in Coconut source)
    noting(watchdog, lambda a: a._replace(running=a.running + by))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appsChanged)  #107 (line in Coconut source)


def waitsChanged(watchdog: Watchdog, by: int) -> None:  #111 (line in Coconut source)
    noting(watchdog, lambda a: a._replace(waiting=a.waiting + by))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitsChanged)  #111 (line in Coconut source)


def limitDrain(watchdog: Watchdog, microseconds: int) -> None:  #115 (line in Coconut source)
    """Gives a watchdog a limit, if it has none."""  #116 (line in Coconut source)
    if microseconds > 0 and unIO(readTVarIO(watchdog.limit)) == 0:  #117 (line in Coconut source)
        noting(watchdog, _coconut.operator.methodcaller("_replace", since=_time.monotonic()))  #118 (line in Coconut source)
        unIO(atomically(writeTVar(watchdog.limit, microseconds / 1000000)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitDrain)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def timedOutSTM(watchdog: Watchdog) -> STM[Unit]:  #122 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(watchdog.timedOut).__bind__)(  #122 (line in Coconut source)
        check)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timedOutSTM)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def isTimedOut(watchdog: Watchdog) -> bool:  #127 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readTVarIO(watchdog.timedOut))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTimedOut)  #127 (line in Coconut source)


def isIdling(watchdog: Watchdog) -> bool:  #130 (line in Coconut source)
    return (_rule(unIO(readIORef(watchdog.activity)))[0] == _IDLE)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIdling)  #130 (line in Coconut source)


class _Probe(_coconut.NamedTuple("_Probe", [("at", 'float'), ("received", 'int'), ("sent", 'int')])):  #135 (line in Coconut source)
    """When the other side was last asked whether it's there, and what was done by then."""  #136 (line in Coconut source)


    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('at', 'received', 'sent')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        at: float  #135 (line in Coconut source)
        received: int  #135 (line in Coconut source)
        sent: int  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (at, received, sent,) = _coconut.data_field_getters(3)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('at', 'received', 'sent'))  #135 (line in Coconut source)

_NO_PROBE = _Probe(0.0, -1, -1)  #139 (line in Coconut source)


def _unanswered(probe: _Probe, a: Activity) -> bool:  #142 (line in Coconut source)
    """Whether nothing has gone on since a probe, other than its own write."""  #143 (line in Coconut source)
    return a.received == probe.received and a.sent <= probe.sent + 1  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unanswered)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def watch(watchdog: Watchdog, probe: _coconut.typing.Callable[[], T.Any]) -> IO[Unit]:  #147 (line in Coconut source)
    """What the watchdog's thread does."""  #148 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _watch(watchdog, probe, _NO_PROBE)) is None else __coconut_none_coalesce_0__))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(watch)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _watch(watchdog: Watchdog, probe: _coconut.typing.Callable[[], T.Any], last: _Probe) -> None:  #152 (line in Coconut source)
    limit = unIO(atomically(readTVar(watchdog.limit).__bind__(  #153 (line in Coconut source)
        lambda limit: check(limit > 0).__fmap__(const(limit)))))  #154 (line in Coconut source)
    activity = unIO(readIORef(watchdog.activity))  #156 (line in Coconut source)
    now = _time.monotonic()  #157 (line in Coconut source)
    isRunning = _rule(activity)[0] == _RUNNING  #158 (line in Coconut source)
    isProbed = isRunning and _unanswered(last, activity)  #159 (line in Coconut source)
    wake = (  #160 (line in Coconut source)
        last.at + limit / 2  #161 (line in Coconut source)
        if isProbed  #162 (line in Coconut source)
        else activity.since + (limit / 2 if isRunning else limit))  #163 (line in Coconut source)
    if now < wake:  #165 (line in Coconut source)
        unIO(threadDelay(int((wake - now) * 1000000) + 1000))  #166 (line in Coconut source)
        return _coconut_tail_call_of(_watch)(watchdog, probe, last)  #167 (line in Coconut source)
    if isRunning and not isProbed:  #168 (line in Coconut source)
        probe()  #169 (line in Coconut source)
        return _coconut_tail_call_of(_watch)(watchdog, probe, _Probe(now, activity.received, activity.sent))  #170 (line in Coconut source)
    unIO(atomically(writeTVar(watchdog.timedOut, True)))  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #152 (line in Coconut source)
