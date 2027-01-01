#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9921d106

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Control/Distributed/Process/Supervisor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Supervisor (the distributed-process-supervisor
package): processes that start other ones, and start them again if they end, as
Erlang's supervisors do.

    from prelude import Just, Unit
    from prelude.Control.Distributed.Process import expect, Process, ProcessId, say
    from prelude.Control.Distributed.Process.Closure import mkClosure, remotable
    from prelude.Control.Distributed.Process.Supervisor import (
        ChildSpec, LeftToRight, LocalName, restartOne, SequentialShutdown, start, Transient,
    )

    @remotable
    def greeter(greeting: str) -> Process[Unit] =
        expect(str).__bind__(name => say(greeting + ", " + name))

    def children() -> ChildSpec[] = [
        ChildSpec("en", mkClosure(greeter)("Hello"), childRegName=Just(LocalName("en"))),
        ChildSpec("once", mkClosure(greeter)("Bye"), childRestart=Transient()),
    ]

    def supervised() -> Process[ProcessId] =
        start(restartOne, SequentialShutdown(LeftToRight()), children())

A child is described by a closure, so that its supervisor can be asked for one
from anywhere (startNewChild). What happens when a child ends goes by its own
RestartPolicy and its supervisor's RestartStrategy, which also says how often
that can happen before the supervisor gives up, and ends with all of its
children: then it's up to the supervisor's own supervisor, if it has one.

Unlike in Haskell, a child that's asked to exit for an ExitOther has ended
abnormally (so a Transient one is started again), stopping a child that's
waiting to be restarted means that it won't be, and totalRestarts counts them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import time as _time  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    import typing as T  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    try:  #37 (line in Coconut source)
        T = _coconut.typing  #37 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #37 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #37 (line in Coconut source)

from prelude.base.classes import pure  #39 (line in Coconut source)
from prelude.base.do_notation import do  #40 (line in Coconut source)
from prelude.base.foldable import mapM  #41 (line in Coconut source)
from prelude.base.foldable import mapM_  #41 (line in Coconut source)
from prelude.base.show import show  #42 (line in Coconut source)
from prelude.base.types import Either  #43 (line in Coconut source)
from prelude.base.types import error  #43 (line in Coconut source)
from prelude.base.types import Just  #43 (line in Coconut source)
from prelude.base.types import Left  #43 (line in Coconut source)
from prelude.base.types import Maybe  #43 (line in Coconut source)
from prelude.base.types import nothing  #43 (line in Coconut source)
from prelude.base.types import Right  #43 (line in Coconut source)
from prelude.base.types import Unit  #43 (line in Coconut source)
from prelude.Control.Distributed.Process import bracket  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import catch  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import Closure  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedException  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedReason  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import die  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import exit  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import expect  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import kill  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import link  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import Message  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessExitException  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import register  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import say  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import unClosure  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import unmonitor  #44 (line in Coconut source)
from prelude.Control.Distributed.Process import unwrapMessage  #44 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitNormal  #71 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitOther  #71 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #71 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitShutdown  #71 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import resolve  #71 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import AnyDelay  #74 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import asTimeout  #74 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Delay  #74 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Infinity  #74 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import seconds  #74 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import TimeInterval  #74 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import waitFor  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import call  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import cast  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import continue_  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import Drop  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import evalAfter  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import ExitState  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleCall  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleCast  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleInfo  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import InitOk  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import InitResult  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import InitStop  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import prioritised  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import ProcessAction  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import ProcessDefinition  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import ProcessReply  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import pserve  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import reply  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import stopWith  #78 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import prioritiseCall_  #99 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import prioritiseCast_  #99 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import prioritiseInfo_  #99 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import setPriority  #99 (line in Coconut source)
from prelude.Control.Monad import foldM  #102 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #103 (line in Coconut source)

if TYPE_CHECKING:  #105 (line in Coconut source)
    SupervisorPid = _coconut.TypeAliasType("SupervisorPid", 'ProcessId')  # type: _coconut.typing.TypeAlias  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    SupervisorPid = _coconut_type_alias('SupervisorPid', 'ProcessId', _coconut.globals())  #105 (line in Coconut source)

if TYPE_CHECKING:  #106 (line in Coconut source)
    ChildPid = _coconut.TypeAliasType("ChildPid", 'ProcessId')  # type: _coconut.typing.TypeAlias  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    ChildPid = _coconut_type_alias('ChildPid', 'ProcessId', _coconut.globals())  #106 (line in Coconut source)

if TYPE_CHECKING:  #107 (line in Coconut source)
    ChildKey = _coconut.TypeAliasType("ChildKey", 'str')  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    ChildKey = _coconut_type_alias('ChildKey', 'str', _coconut.globals())  #107 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    StaticLabel = _coconut.TypeAliasType("StaticLabel", 'str')  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    StaticLabel = _coconut_type_alias('StaticLabel', 'str', _coconut.globals())  #108 (line in Coconut source)



# How often, and which:


class MaxRestarts(_coconut.NamedTuple("MaxRestarts", [("maxNumberOfRestarts", 'int')])):  #114 (line in Coconut source)
    """
    newtype MaxRestarts = MaxR {maxNumberOfRestarts :: Int}
    """  #117 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('maxNumberOfRestarts',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        maxNumberOfRestarts: int  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxNumberOfRestarts,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxNumberOfRestarts',))  #114 (line in Coconut source)

if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def maxRestarts(n: int) -> MaxRestarts:  #120 (line in Coconut source)
        """
    maxRestarts :: Int -> MaxRestarts
    """  #120 (line in Coconut source)

        if n >= 0:  #125 (line in Coconut source)
            return MaxRestarts(n)  #125 (line in Coconut source)
        return error("MaxR must be >= 0")  #126 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'MaxRestarts'})  #120 (line in Coconut source)
    def maxRestarts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    maxRestarts :: Int -> MaxRestarts
    """  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #125 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                n = _coconut_match_set_name_n  #125 (line in Coconut source)
                if n >= 0:  #125 (line in Coconut source)

                    return MaxRestarts(n)  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)

                return _coconut_tail_call_of(error)("MaxR must be >= 0")  #126 (line in Coconut source)



        if _coconut_match_check_0 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maxRestarts', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




class RestartLimit(_coconut.NamedTuple("RestartLimit", [("maxR", 'MaxRestarts'), ("maxT", 'TimeInterval')])):  #129 (line in Coconut source)
    """
    data RestartLimit
    -- how many restarts there can be in some time
    """  #133 (line in Coconut source)


    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('maxR', 'maxT')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        maxR: MaxRestarts  #129 (line in Coconut source)
        maxT: TimeInterval  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxR, maxT,) = _coconut.data_field_getters(2)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxR', 'maxT'))  #129 (line in Coconut source)

def limit(most: MaxRestarts, time: TimeInterval) -> RestartLimit:  #136 (line in Coconut source)
    """
    limit :: MaxRestarts -> TimeInterval -> RestartLimit
    """  #139 (line in Coconut source)
    return RestartLimit(most, time)  #140 (line in Coconut source)


#: defaultLimits :: RestartLimit
#: -- one in a second
if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #136 (line in Coconut source)


defaultLimits: RestartLimit = limit(MaxRestarts(1), seconds(1))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


class _coconut_union_RestartOrder(_coconut.union_base):  #148 (line in Coconut source)
    """
    data RestartOrder = LeftToRight | RightToLeft
    """  #151 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    if TYPE_CHECKING:  #148 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftToRight], _coconut.typing.Type[RightToLeft]], ...]]'  #148 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RestartOrder]]'  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        _coconut_union_variants = ('LeftToRight', 'RightToLeft')  #148 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RestartOrder = _coconut.class_named(_coconut_py_str('RestartOrder'))(_coconut_union_RestartOrder)  #148 (line in Coconut source)
class LeftToRight(_coconut_union_RestartOrder, _coconut.collections.namedtuple("LeftToRight", ()), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ()  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

class RightToLeft(_coconut_union_RestartOrder, _coconut.collections.namedtuple("RightToLeft", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)



if TYPE_CHECKING:  #148 (line in Coconut source)
    RestartOrder: _coconut.typing.TypeAlias = LeftToRight | RightToLeft  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    _coconut_union_RestartOrder.__union_variants__ = (LeftToRight, RightToLeft)  #148 (line in Coconut source)
    _coconut_union_RestartOrder.__union__ = _coconut_union_RestartOrder  #148 (line in Coconut source)
    RestartOrder = _coconut_union_RestartOrder  #148 (line in Coconut source)

class _coconut_union_RestartMode(_coconut.union_base):  #156 (line in Coconut source)
    """
    data RestartMode = RestartEach RestartOrder | RestartInOrder RestartOrder | RestartRevOrder RestartOrder
    -- to stop and start one after another, or to stop all of them first, and
    --  then start them in the same order, or in the other one
    """  #161 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RestartEach], _coconut.typing.Type[RestartInOrder], _coconut.typing.Type[RestartRevOrder]], ...]]'  #156 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RestartMode]]'  #156 (line in Coconut source)
    else:  #156 (line in Coconut source)
        _coconut_union_variants = ('RestartEach', 'RestartInOrder', 'RestartRevOrder')  #156 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RestartMode = _coconut.class_named(_coconut_py_str('RestartMode'))(_coconut_union_RestartMode)  #156 (line in Coconut source)
class RestartEach(_coconut_union_RestartMode, _coconut.NamedTuple("RestartEach", [("order", 'RestartOrder')]), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('order',)  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        order: RestartOrder  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (order,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('order',))  #162 (line in Coconut source)
class RestartInOrder(_coconut_union_RestartMode, _coconut.NamedTuple("RestartInOrder", [("order", 'RestartOrder')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('order',)  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        order: RestartOrder  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (order,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('order',))  #163 (line in Coconut source)
class RestartRevOrder(_coconut_union_RestartMode, _coconut.NamedTuple("RestartRevOrder", [("order", 'RestartOrder')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('order',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        order: RestartOrder  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (order,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('order',))  #164 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    RestartMode: _coconut.typing.TypeAlias = RestartEach | RestartInOrder | RestartRevOrder  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    _coconut_union_RestartMode.__union_variants__ = (RestartEach, RestartInOrder, RestartRevOrder)  #156 (line in Coconut source)
    _coconut_union_RestartMode.__union__ = _coconut_union_RestartMode  #156 (line in Coconut source)
    RestartMode = _coconut_union_RestartMode  #156 (line in Coconut source)

class _coconut_union_ShutdownMode(_coconut.union_base):  #167 (line in Coconut source)
    """
    data ShutdownMode = SequentialShutdown RestartOrder | ParallelShutdown
    """  #170 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SequentialShutdown], _coconut.typing.Type[ParallelShutdown]], ...]]'  #167 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShutdownMode]]'  #167 (line in Coconut source)
    else:  #167 (line in Coconut source)
        _coconut_union_variants = ('SequentialShutdown', 'ParallelShutdown')  #167 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ShutdownMode = _coconut.class_named(_coconut_py_str('ShutdownMode'))(_coconut_union_ShutdownMode)  #167 (line in Coconut source)
class SequentialShutdown(_coconut_union_ShutdownMode, _coconut.NamedTuple("SequentialShutdown", [("order", 'RestartOrder')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('order',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        order: RestartOrder  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (order,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('order',))  #171 (line in Coconut source)
class ParallelShutdown(_coconut_union_ShutdownMode, _coconut.collections.namedtuple("ParallelShutdown", ()), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ()  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)



if TYPE_CHECKING:  #167 (line in Coconut source)
    ShutdownMode: _coconut.typing.TypeAlias = SequentialShutdown | ParallelShutdown  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    _coconut_union_ShutdownMode.__union_variants__ = (SequentialShutdown, ParallelShutdown)  #167 (line in Coconut source)
    _coconut_union_ShutdownMode.__union__ = _coconut_union_ShutdownMode  #167 (line in Coconut source)
    ShutdownMode = _coconut_union_ShutdownMode  #167 (line in Coconut source)

class _coconut_union_RestartStrategy(_coconut.union_base):  #175 (line in Coconut source)
    """
    data RestartStrategy = RestartOne RestartLimit | RestartAll RestartLimit RestartMode | RestartLeft RestartLimit RestartMode | RestartRight RestartLimit RestartMode
    -- which children to restart if one ends: itself, all of them, or also those
    --  that are before it, or after it
    """  #180 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RestartOne], _coconut.typing.Type[RestartAll], _coconut.typing.Type[RestartLeft], _coconut.typing.Type[RestartRight]], ...]]'  #175 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RestartStrategy]]'  #175 (line in Coconut source)
    else:  #175 (line in Coconut source)
        _coconut_union_variants = ('RestartOne', 'RestartAll', 'RestartLeft', 'RestartRight')  #175 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RestartStrategy = _coconut.class_named(_coconut_py_str('RestartStrategy'))(_coconut_union_RestartStrategy)  #175 (line in Coconut source)
class RestartOne(_coconut_union_RestartStrategy, _coconut.NamedTuple("RestartOne", [("intensity", 'RestartLimit')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('intensity',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        intensity: RestartLimit  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (intensity,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('intensity',))  #181 (line in Coconut source)
class RestartAll(_coconut_union_RestartStrategy, _coconut.NamedTuple("RestartAll", [("intensity", 'RestartLimit'), ("mode", 'RestartMode')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('intensity', 'mode')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        intensity: RestartLimit  #182 (line in Coconut source)
        mode: RestartMode  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (intensity, mode,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('intensity', 'mode'))  #182 (line in Coconut source)
class RestartLeft(_coconut_union_RestartStrategy, _coconut.NamedTuple("RestartLeft", [("intensity", 'RestartLimit'), ("mode", 'RestartMode')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('intensity', 'mode')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        intensity: RestartLimit  #183 (line in Coconut source)
        mode: RestartMode  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (intensity, mode,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('intensity', 'mode'))  #183 (line in Coconut source)
class RestartRight(_coconut_union_RestartStrategy, _coconut.NamedTuple("RestartRight", [("intensity", 'RestartLimit'), ("mode", 'RestartMode')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('intensity', 'mode')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        intensity: RestartLimit  #184 (line in Coconut source)
        mode: RestartMode  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (intensity, mode,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('intensity', 'mode'))  #184 (line in Coconut source)


#: restartOne :: RestartStrategy
if TYPE_CHECKING:  #175 (line in Coconut source)
    RestartStrategy: _coconut.typing.TypeAlias = RestartOne | RestartAll | RestartLeft | RestartRight  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    _coconut_union_RestartStrategy.__union_variants__ = (RestartOne, RestartAll, RestartLeft, RestartRight)  #175 (line in Coconut source)
    _coconut_union_RestartStrategy.__union__ = _coconut_union_RestartStrategy  #175 (line in Coconut source)
    RestartStrategy = _coconut_union_RestartStrategy  #175 (line in Coconut source)

restartOne: RestartStrategy = RestartOne(defaultLimits)  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)

#: restartAll :: RestartStrategy
restartAll: RestartStrategy = RestartAll(defaultLimits, RestartEach(LeftToRight()))  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

#: restartLeft :: RestartStrategy
restartLeft: RestartStrategy = RestartLeft(defaultLimits, RestartEach(LeftToRight()))  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)

#: restartRight :: RestartStrategy
restartRight: RestartStrategy = RestartRight(defaultLimits, RestartEach(LeftToRight()))  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


def getRestartIntensity(strategy: RestartStrategy) -> RestartLimit:  #200 (line in Coconut source)
    """
    getRestartIntensity :: RestartStrategy -> RestartLimit
    """  #203 (line in Coconut source)
    return strategy.intensity  #204 (line in Coconut source)


# Children:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRestartIntensity)  #200 (line in Coconut source)


class _coconut_union_ChildRef(_coconut.union_base):  #210 (line in Coconut source)
    """
    data ChildRef = ChildRunning ChildPid | ChildRunningExtra ChildPid Message | ChildRestarting ChildPid | ChildStopped | ChildStartIgnored
    """  #213 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChildRunning], _coconut.typing.Type[ChildRunningExtra], _coconut.typing.Type[ChildRestarting], _coconut.typing.Type[ChildStopped], _coconut.typing.Type[ChildStartIgnored]], ...]]'  #210 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChildRef]]'  #210 (line in Coconut source)
    else:  #210 (line in Coconut source)
        _coconut_union_variants = ('ChildRunning', 'ChildRunningExtra', 'ChildRestarting', 'ChildStopped', 'ChildStartIgnored')  #210 (line in Coconut source)

    @_coconut_tco  #221 (line in Coconut source)
    def __resolve__(self: ChildRef) -> Process[Maybe[ProcessId]]:  # pyright: ignore[reportGeneralTypeIssues]  #221 (line in Coconut source)
        return _coconut_tail_call_of(Process.__pure__)(_running_pid(self))  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #210 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChildRef = _coconut.class_named(_coconut_py_str('ChildRef'))(_coconut_union_ChildRef)  #210 (line in Coconut source)
class ChildRunning(_coconut_union_ChildRef, _coconut.NamedTuple("ChildRunning", [("pid", 'ChildPid')]), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('pid',)  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        pid: ChildPid  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #214 (line in Coconut source)
class ChildRunningExtra(_coconut_union_ChildRef, _coconut.NamedTuple("ChildRunningExtra", [("pid", 'ChildPid'), ("extra", 'Message')]), _coconut.union_variant):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('pid', 'extra')  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        pid: ChildPid  #215 (line in Coconut source)
        extra: Message  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, extra,) = _coconut.data_field_getters(2)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'extra'))  #215 (line in Coconut source)
class ChildRestarting(_coconut_union_ChildRef, _coconut.NamedTuple("ChildRestarting", [("pid", 'ChildPid')]), _coconut.union_variant):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('pid',)  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        pid: ChildPid  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #216 (line in Coconut source)
class ChildStopped(_coconut_union_ChildRef, _coconut.collections.namedtuple("ChildStopped", ()), _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ()  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)

class ChildStartIgnored(_coconut_union_ChildRef, _coconut.collections.namedtuple("ChildStartIgnored", ()), _coconut.union_variant):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ()  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    ChildRef: _coconut.typing.TypeAlias = ChildRunning | ChildRunningExtra | ChildRestarting | ChildStopped | ChildStartIgnored  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    _coconut_union_ChildRef.__union_variants__ = (ChildRunning, ChildRunningExtra, ChildRestarting, ChildStopped, ChildStartIgnored)  #210 (line in Coconut source)
    _coconut_union_ChildRef.__union__ = _coconut_union_ChildRef  #210 (line in Coconut source)
    ChildRef = _coconut_union_ChildRef  #210 (line in Coconut source)

if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _running_pid(ref: ChildRef) -> Maybe[ProcessId]:  #225 (line in Coconut source)

        if _coconut.isinstance(ref, ChildRunning):  #227 (line in Coconut source)
            _coconut_case_pid_0 = ref.pid  #227 (line in Coconut source)
            return Just(_coconut_case_pid_0)  #227 (line in Coconut source)
        if _coconut.isinstance(ref, ChildRunningExtra):  #228 (line in Coconut source)
            _coconut_case_pid_1 = ref.pid  #228 (line in Coconut source)
            return Just(_coconut_case_pid_1)  #228 (line in Coconut source)
        return nothing  #229 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('1 ref', {"ref": 'ChildRef', "return": 'Maybe[ProcessId]'})  #225 (line in Coconut source)
    def _running_pid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ChildRunning):  #227 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is ChildRunning and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, ChildRunning, 'ChildRunning', 1)  #227 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_pid = _coconut_match_temp_2[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #227 (line in Coconut source)

                return _coconut_tail_call_of(Just)(pid)  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ChildRunningExtra):  #228 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ChildRunningExtra and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, ChildRunningExtra, 'ChildRunningExtra', 2)  #228 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #228 (line in Coconut source)
                        _coconut_match_set_name_pid = _coconut_match_temp_4[0]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #228 (line in Coconut source)

                return _coconut_tail_call_of(Just)(pid)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)

                return nothing  #229 (line in Coconut source)



        if _coconut_match_check_1 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _running_pid', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




def isRunning(ref: ChildRef) -> bool:  #232 (line in Coconut source)
    """
    isRunning :: ChildRef -> Bool
    """  #235 (line in Coconut source)
    return (isinstance)(_running_pid(ref), Just)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRunning)  #232 (line in Coconut source)


def isRestarting(ref: ChildRef) -> bool:  #239 (line in Coconut source)
    """
    isRestarting :: ChildRef -> Bool
    """  #242 (line in Coconut source)
    return (_coconut.isinstance)(ref, ChildRestarting)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRestarting)  #239 (line in Coconut source)


class _coconut_union_ChildType(_coconut.union_base):  #246 (line in Coconut source)
    """
    data ChildType = Worker | Supervisor
    """  #249 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Worker], _coconut.typing.Type[Supervisor]], ...]]'  #246 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChildType]]'  #246 (line in Coconut source)
    else:  #246 (line in Coconut source)
        _coconut_union_variants = ('Worker', 'Supervisor')  #246 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChildType = _coconut.class_named(_coconut_py_str('ChildType'))(_coconut_union_ChildType)  #246 (line in Coconut source)
class Worker(_coconut_union_ChildType, _coconut.collections.namedtuple("Worker", ()), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ()  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)

class Supervisor(_coconut_union_ChildType, _coconut.collections.namedtuple("Supervisor", ()), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ()  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)



if TYPE_CHECKING:  #246 (line in Coconut source)
    ChildType: _coconut.typing.TypeAlias = Worker | Supervisor  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    _coconut_union_ChildType.__union_variants__ = (Worker, Supervisor)  #246 (line in Coconut source)
    _coconut_union_ChildType.__union__ = _coconut_union_ChildType  #246 (line in Coconut source)
    ChildType = _coconut_union_ChildType  #246 (line in Coconut source)

class _coconut_union_RestartPolicy(_coconut.union_base):  #254 (line in Coconut source)
    """
    data RestartPolicy = Permanent | Temporary | Transient | Intrinsic
    -- started again always, never, unless it ended normally, or like that, but
    --  then its supervisor ends normally too
    """  #259 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Permanent], _coconut.typing.Type[Temporary], _coconut.typing.Type[Transient], _coconut.typing.Type[Intrinsic]], ...]]'  #254 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RestartPolicy]]'  #254 (line in Coconut source)
    else:  #254 (line in Coconut source)
        _coconut_union_variants = ('Permanent', 'Temporary', 'Transient', 'Intrinsic')  #254 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RestartPolicy = _coconut.class_named(_coconut_py_str('RestartPolicy'))(_coconut_union_RestartPolicy)  #254 (line in Coconut source)
class Permanent(_coconut_union_RestartPolicy, _coconut.collections.namedtuple("Permanent", ()), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ()  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)

class Temporary(_coconut_union_RestartPolicy, _coconut.collections.namedtuple("Temporary", ()), _coconut.union_variant):  #261 (line in Coconut source)
    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ()  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)

class Transient(_coconut_union_RestartPolicy, _coconut.collections.namedtuple("Transient", ()), _coconut.union_variant):  #262 (line in Coconut source)
    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ()  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)

class Intrinsic(_coconut_union_RestartPolicy, _coconut.collections.namedtuple("Intrinsic", ()), _coconut.union_variant):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ()  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)



if TYPE_CHECKING:  #254 (line in Coconut source)
    RestartPolicy: _coconut.typing.TypeAlias = Permanent | Temporary | Transient | Intrinsic  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    _coconut_union_RestartPolicy.__union_variants__ = (Permanent, Temporary, Transient, Intrinsic)  #254 (line in Coconut source)
    _coconut_union_RestartPolicy.__union__ = _coconut_union_RestartPolicy  #254 (line in Coconut source)
    RestartPolicy = _coconut_union_RestartPolicy  #254 (line in Coconut source)

class _coconut_union_ChildStopPolicy(_coconut.union_base):  #266 (line in Coconut source)
    """
    data ChildStopPolicy = StopTimeout Delay | StopImmediately
    -- how long a child gets when it's asked to exit
    """  #270 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    if TYPE_CHECKING:  #266 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StopTimeout], _coconut.typing.Type[StopImmediately]], ...]]'  #266 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChildStopPolicy]]'  #266 (line in Coconut source)
    else:  #266 (line in Coconut source)
        _coconut_union_variants = ('StopTimeout', 'StopImmediately')  #266 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChildStopPolicy = _coconut.class_named(_coconut_py_str('ChildStopPolicy'))(_coconut_union_ChildStopPolicy)  #266 (line in Coconut source)
class StopTimeout(_coconut_union_ChildStopPolicy, _coconut.NamedTuple("StopTimeout", [("delay", 'AnyDelay')]), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('delay',)  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        delay: AnyDelay  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay,) = _coconut.data_field_getters(1)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay',))  #271 (line in Coconut source)
class StopImmediately(_coconut_union_ChildStopPolicy, _coconut.collections.namedtuple("StopImmediately", ()), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ()  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)



if TYPE_CHECKING:  #266 (line in Coconut source)
    ChildStopPolicy: _coconut.typing.TypeAlias = StopTimeout | StopImmediately  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    _coconut_union_ChildStopPolicy.__union_variants__ = (StopTimeout, StopImmediately)  #266 (line in Coconut source)
    _coconut_union_ChildStopPolicy.__union__ = _coconut_union_ChildStopPolicy  #266 (line in Coconut source)
    ChildStopPolicy = _coconut_union_ChildStopPolicy  #266 (line in Coconut source)

class _coconut_union_RegisteredName(_coconut.union_base):  #275 (line in Coconut source)
    """
    data RegisteredName = LocalName String | CustomRegister (Closure (ChildPid -> Process ()))
    """  #278 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    if TYPE_CHECKING:  #275 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LocalName], _coconut.typing.Type[CustomRegister]], ...]]'  #275 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RegisteredName]]'  #275 (line in Coconut source)
    else:  #275 (line in Coconut source)
        _coconut_union_variants = ('LocalName', 'CustomRegister')  #275 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RegisteredName = _coconut.class_named(_coconut_py_str('RegisteredName'))(_coconut_union_RegisteredName)  #275 (line in Coconut source)
class LocalName(_coconut_union_RegisteredName, _coconut.NamedTuple("LocalName", [("name", 'str')]), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('name',)  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        name: str  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #279 (line in Coconut source)
class CustomRegister(_coconut_union_RegisteredName, _coconut.NamedTuple("CustomRegister", [("register", 'Closure[_coconut.typing.Callable[[ChildPid], Process[Unit]]]')]), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('register',)  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        register: Closure[_coconut.typing.Callable[[ChildPid], Process[Unit]]]  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (register,) = _coconut.data_field_getters(1)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('register',))  #280 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    RegisteredName: _coconut.typing.TypeAlias = LocalName | CustomRegister  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    _coconut_union_RegisteredName.__union_variants__ = (LocalName, CustomRegister)  #275 (line in Coconut source)
    _coconut_union_RegisteredName.__union__ = _coconut_union_RegisteredName  #275 (line in Coconut source)
    RegisteredName = _coconut_union_RegisteredName  #275 (line in Coconut source)

class _coconut_union_ChildStart(_coconut.union_base):  #283 (line in Coconut source)
    """
    data ChildStart = RunClosure (Closure (Process ())) | CreateHandle (Closure (SupervisorPid -> Process (ChildPid, Message)))
    -- what a child does, or something that starts it by itself
    """  #287 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    if TYPE_CHECKING:  #283 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RunClosure], _coconut.typing.Type[CreateHandle]], ...]]'  #283 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChildStart]]'  #283 (line in Coconut source)
    else:  #283 (line in Coconut source)
        _coconut_union_variants = ('RunClosure', 'CreateHandle')  #283 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChildStart = _coconut.class_named(_coconut_py_str('ChildStart'))(_coconut_union_ChildStart)  #283 (line in Coconut source)
class RunClosure(_coconut_union_ChildStart, _coconut.NamedTuple("RunClosure", [("closure", 'Closure[Process[T.Any]]')]), _coconut.union_variant):  #288 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('closure',)  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        closure: Closure[Process[T.Any]]  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (closure,) = _coconut.data_field_getters(1)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('closure',))  #288 (line in Coconut source)
class CreateHandle(_coconut_union_ChildStart, _coconut.NamedTuple("CreateHandle", [("create", 'Closure[_coconut.typing.Callable[[SupervisorPid], Process[(_coconut.typing.Tuple[ChildPid, Message])]]]')]), _coconut.union_variant):  #289 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('create',)  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        create: Closure[_coconut.typing.Callable[[SupervisorPid], Process[(_coconut.typing.Tuple[ChildPid, Message])]]]  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (create,) = _coconut.data_field_getters(1)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('create',))  #289 (line in Coconut source)


if TYPE_CHECKING:  #283 (line in Coconut source)
    ChildStart: _coconut.typing.TypeAlias = RunClosure | CreateHandle  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    _coconut_union_ChildStart.__union_variants__ = (RunClosure, CreateHandle)  #283 (line in Coconut source)
    _coconut_union_ChildStart.__union__ = _coconut_union_ChildStart  #283 (line in Coconut source)
    ChildStart = _coconut_union_ChildStart  #283 (line in Coconut source)

class ChildSpec(_coconut.NamedTuple("ChildSpec", [("childKey", 'ChildKey'), ("childStart", '_coconut.typing.Union[ChildStart, Closure[Process[T.Any]]]'), ("childType", 'ChildType'), ("childRestart", 'RestartPolicy'), ("childRestartDelay", 'Maybe[TimeInterval]'), ("childStop", 'ChildStopPolicy'), ("childRegName", 'Maybe[RegisteredName]')])):  #292 (line in Coconut source)
    """
    data ChildSpec
    -- (a childStart that's a closure of a Process is one for RunClosure. In
    --  Haskell, there are no defaults, and it comes after childStop.) With a
    --  childRestartDelay, there's a pause after too many restarts, instead of
    --  the end of the supervisor
    """  #307 (line in Coconut source)


    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('childKey', 'childStart', 'childType', 'childRestart', 'childRestartDelay', 'childStop', 'childRegName')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        childKey: ChildKey  #292 (line in Coconut source)
        childStart: _coconut.typing.Union[ChildStart, Closure[Process[T.Any]]]  #292 (line in Coconut source)
        childType: ChildType  #292 (line in Coconut source)
        childRestart: RestartPolicy  #292 (line in Coconut source)
        childRestartDelay: Maybe[TimeInterval]  #292 (line in Coconut source)
        childStop: ChildStopPolicy  #292 (line in Coconut source)
        childRegName: Maybe[RegisteredName]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (childKey, childStart, childType, childRestart, childRestartDelay, childStop, childRegName,) = _coconut.data_field_getters(7)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    def __new__(cls,  #292 (line in Coconut source)
        childKey: ChildKey,  #293 (line in Coconut source)
        childStart: _coconut.typing.Union[ChildStart, Closure[Process[T.Any]]],  #294 (line in Coconut source)
        childType: ChildType=Worker(),  #295 (line in Coconut source)
        childRestart: RestartPolicy=Permanent(),  #296 (line in Coconut source)
        childRestartDelay: Maybe[TimeInterval]=nothing,  #297 (line in Coconut source)
        childStop: ChildStopPolicy=StopTimeout(Delay(seconds(5))),  #298 (line in Coconut source)
        childRegName: Maybe[RegisteredName]=nothing):  #299 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (childKey, childStart, childType, childRestart, childRestartDelay, childStop, childRegName))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4]}  #292 (line in Coconut source)
        _field_defaults = {"childType": __new__.__defaults__[0], "childRestart": __new__.__defaults__[1], "childRestartDelay": __new__.__defaults__[2], "childStop": __new__.__defaults__[3], "childRegName": __new__.__defaults__[4]}  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('childKey', 'childStart', 'childType', 'childRestart', 'childRestartDelay', 'childStop', 'childRegName'))  #292 (line in Coconut source)

if TYPE_CHECKING:  #310 (line in Coconut source)
    Child = _coconut.TypeAliasType("Child", '(_coconut.typing.Tuple[ChildRef, ChildSpec])')  # type: _coconut.typing.TypeAlias  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    Child = _coconut_type_alias('Child', '(_coconut.typing.Tuple[ChildRef, ChildSpec])', _coconut.globals())  #310 (line in Coconut source)



if TYPE_CHECKING:  #313 (line in Coconut source)
    def toChildStart(start: _coconut.typing.Union[ChildStart, Closure[Process[T.Any]]]) -> ChildStart:  #313 (line in Coconut source)
        """
    toChildStart :: ToChildStart a => a -> Process ChildStart
    """  #313 (line in Coconut source)

        _coconut_case_item_0 = start  #318 (line in Coconut source)
        if _coconut.bool():  #318 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Closure)  #318 (line in Coconut source)
            proc = _coconut_case_item_0  #318 (line in Coconut source)
            return RunClosure(proc)  #318 (line in Coconut source)
        _coconut_case_start_0 = _coconut_sentinel  #319 (line in Coconut source)
        return T.cast(T.Any, _coconut_case_start_0)  #319 (line in Coconut source)


else:  #313 (line in Coconut source)
    @_coconut_match_params('0 start', {"start": '_coconut.typing.Union[ChildStart, Closure[Process[T.Any]]]', "return": 'ChildStart'})  #313 (line in Coconut source)
    def toChildStart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """
    toChildStart :: ToChildStart a => a -> Process ChildStart
    """  #313 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_2:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("proc" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("proc")  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Closure if TYPE_CHECKING or _coconut_type(Closure) is _coconut_type else _coconut_checkable(Closure)):  #318 (line in Coconut source)
                    _coconut_match_set_name_proc = _coconut_match_temp_5  #318 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Closure, 'Closure', 0, star=True)  #318 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_2 = True  #318 (line in Coconut source)
            if _coconut_match_check_2:  #318 (line in Coconut source)
                proc = _coconut_match_set_name_proc  #318 (line in Coconut source)

                return RunClosure(proc)  #318 (line in Coconut source)

        if not _coconut_match_check_2:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("start" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("start")  #319 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_7  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_match_check_2:  #319 (line in Coconut source)
                start = _coconut_match_set_name_start  #319 (line in Coconut source)

                return T.cast(T.Any, start)  #319 (line in Coconut source)



        if _coconut_match_check_2 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toChildStart', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




class ChildInitFailure(Exception):  #322 (line in Coconut source)
    """
    data ChildInitFailure = ChildInitFailure String | ChildInitIgnore
    -- for a child to raise
    """  #326 (line in Coconut source)


class ChildInitIgnore(ChildInitFailure):  #329 (line in Coconut source)
    """
    ChildInitIgnore :: ChildInitFailure
    -- a child doesn't want to be started, which isn't a failure
    """  #333 (line in Coconut source)


# Answers:


class _coconut_union_StartFailure(_coconut.union_base):  #339 (line in Coconut source)
    """
    data StartFailure = StartFailureDuplicateChild ChildRef | StartFailureAlreadyRunning ChildRef | StartFailureBadClosure StaticLabel | StartFailureDied DiedReason
    """  #342 (line in Coconut source)
    __slots__ = ()  #339 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StartFailureDuplicateChild], _coconut.typing.Type[StartFailureAlreadyRunning], _coconut.typing.Type[StartFailureBadClosure], _coconut.typing.Type[StartFailureDied]], ...]]'  #339 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StartFailure]]'  #339 (line in Coconut source)
    else:  #339 (line in Coconut source)
        _coconut_union_variants = ('StartFailureDuplicateChild', 'StartFailureAlreadyRunning', 'StartFailureBadClosure', 'StartFailureDied')  #339 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StartFailure = _coconut.class_named(_coconut_py_str('StartFailure'))(_coconut_union_StartFailure)  #339 (line in Coconut source)
class StartFailureDuplicateChild(_coconut_union_StartFailure, _coconut.NamedTuple("StartFailureDuplicateChild", [("ref", 'ChildRef')]), _coconut.union_variant):  #343 (line in Coconut source)
    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ('ref',)  #343 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        ref: ChildRef  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #343 (line in Coconut source)
class StartFailureAlreadyRunning(_coconut_union_StartFailure, _coconut.NamedTuple("StartFailureAlreadyRunning", [("ref", 'ChildRef')]), _coconut.union_variant):  #344 (line in Coconut source)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ('ref',)  #344 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        ref: ChildRef  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #344 (line in Coconut source)
class StartFailureBadClosure(_coconut_union_StartFailure, _coconut.NamedTuple("StartFailureBadClosure", [("label", 'StaticLabel')]), _coconut.union_variant):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ('label',)  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        label: StaticLabel  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #345 (line in Coconut source)
class StartFailureDied(_coconut_union_StartFailure, _coconut.NamedTuple("StartFailureDied", [("reason", 'DiedReason')]), _coconut.union_variant):  #346 (line in Coconut source)
    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ('reason',)  #346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        reason: DiedReason  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #346 (line in Coconut source)


if TYPE_CHECKING:  #339 (line in Coconut source)
    StartFailure: _coconut.typing.TypeAlias = StartFailureDuplicateChild | StartFailureAlreadyRunning | StartFailureBadClosure | StartFailureDied  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    _coconut_union_StartFailure.__union_variants__ = (StartFailureDuplicateChild, StartFailureAlreadyRunning, StartFailureBadClosure, StartFailureDied)  #339 (line in Coconut source)
    _coconut_union_StartFailure.__union__ = _coconut_union_StartFailure  #339 (line in Coconut source)
    StartFailure = _coconut_union_StartFailure  #339 (line in Coconut source)

class _coconut_union_AddChildResult(_coconut.union_base):  #349 (line in Coconut source)
    """
    data AddChildResult = ChildAdded ChildRef | ChildFailedToStart StartFailure
    """  #352 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChildAdded], _coconut.typing.Type[ChildFailedToStart]], ...]]'  #349 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AddChildResult]]'  #349 (line in Coconut source)
    else:  #349 (line in Coconut source)
        _coconut_union_variants = ('ChildAdded', 'ChildFailedToStart')  #349 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AddChildResult = _coconut.class_named(_coconut_py_str('AddChildResult'))(_coconut_union_AddChildResult)  #349 (line in Coconut source)
class ChildAdded(_coconut_union_AddChildResult, _coconut.NamedTuple("ChildAdded", [("ref", 'ChildRef')]), _coconut.union_variant):  #353 (line in Coconut source)
    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ('ref',)  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        ref: ChildRef  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #353 (line in Coconut source)
class ChildFailedToStart(_coconut_union_AddChildResult, _coconut.NamedTuple("ChildFailedToStart", [("failure", 'StartFailure')]), _coconut.union_variant):  #354 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ('failure',)  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        failure: StartFailure  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #354 (line in Coconut source)


if TYPE_CHECKING:  #349 (line in Coconut source)
    AddChildResult: _coconut.typing.TypeAlias = ChildAdded | ChildFailedToStart  #349 (line in Coconut source)
else:  #349 (line in Coconut source)
    _coconut_union_AddChildResult.__union_variants__ = (ChildAdded, ChildFailedToStart)  #349 (line in Coconut source)
    _coconut_union_AddChildResult.__union__ = _coconut_union_AddChildResult  #349 (line in Coconut source)
    AddChildResult = _coconut_union_AddChildResult  #349 (line in Coconut source)

class _coconut_union_StartChildResult(_coconut.union_base):  #357 (line in Coconut source)
    """
    data StartChildResult = ChildStartOk ChildRef | ChildStartFailed StartFailure | ChildStartUnknownId
    """  #360 (line in Coconut source)
    __slots__ = ()  #357 (line in Coconut source)
    if TYPE_CHECKING:  #357 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChildStartOk], _coconut.typing.Type[ChildStartFailed], _coconut.typing.Type[ChildStartUnknownId]], ...]]'  #357 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StartChildResult]]'  #357 (line in Coconut source)
    else:  #357 (line in Coconut source)
        _coconut_union_variants = ('ChildStartOk', 'ChildStartFailed', 'ChildStartUnknownId')  #357 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StartChildResult = _coconut.class_named(_coconut_py_str('StartChildResult'))(_coconut_union_StartChildResult)  #357 (line in Coconut source)
class ChildStartOk(_coconut_union_StartChildResult, _coconut.NamedTuple("ChildStartOk", [("ref", 'ChildRef')]), _coconut.union_variant):  #361 (line in Coconut source)
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ('ref',)  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        ref: ChildRef  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #361 (line in Coconut source)
class ChildStartFailed(_coconut_union_StartChildResult, _coconut.NamedTuple("ChildStartFailed", [("failure", 'StartFailure')]), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ('failure',)  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        failure: StartFailure  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #362 (line in Coconut source)
class ChildStartUnknownId(_coconut_union_StartChildResult, _coconut.collections.namedtuple("ChildStartUnknownId", ()), _coconut.union_variant):  #363 (line in Coconut source)
    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ()  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)



if TYPE_CHECKING:  #357 (line in Coconut source)
    StartChildResult: _coconut.typing.TypeAlias = ChildStartOk | ChildStartFailed | ChildStartUnknownId  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    _coconut_union_StartChildResult.__union_variants__ = (ChildStartOk, ChildStartFailed, ChildStartUnknownId)  #357 (line in Coconut source)
    _coconut_union_StartChildResult.__union__ = _coconut_union_StartChildResult  #357 (line in Coconut source)
    StartChildResult = _coconut_union_StartChildResult  #357 (line in Coconut source)

class _coconut_union_RestartChildResult(_coconut.union_base):  #366 (line in Coconut source)
    """
    data RestartChildResult = ChildRestartOk ChildRef | ChildRestartFailed StartFailure | ChildRestartUnknownId
    """  #369 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChildRestartOk], _coconut.typing.Type[ChildRestartFailed], _coconut.typing.Type[ChildRestartUnknownId]], ...]]'  #366 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RestartChildResult]]'  #366 (line in Coconut source)
    else:  #366 (line in Coconut source)
        _coconut_union_variants = ('ChildRestartOk', 'ChildRestartFailed', 'ChildRestartUnknownId')  #366 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RestartChildResult = _coconut.class_named(_coconut_py_str('RestartChildResult'))(_coconut_union_RestartChildResult)  #366 (line in Coconut source)
class ChildRestartOk(_coconut_union_RestartChildResult, _coconut.NamedTuple("ChildRestartOk", [("ref", 'ChildRef')]), _coconut.union_variant):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('ref',)  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        ref: ChildRef  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #370 (line in Coconut source)
class ChildRestartFailed(_coconut_union_RestartChildResult, _coconut.NamedTuple("ChildRestartFailed", [("failure", 'StartFailure')]), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('failure',)  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        failure: StartFailure  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #371 (line in Coconut source)
class ChildRestartUnknownId(_coconut_union_RestartChildResult, _coconut.collections.namedtuple("ChildRestartUnknownId", ()), _coconut.union_variant):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ()  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)



if TYPE_CHECKING:  #366 (line in Coconut source)
    RestartChildResult: _coconut.typing.TypeAlias = ChildRestartOk | ChildRestartFailed | ChildRestartUnknownId  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    _coconut_union_RestartChildResult.__union_variants__ = (ChildRestartOk, ChildRestartFailed, ChildRestartUnknownId)  #366 (line in Coconut source)
    _coconut_union_RestartChildResult.__union__ = _coconut_union_RestartChildResult  #366 (line in Coconut source)
    RestartChildResult = _coconut_union_RestartChildResult  #366 (line in Coconut source)

class _coconut_union_DeleteChildResult(_coconut.union_base):  #375 (line in Coconut source)
    """
    data DeleteChildResult = ChildDeleted | ChildNotFound | ChildNotStopped ChildRef
    """  #378 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChildDeleted], _coconut.typing.Type[ChildNotFound], _coconut.typing.Type[ChildNotStopped]], ...]]'  #375 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DeleteChildResult]]'  #375 (line in Coconut source)
    else:  #375 (line in Coconut source)
        _coconut_union_variants = ('ChildDeleted', 'ChildNotFound', 'ChildNotStopped')  #375 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DeleteChildResult = _coconut.class_named(_coconut_py_str('DeleteChildResult'))(_coconut_union_DeleteChildResult)  #375 (line in Coconut source)
class ChildDeleted(_coconut_union_DeleteChildResult, _coconut.collections.namedtuple("ChildDeleted", ()), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ()  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)

class ChildNotFound(_coconut_union_DeleteChildResult, _coconut.collections.namedtuple("ChildNotFound", ()), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ()  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)

class ChildNotStopped(_coconut_union_DeleteChildResult, _coconut.NamedTuple("ChildNotStopped", [("ref", 'ChildRef')]), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('ref',)  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        ref: ChildRef  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #381 (line in Coconut source)


if TYPE_CHECKING:  #375 (line in Coconut source)
    DeleteChildResult: _coconut.typing.TypeAlias = ChildDeleted | ChildNotFound | ChildNotStopped  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    _coconut_union_DeleteChildResult.__union_variants__ = (ChildDeleted, ChildNotFound, ChildNotStopped)  #375 (line in Coconut source)
    _coconut_union_DeleteChildResult.__union__ = _coconut_union_DeleteChildResult  #375 (line in Coconut source)
    DeleteChildResult = _coconut_union_DeleteChildResult  #375 (line in Coconut source)

class _coconut_union_StopChildResult(_coconut.union_base):  #384 (line in Coconut source)
    """
    data StopChildResult = StopChildOk | StopChildUnknownId
    """  #387 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    if TYPE_CHECKING:  #384 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StopChildOk], _coconut.typing.Type[StopChildUnknownId]], ...]]'  #384 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StopChildResult]]'  #384 (line in Coconut source)
    else:  #384 (line in Coconut source)
        _coconut_union_variants = ('StopChildOk', 'StopChildUnknownId')  #384 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StopChildResult = _coconut.class_named(_coconut_py_str('StopChildResult'))(_coconut_union_StopChildResult)  #384 (line in Coconut source)
class StopChildOk(_coconut_union_StopChildResult, _coconut.collections.namedtuple("StopChildOk", ()), _coconut.union_variant):  #388 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ()  #388 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)

class StopChildUnknownId(_coconut_union_StopChildResult, _coconut.collections.namedtuple("StopChildUnknownId", ()), _coconut.union_variant):  #389 (line in Coconut source)
    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ()  #389 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)



if TYPE_CHECKING:  #384 (line in Coconut source)
    StopChildResult: _coconut.typing.TypeAlias = StopChildOk | StopChildUnknownId  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    _coconut_union_StopChildResult.__union_variants__ = (StopChildOk, StopChildUnknownId)  #384 (line in Coconut source)
    _coconut_union_StopChildResult.__union__ = _coconut_union_StopChildResult  #384 (line in Coconut source)
    StopChildResult = _coconut_union_StopChildResult  #384 (line in Coconut source)

class SupervisorStats(_coconut.NamedTuple("SupervisorStats", [("definedChildren", 'int'), ("definedSupervisors", 'int'), ("definedWorkers", 'int'), ("runningChildren", 'int'), ("runningSupervisors", 'int'), ("runningWorkers", 'int'), ("totalRestarts", 'int')])):  #392 (line in Coconut source)
    """
    data SupervisorStats
    """  #403 (line in Coconut source)


    # Requests:


    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('definedChildren', 'definedSupervisors', 'definedWorkers', 'runningChildren', 'runningSupervisors', 'runningWorkers', 'totalRestarts')  #392 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        definedChildren: int  #392 (line in Coconut source)
        definedSupervisors: int  #392 (line in Coconut source)
        definedWorkers: int  #392 (line in Coconut source)
        runningChildren: int  #392 (line in Coconut source)
        runningSupervisors: int  #392 (line in Coconut source)
        runningWorkers: int  #392 (line in Coconut source)
        totalRestarts: int  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (definedChildren, definedSupervisors, definedWorkers, runningChildren, runningSupervisors, runningWorkers, totalRestarts,) = _coconut.data_field_getters(7)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('definedChildren', 'definedSupervisors', 'definedWorkers', 'runningChildren', 'runningSupervisors', 'runningWorkers', 'totalRestarts'))  #392 (line in Coconut source)

class _Find(_coconut.NamedTuple("_Find", [("key", 'ChildKey')])):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('key',)  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        key: ChildKey  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #409 (line in Coconut source)
class _Stats(_coconut.collections.namedtuple("_Stats", ())):  #410 (line in Coconut source)
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ()  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

class _List(_coconut.collections.namedtuple("_List", ())):  #411 (line in Coconut source)
    __slots__ = ()  #411 (line in Coconut source)
    _coconut_is_data = True  #411 (line in Coconut source)
    __match_args__ = ()  #411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #411 (line in Coconut source)
    def __eq__(self, other):  #411 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #411 (line in Coconut source)
    def __hash__(self):  #411 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #411 (line in Coconut source)
    if not TYPE_CHECKING:  #411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #411 (line in Coconut source)

class _Add(_coconut.NamedTuple("_Add", [("now", 'bool'), ("spec", 'ChildSpec')])):  #412 (line in Coconut source)
    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ('now', 'spec')  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        now: bool  #412 (line in Coconut source)
        spec: ChildSpec  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (now, spec,) = _coconut.data_field_getters(2)  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('now', 'spec'))  #412 (line in Coconut source)
class _Start(_coconut.NamedTuple("_Start", [("key", 'ChildKey')])):  #413 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('key',)  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        key: ChildKey  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #413 (line in Coconut source)
class _Restart(_coconut.NamedTuple("_Restart", [("key", 'ChildKey')])):  #414 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ('key',)  #414 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        key: ChildKey  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #414 (line in Coconut source)
class _Stop(_coconut.NamedTuple("_Stop", [("key", 'ChildKey')])):  #415 (line in Coconut source)
    __slots__ = ()  #415 (line in Coconut source)
    _coconut_is_data = True  #415 (line in Coconut source)
    __match_args__ = ('key',)  #415 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #415 (line in Coconut source)
    def __eq__(self, other):  #415 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #415 (line in Coconut source)
    def __hash__(self):  #415 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #415 (line in Coconut source)
    if not TYPE_CHECKING:  #415 (line in Coconut source)
        key: ChildKey  #415 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #415 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #415 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #415 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #415 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #415 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #415 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #415 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #415 (line in Coconut source)
class _Delete(_coconut.NamedTuple("_Delete", [("key", 'ChildKey')])):  #416 (line in Coconut source)
    __slots__ = ()  #416 (line in Coconut source)
    _coconut_is_data = True  #416 (line in Coconut source)
    __match_args__ = ('key',)  #416 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #416 (line in Coconut source)
    def __eq__(self, other):  #416 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #416 (line in Coconut source)
    def __hash__(self):  #416 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        key: ChildKey  #416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #416 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #416 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #416 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #416 (line in Coconut source)
class _Ignore(_coconut.NamedTuple("_Ignore", [("pid", 'ChildPid')])):  #417 (line in Coconut source)
    __slots__ = ()  #417 (line in Coconut source)
    _coconut_is_data = True  #417 (line in Coconut source)
    __match_args__ = ('pid',)  #417 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #417 (line in Coconut source)
    def __eq__(self, other):  #417 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #417 (line in Coconut source)
    def __hash__(self):  #417 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        pid: ChildPid  #417 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #417 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #417 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #417 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #417 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #417 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #417 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #417 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #417 (line in Coconut source)
class _Delayed(_coconut.NamedTuple("_Delayed", [("key", 'ChildKey'), ("reason", 'DiedReason')])):  #418 (line in Coconut source)
    __slots__ = ()  #418 (line in Coconut source)
    _coconut_is_data = True  #418 (line in Coconut source)
    __match_args__ = ('key', 'reason')  #418 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #418 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #418 (line in Coconut source)
    def __eq__(self, other):  #418 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #418 (line in Coconut source)
    def __hash__(self):  #418 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #418 (line in Coconut source)
    if not TYPE_CHECKING:  #418 (line in Coconut source)
        key: ChildKey  #418 (line in Coconut source)
        reason: DiedReason  #418 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #418 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #418 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #418 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #418 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #418 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, reason,) = _coconut.data_field_getters(2)  #418 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #418 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'reason'))  #418 (line in Coconut source)
class _Go(_coconut.collections.namedtuple("_Go", ())):  #419 (line in Coconut source)
    __slots__ = ()  #419 (line in Coconut source)
    _coconut_is_data = True  #419 (line in Coconut source)
    __match_args__ = ()  #419 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #419 (line in Coconut source)
    def __eq__(self, other):  #419 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #419 (line in Coconut source)
    def __hash__(self):  #419 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #419 (line in Coconut source)
    if not TYPE_CHECKING:  #419 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #419 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #419 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #419 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #419 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #419 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #419 (line in Coconut source)



@_coconut_tco  #422 (line in Coconut source)
def start(  #422 (line in Coconut source)
    strategy: RestartStrategy,  #423 (line in Coconut source)
    shutdown_mode: ShutdownMode,  #424 (line in Coconut source)
    specs: _coconut.typing.Sequence[ChildSpec]  #425 (line in Coconut source)
    ) -> Process[SupervisorPid]:  #426 (line in Coconut source)
    """
    start :: RestartStrategy -> ShutdownMode -> [ChildSpec] -> Process SupervisorPid
    -- which doesn't wait for the children to start, but anything that asks the
    --  supervisor something, such as statistics, does
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(spawnLocal)(run(strategy, shutdown_mode, specs))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #422 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def run(  #435 (line in Coconut source)
    strategy: RestartStrategy,  #436 (line in Coconut source)
    shutdown_mode: ShutdownMode,  #437 (line in Coconut source)
    specs: _coconut.typing.Sequence[ChildSpec]  #438 (line in Coconut source)
    ) -> Process[Unit]:  #439 (line in Coconut source)
    """
    run :: RestartStrategy -> ShutdownMode -> [ChildSpec] -> Process ()
    -- supervises in this process
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(pserve)(  #444 (line in Coconut source)
        specs,  #445 (line in Coconut source)
        _coconut_partial(_started, _State((), {}, strategy, shutdown_mode, (), 0)),  #446 (line in Coconut source)
        prioritised(_definition, _priorities))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #435 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def statistics(supervisor: T.Any) -> Process[SupervisorStats]:  #451 (line in Coconut source)
    """
    statistics :: Addressable a => a -> Process SupervisorStats
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(call)(SupervisorStats, supervisor, _Stats())  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statistics)  #451 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def lookupChild(supervisor: T.Any, key: ChildKey) -> Process[Maybe[Child]]:  #458 (line in Coconut source)
    """
    lookupChild :: Addressable a => a -> ChildKey -> Process (Maybe (ChildRef, ChildSpec))
    """  #461 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Maybe[Child]  #462 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['Maybe[Child]', _coconut_type_expr_0], supervisor, _Find(key))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupChild)  #458 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def listChildren(supervisor: T.Any) -> Process[T.List[Child]]:  #465 (line in Coconut source)
    """
    listChildren :: Addressable a => a -> Process [Child]
    """  #468 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and T.List[Child]  #469 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['T.List[Child]', _coconut_type_expr_1], supervisor, _List())  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listChildren)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def addChild(supervisor: T.Any, spec: ChildSpec) -> Process[AddChildResult]:  #472 (line in Coconut source)
    """
    addChild :: Addressable a => a -> ChildSpec -> Process AddChildResult
    -- without starting it
    """  #476 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and AddChildResult  #477 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['AddChildResult', _coconut_type_expr_2], supervisor, _Add(False, spec))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addChild)  #472 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def startChild(supervisor: T.Any, key: ChildKey) -> Process[StartChildResult]:  #480 (line in Coconut source)
    """
    startChild :: Addressable a => a -> ChildKey -> Process StartChildResult
    -- one that was added, and isn't running
    """  #484 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and StartChildResult  #485 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['StartChildResult', _coconut_type_expr_3], supervisor, _Start(key))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startChild)  #480 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def startNewChild(supervisor: T.Any, spec: ChildSpec) -> Process[AddChildResult]:  #488 (line in Coconut source)
    """
    startNewChild :: Addressable a => a -> ChildSpec -> Process AddChildResult
    """  #491 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and AddChildResult  #492 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['AddChildResult', _coconut_type_expr_4], supervisor, _Add(True, spec))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startNewChild)  #488 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def deleteChild(supervisor: T.Any, key: ChildKey) -> Process[DeleteChildResult]:  #495 (line in Coconut source)
    """
    deleteChild :: Addressable a => a -> ChildKey -> Process DeleteChildResult
    -- one that isn't running
    """  #499 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and DeleteChildResult  #500 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['DeleteChildResult', _coconut_type_expr_5], supervisor, _Delete(key))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteChild)  #495 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def stopChild(supervisor: T.Any, key: ChildKey) -> Process[StopChildResult]:  #503 (line in Coconut source)
    """
    stopChild :: Addressable a => a -> ChildKey -> Process StopChildResult
    """  #506 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and StopChildResult  #507 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['StopChildResult', _coconut_type_expr_6], supervisor, _Stop(key))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopChild)  #503 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def restartChild(supervisor: T.Any, key: ChildKey) -> Process[RestartChildResult]:  #510 (line in Coconut source)
    """
    restartChild :: Addressable a => a -> ChildKey -> Process RestartChildResult
    -- one that was stopped
    """  #514 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and RestartChildResult  #515 (line in Coconut source)
    return _coconut_tail_call_of(call)(_coconut.Annotated['RestartChildResult', _coconut_type_expr_7], supervisor, _Restart(key))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restartChild)  #510 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def shutdown(supervisor: T.Any) -> Process[Unit]:  #518 (line in Coconut source)
    """
    shutdown :: Resolvable a => a -> Process ()
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(resolve(supervisor).__bind__)(_coconut_partial(mapM_, _coconut_complex_partial(exit, {1: ExitShutdown()}, 2, ())))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shutdown)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def shutdownAndWait(supervisor: T.Any) -> Process[Unit]:  #525 (line in Coconut source)
    """
    shutdownAndWait :: Resolvable a => a -> Process ()
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(resolve(supervisor).__bind__)(_coconut_lambda_partial(mapM_, lambda pid: _ended(  #529 (line in Coconut source)
        pid, exit(pid, ExitShutdown()), Infinity())))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shutdownAndWait)  #525 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _ended(  #534 (line in Coconut source)
    pid: ProcessId,  #535 (line in Coconut source)
    stop_it: Process[Unit],  #536 (line in Coconut source)
    delay: AnyDelay  #537 (line in Coconut source)
    ) -> Process[Maybe[DiedReason]]:  #538 (line in Coconut source)
    """Do something that should end a process, and wait for that."""  #539 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #540 (line in Coconut source)
        monitor(pid),  #541 (line in Coconut source)
        unmonitor,  #542 (line in Coconut source)
        lambda ref: stop_it.__bind__(lambda _: waitFor(delay, [matchIf(  #543 (line in Coconut source)
            ProcessMonitorNotification,  #544 (line in Coconut source)
            lambda gone: gone.ref == ref,  #545 (line in Coconut source)
            lambda gone: pure(gone.reason)),])))  #546 (line in Coconut source)


# What a supervisor knows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #534 (line in Coconut source)


# (when there were some, lately)
class _State(_coconut.NamedTuple("_State", [("children", 'T.Tuple[Child, ...]'), ("active", 'T.Mapping[ChildPid, ChildKey]'), ("strategy", 'RestartStrategy'), ("shutdown_mode", 'ShutdownMode'), ("restarts", 'T.Tuple[float, ...]'), ("total", 'int')])):  #554 (line in Coconut source)
    __slots__ = ()  #554 (line in Coconut source)
    _coconut_is_data = True  #554 (line in Coconut source)
    __match_args__ = ('children', 'active', 'strategy', 'shutdown_mode', 'restarts', 'total')  #554 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #554 (line in Coconut source)
    def __eq__(self, other):  #554 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #554 (line in Coconut source)
    def __hash__(self):  #554 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #554 (line in Coconut source)
    if not TYPE_CHECKING:  #554 (line in Coconut source)
        children: T.Tuple[Child, ...]  #554 (line in Coconut source)
        active: T.Mapping[ChildPid, ChildKey]  #554 (line in Coconut source)
        strategy: RestartStrategy  #554 (line in Coconut source)
        shutdown_mode: ShutdownMode  #554 (line in Coconut source)
        restarts: T.Tuple[float, ...]  #554 (line in Coconut source)
        total: int  #554 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #554 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #554 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #554 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #554 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #554 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (children, active, strategy, shutdown_mode, restarts, total,) = _coconut.data_field_getters(6)  #554 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #554 (line in Coconut source)

    def find(self, key: ChildKey) -> Maybe[Child]:  #563 (line in Coconut source)
        return next(  #563 (line in Coconut source)
            (Just(child) for child in self.children if child[1].childKey == key), nothing)  #564 (line in Coconut source)


    @_coconut_tco  #567 (line in Coconut source)
    def put(self, key: ChildKey, ref: ChildRef) -> _State:  #567 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(children=tuple(  #567 (line in Coconut source)
            ((ref, spec) if spec.childKey == key else (old, spec)  #568 (line in Coconut source)
            for old, spec in self.children)))  #569 (line in Coconut source)


    @_coconut_tco  #572 (line in Coconut source)
    def add(self, ref: ChildRef, spec: ChildSpec) -> _State:  #572 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(children=(*self.children, (ref, spec)))  #573 (line in Coconut source)


    @_coconut_tco  #575 (line in Coconut source)
    def remove(self, key: ChildKey) -> _State:  #575 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(children=tuple(  #575 (line in Coconut source)
            (child for child in self.children if child[1].childKey != key)))  #576 (line in Coconut source)


    @_coconut_tco  #579 (line in Coconut source)
    def ended(self, spec: ChildSpec) -> _State:  #579 (line in Coconut source)
        if spec.childRestart == Temporary():  #580 (line in Coconut source)
            return _coconut_tail_call_of(self.remove)(spec.childKey)  #580 (line in Coconut source)
        return _coconut_tail_call_of(self.put)(spec.childKey, ChildStopped())  #581 (line in Coconut source)


    @_coconut_tco  #584 (line in Coconut source)
    def running(self, ref: ChildRef, spec: ChildSpec) -> _State:  #584 (line in Coconut source)
        return _coconut_tail_call_of(self.put(  #584 (line in Coconut source)
            spec.childKey, ref  #585 (line in Coconut source)
            )._replace)(active={**self.active, **{  #586 (line in Coconut source)
            pid: spec.childKey for pid in _running_pid(ref).__toList__()}})  #587 (line in Coconut source)


    @_coconut_tco  #590 (line in Coconut source)
    def forget(self, pid: ChildPid) -> _State:  #590 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #590 (line in Coconut source)
            active={p: key for p, key in self.active.items() if p != pid})  #591 (line in Coconut source)


    @_coconut_tco  #594 (line in Coconut source)
    def restarted(self) -> Maybe[_State]:  #594 (line in Coconut source)
        """If there haven't been too many, once more."""  #595 (line in Coconut source)
        now = _time.monotonic()  #596 (line in Coconut source)
        most, slot = self.strategy.intensity  #597 (line in Coconut source)
        recent = tuple(  #598 (line in Coconut source)
            (t for t in (*self.restarts, now) if now - t <= asTimeout(slot) / 1000000))  #599 (line in Coconut source)
        if len(recent) > most.maxNumberOfRestarts:  #601 (line in Coconut source)
            return nothing  #601 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self._replace(restarts=recent, total=self.total + 1))  #602 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('children', 'active', 'strategy', 'shutdown_mode', 'restarts', 'total'))  #601 (line in Coconut source)

def _stats(state: _State) -> SupervisorStats:  #606 (line in Coconut source)
    kinds = [(isRunning(ref), spec.childType) for ref, spec in state.children]  #607 (line in Coconut source)
    alive = [kind for up, kind in kinds if up]  #608 (line in Coconut source)
    every = [kind for _, kind in kinds]  #609 (line in Coconut source)
    return SupervisorStats(  #610 (line in Coconut source)
        len(every),  #611 (line in Coconut source)
        every.count(Supervisor()),  #612 (line in Coconut source)
        every.count(Worker()),  #613 (line in Coconut source)
        len(alive),  #614 (line in Coconut source)
        alive.count(Supervisor()),  #615 (line in Coconut source)
        alive.count(Worker()),  #616 (line in Coconut source)
        state.total)  #617 (line in Coconut source)


# Starting children:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stats)  #606 (line in Coconut source)


@do  #624 (line in Coconut source)
@_coconut_lazy_annotated  #625 (line in Coconut source)
async def _start_child(spec: ChildSpec) -> Process[Either[StartFailure, ChildRef]]:  #625 (line in Coconut source)
    how = toChildStart(spec.childStart)  #626 (line in Coconut source)
    found = await _open(how.closure if (_coconut.isinstance)(how, RunClosure) else how.create)  #627 (line in Coconut source)
    if (isinstance)(found, Left):  #628 (line in Coconut source)
        await say(f"child {spec.childKey} can't be started: {found.x}")  #629 (line in Coconut source)
        return pure(Left(StartFailureBadClosure(found.x)))  #630 (line in Coconut source)
    return (  #631 (line in Coconut source)
        _run_child(spec, found.x) if (_coconut.isinstance)(how, RunClosure)  #632 (line in Coconut source)
        else _create_child(spec, found.x)  #633 (line in Coconut source)
        ).__fmap__(Right)  #634 (line in Coconut source)



@_coconut_tco  #637 (line in Coconut source)
def _open(closure: Closure[T.Any]) -> Process[Either[str, T.Any]]:  #637 (line in Coconut source)
    # (its function can fail too)
    return _coconut_tail_call_of(catch)(getSelfPid.__bind__(lambda _: unClosure(closure)).__fmap__(Right), _why)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #637 (line in Coconut source)


if TYPE_CHECKING:  #642 (line in Coconut source)
    @_coconut_tco  #642 (line in Coconut source)
    def _why(exc: Exception) -> Process[Either[str, T.Any]]:  #642 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ChildInitFailure, _coconut.typing.cast(ChildInitFailure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #645 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_0):  #645 (line in Coconut source)
            _coconut_case_exc_0 = exc  #645 (line in Coconut source)
            return Process.__pure__(Right(throwM(_coconut_case_exc_0)))  #645 (line in Coconut source)
        return Process.__pure__(Left(str(exc) or type(exc).__name__))  #646 (line in Coconut source)


else:  #642 (line in Coconut source)
    @_coconut_tco  #642 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'Exception', "return": 'Process[Either[str, T.Any]]'})  #642 (line in Coconut source)
    def _why(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #642 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #642 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #642 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #642 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #642 (line in Coconut source)
        # (as if it had been raised by the child)
        if not _coconut_match_check_3:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #645 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #645 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #645 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, ChildInitFailure):  #645 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_8  #645 (line in Coconut source)
                    if not _coconut_match_kwargs:  #645 (line in Coconut source)
                        _coconut_match_check_3 = True  #645 (line in Coconut source)
            if _coconut_match_check_3:  #645 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #645 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(Right(throwM(exc)))  #645 (line in Coconut source)

        if not _coconut_match_check_3:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #646 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_9  #646 (line in Coconut source)
                if not _coconut_match_kwargs:  #646 (line in Coconut source)
                    _coconut_match_check_3 = True  #646 (line in Coconut source)
            if _coconut_match_check_3:  #646 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #646 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(Left(str(exc) or type(exc).__name__))  #646 (line in Coconut source)



        if _coconut_match_check_3 is False:  #642 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _why', _coconut_match_args, _coconut_match_kwargs)  #642 (line in Coconut source)




@do  #649 (line in Coconut source)
@_coconut_lazy_annotated  #650 (line in Coconut source)
async def _run_child(spec: ChildSpec, proc: Process[T.Any]) -> Process[ChildRef]:  #650 (line in Coconut source)
    us = await getSelfPid  #651 (line in Coconut source)
    pid = await spawnLocal(_child(us, spec, proc))  #652 (line in Coconut source)
    await monitor(pid)  #653 (line in Coconut source)
    await send(pid, _Go())  #654 (line in Coconut source)
    return pure(ChildRunning(pid))  #655 (line in Coconut source)



@do  #658 (line in Coconut source)
@_coconut_lazy_annotated  #659 (line in Coconut source)
async def _child(  #659 (line in Coconut source)
    us: SupervisorPid,  #660 (line in Coconut source)
    spec: ChildSpec,  #661 (line in Coconut source)
    proc: Process[T.Any]  #662 (line in Coconut source)
    ) -> Process[Unit]:  #663 (line in Coconut source)
    await link(us)  #664 (line in Coconut source)
    await mapM_(_register(await getSelfPid), spec.childRegName)  #665 (line in Coconut source)
    await expect(_Go)  #666 (line in Coconut source)
    return catch(  #667 (line in Coconut source)
        catch(Process.resolve(proc).__fmap__(const(())), _exit_of_child),  #668 (line in Coconut source)
        _coconut_partial(_failure_of_child, us, spec))  #669 (line in Coconut source)



@_coconut_tco  #673 (line in Coconut source)
def _exit_of_child(exc: ProcessExitException) -> Process[Unit]:  #673 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and ExitReason  #677 (line in Coconut source)
    _coconut_where_reason_0: T.Any = unwrapMessage(_coconut.Annotated['ExitReason', _coconut_type_expr_8], exc.message)  #677 (line in Coconut source)


    if (isinstance)(_coconut_where_reason_0, Just) and not (isinstance)(_coconut_where_reason_0.x, ExitOther):  #674 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #674 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(exc)  #675 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_of_child)  #673 (line in Coconut source)


if TYPE_CHECKING:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    def _failure_of_child(us: SupervisorPid, spec: ChildSpec, exc: Exception) -> Process[Unit]:  #680 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ChildInitIgnore, 'ChildInitIgnore', 0)  # type: _coconut_matched_fields  #682 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ChildInitIgnore, _coconut.typing.cast(ChildInitIgnore, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #682 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_1):  #682 (line in Coconut source)
            return getSelfPid.__bind__(lambda pid: cast(us, _Ignore(pid)))  #682 (line in Coconut source)
        return say(  #683 (line in Coconut source)
            f"child {spec.childKey} ended: {str(exc) or type(exc).__name__}"  #684 (line in Coconut source)
            ).__bind__(lambda _: throwM(exc))  #685 (line in Coconut source)


else:  #680 (line in Coconut source)
    @_coconut_tco  #680 (line in Coconut source)
    @_coconut_match_params('0 us, spec, exc', {"us": 'SupervisorPid', "spec": 'ChildSpec', "exc": 'Exception', "return": 'Process[Unit]'})  #680 (line in Coconut source)
    def _failure_of_child(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #680 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #680 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #680 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #680 (line in Coconut source)
        if not _coconut_match_check_4:  #682 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("us" not in _coconut_match_kwargs):  #682 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[0]  #682 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #682 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ChildInitIgnore):  #682 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ChildInitIgnore, 'ChildInitIgnore', 0)  # type: _coconut_matched_fields  #682 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #682 (line in Coconut source)
                        if not _coconut_match_kwargs:  #682 (line in Coconut source)
                            _coconut_match_check_4 = True  #682 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #682 (line in Coconut source)
                        _coconut_match_check_4 = None  #682 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, ChildInitIgnore, 'ChildInitIgnore', 0, ())  #682 (line in Coconut source)
            if _coconut_match_check_4:  #682 (line in Coconut source)
                us = _coconut_match_set_name_us  #682 (line in Coconut source)

                return _coconut_tail_call_of(getSelfPid.__bind__)(lambda pid: cast(us, _Ignore(pid)))  #682 (line in Coconut source)

        if not _coconut_match_check_4:  #683 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("spec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("spec")  #683 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #683 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_12  #683 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_13  #683 (line in Coconut source)
                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                    _coconut_match_check_4 = True  #683 (line in Coconut source)
            if _coconut_match_check_4:  #683 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #683 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #683 (line in Coconut source)

                return _coconut_tail_call_of(say(  #683 (line in Coconut source)
                    f"child {spec.childKey} ended: {str(exc) or type(exc).__name__}"  #684 (line in Coconut source)
                    ).__bind__)(lambda _: throwM(exc))  #685 (line in Coconut source)



        if not _coconut_match_check_4:  #680 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failure_of_child', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #680 (line in Coconut source)




@do  #688 (line in Coconut source)
@_coconut_lazy_annotated  #689 (line in Coconut source)
async def _create_child(  #689 (line in Coconut source)
    spec: ChildSpec,  #690 (line in Coconut source)
    create: _coconut.typing.Callable[[SupervisorPid], Process[(_coconut.typing.Tuple[ChildPid, Message])]]  #691 (line in Coconut source)
    ) -> Process[ChildRef]:  #692 (line in Coconut source)
    pid, extra = await create(await getSelfPid)  #693 (line in Coconut source)
    await monitor(pid)  #694 (line in Coconut source)
    await mapM_(_register(pid), spec.childRegName)  #695 (line in Coconut source)
    return pure(ChildRunningExtra(pid, extra))  #696 (line in Coconut source)



def _register(pid: ChildPid) -> (_coconut.typing.Callable[[RegisteredName], Process[Unit]]):  #699 (line in Coconut source)
    return _coconut_partial(_register_as, pid)  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #699 (line in Coconut source)


if TYPE_CHECKING:  #702 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    def _register_as(pid: ChildPid, name: RegisteredName) -> Process[Unit]:  #702 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #702 (line in Coconut source)
            if _coconut.isinstance(name, LocalName) or _coconut.isinstance(name, CustomRegister):  #702 (line in Coconut source)
                pass  #702 (line in Coconut source)
            else:  #702 (line in Coconut source)
                _coconut.match_must_be_total(name)  #702 (line in Coconut source)
        if _coconut.isinstance(name, LocalName):  #704 (line in Coconut source)
            _coconut_case_name_0 = name.name  #704 (line in Coconut source)
            return register(_coconut_case_name_0, pid)  #704 (line in Coconut source)
        if _coconut.isinstance(name, CustomRegister):  #705 (line in Coconut source)
            closure = name.register  #705 (line in Coconut source)
            return unClosure(closure).__bind__(lambda tell: tell(pid))  #705 (line in Coconut source)


        # The server:


        raise _coconut.NotImplementedError  #702 (line in Coconut source)
else:  #702 (line in Coconut source)
    @_coconut_tco  #702 (line in Coconut source)
    @_coconut_match_params('2 pid, name', {"pid": 'ChildPid', "name": 'RegisteredName', "return": 'Process[Unit]'})  #702 (line in Coconut source)
    def _register_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #702 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #702 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #702 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #702 (line in Coconut source)
        if not _coconut_match_check_5:  #704 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pid" not in _coconut_match_kwargs):  #704 (line in Coconut source)
                _coconut_match_set_name_pid = _coconut_match_args[0]  #704 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #704 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, LocalName):  #704 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is LocalName and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, LocalName, 'LocalName', 1)  #704 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #704 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #704 (line in Coconut source)
                        if not _coconut_match_kwargs:  #704 (line in Coconut source)
                            _coconut_match_check_5 = True  #704 (line in Coconut source)
            if _coconut_match_check_5:  #704 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #704 (line in Coconut source)
                name = _coconut_match_set_name_name  #704 (line in Coconut source)

                return _coconut_tail_call_of(register)(name, pid)  #704 (line in Coconut source)

        if not _coconut_match_check_5:  #705 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pid" not in _coconut_match_kwargs):  #705 (line in Coconut source)
                _coconut_match_set_name_pid = _coconut_match_args[0]  #705 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #705 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, CustomRegister):  #705 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is CustomRegister and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, CustomRegister, 'CustomRegister', 1)  #705 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #705 (line in Coconut source)
                        _coconut_match_set_name_closure = _coconut_match_temp_17[0]  #705 (line in Coconut source)
                        if not _coconut_match_kwargs:  #705 (line in Coconut source)
                            _coconut_match_check_5 = True  #705 (line in Coconut source)
            if _coconut_match_check_5:  #705 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #705 (line in Coconut source)
                closure = _coconut_match_set_name_closure  #705 (line in Coconut source)

                return _coconut_tail_call_of(unClosure(closure).__bind__)(lambda tell: tell(pid))  #705 (line in Coconut source)






        if _coconut_match_check_5 is False:  #702 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _register_as', _coconut_match_args, _coconut_match_kwargs)  #702 (line in Coconut source)




@_coconut_tco  #711 (line in Coconut source)
def _started(state: _State, specs: _coconut.typing.Sequence[ChildSpec]) -> Process[InitResult[_State]]:  #711 (line in Coconut source)
    return _coconut_tail_call_of(catch)(  #711 (line in Coconut source)
        foldM(_first_start, state, specs).__fmap__(lambda every: InitOk(every, Infinity())),  #712 (line in Coconut source)
        _not_started)  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #711 (line in Coconut source)


@_coconut_tco  #717 (line in Coconut source)
def _not_started(exc: Exception) -> Process[InitResult[_State]]:  #717 (line in Coconut source)
    return _coconut_tail_call_of(say(  #717 (line in Coconut source)
        f"the supervisor can't be started: {exc}"  #718 (line in Coconut source)
        ).__fmap__)(const(InitStop(str(exc))))  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_started)  #717 (line in Coconut source)


@do  #722 (line in Coconut source)
@_coconut_lazy_annotated  #723 (line in Coconut source)
async def _first_start(state: _State, spec: ChildSpec) -> Process[_State]:  #723 (line in Coconut source)
    there = state.find(spec.childKey)  #724 (line in Coconut source)
    if (isinstance)(there, Just):  #725 (line in Coconut source)
        return throwM(ChildInitFailure(show(StartFailureDuplicateChild(there.x[0]))))  #726 (line in Coconut source)
    started = await _start_child(spec)  #727 (line in Coconut source)
    if (isinstance)(started, Left):  #728 (line in Coconut source)
        return throwM(ChildInitFailure(show(started.x)))  #729 (line in Coconut source)
    return pure(state.add(started.x, spec).running(started.x, spec))  #730 (line in Coconut source)



@do  #733 (line in Coconut source)
@_coconut_lazy_annotated  #734 (line in Coconut source)
async def _start_known(  #734 (line in Coconut source)
    state: _State,  #735 (line in Coconut source)
    spec: ChildSpec  #736 (line in Coconut source)
    ) -> Process[Either[StartFailure, (_coconut.typing.Tuple[ChildRef, _State])]]:  #737 (line in Coconut source)
    started = await _start_child(spec)  #738 (line in Coconut source)
    return pure(started.__fmap__(lambda ref: (ref, state.running(ref, spec))))  #739 (line in Coconut source)



@_coconut_tco  #742 (line in Coconut source)
def _on_find(state: _State, req: _Find) -> Process[ProcessReply[T.Any, _State]]:  #742 (line in Coconut source)
    return _coconut_tail_call_of(reply)(state.find(req.key), state)  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_find)  #742 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def _on_list(state: _State, _: _List) -> Process[ProcessReply[T.Any, _State]]:  #746 (line in Coconut source)
    return _coconut_tail_call_of(reply)([*state.children,], state)  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_list)  #746 (line in Coconut source)


@_coconut_tco  #750 (line in Coconut source)
def _on_stats(state: _State, _: _Stats) -> Process[ProcessReply[T.Any, _State]]:  #750 (line in Coconut source)
    return _coconut_tail_call_of(reply)(_stats(state), state)  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_stats)  #750 (line in Coconut source)


@do  #754 (line in Coconut source)
@_coconut_lazy_annotated  #755 (line in Coconut source)
async def _on_add(  #755 (line in Coconut source)
    state: _State,  #756 (line in Coconut source)
    req: _Add  #757 (line in Coconut source)
    ) -> Process[ProcessReply[AddChildResult, _State]]:  #758 (line in Coconut source)
    there = state.find(req.spec.childKey)  #759 (line in Coconut source)
    if (isinstance)(there, Just):  #760 (line in Coconut source)
        return reply(ChildFailedToStart(StartFailureDuplicateChild(there.x[0])), state)  #761 (line in Coconut source)
    if not req.now:  #762 (line in Coconut source)
        return reply(ChildAdded(ChildStopped()), state.add(ChildStopped(), req.spec))  #763 (line in Coconut source)
    started = await _start_child(req.spec)  #764 (line in Coconut source)
    return (  #765 (line in Coconut source)
        reply(ChildFailedToStart(started.x), state) if (isinstance)(started, Left)  #766 (line in Coconut source)
        else reply(  #767 (line in Coconut source)
            ChildAdded(started.x),  #768 (line in Coconut source)
            state.add(started.x, req.spec).running(started.x, req.spec)))  #769 (line in Coconut source)



@do  #774 (line in Coconut source)
@_coconut_lazy_annotated  #775 (line in Coconut source)
async def _again(  #775 (line in Coconut source)
    state: _State,  #776 (line in Coconut source)
    key: ChildKey,  #777 (line in Coconut source)
    unknown: T.Any,  #778 (line in Coconut source)
    failed: T.Any,  #779 (line in Coconut source)
    ok: T.Any  #780 (line in Coconut source)
    ) -> Process[ProcessReply[T.Any, _State]]:  #781 (line in Coconut source)
    """Start a child that isn't running."""  #782 (line in Coconut source)
    found = state.find(key)  #783 (line in Coconut source)
    if not (isinstance)(found, Just):  #784 (line in Coconut source)
        return reply(unknown, state)  #785 (line in Coconut source)
    ref, spec = found.x  #786 (line in Coconut source)
    if isRunning(ref) or isRestarting(ref):  #787 (line in Coconut source)
        return reply(failed(StartFailureAlreadyRunning(ref)), state)  #788 (line in Coconut source)
    started = await _start_known(state, spec)  #789 (line in Coconut source)
    return (  #790 (line in Coconut source)
        reply(failed(started.x), state) if (isinstance)(started, Left)  #791 (line in Coconut source)
        else reply(ok(started.x[0]), started.x[1]))  #792 (line in Coconut source)



@_coconut_tco  #796 (line in Coconut source)
def _on_start(state: _State, req: _Start) -> Process[ProcessReply[T.Any, _State]]:  #796 (line in Coconut source)
    return _coconut_tail_call_of(_again)(state, req.key, ChildStartUnknownId(), ChildStartFailed, ChildStartOk)  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_start)  #796 (line in Coconut source)


@_coconut_tco  #800 (line in Coconut source)
def _on_restart(state: _State, req: _Restart) -> Process[ProcessReply[T.Any, _State]]:  #800 (line in Coconut source)
    return _coconut_tail_call_of(_again)(state, req.key, ChildRestartUnknownId(), ChildRestartFailed, ChildRestartOk)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_restart)  #800 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def _on_delete(  #804 (line in Coconut source)
    state: _State,  #805 (line in Coconut source)
    req: _Delete  #806 (line in Coconut source)
    ) -> Process[ProcessReply[DeleteChildResult, _State]]:  #807 (line in Coconut source)
    _coconut_where_found_0 = state.find(req.key)  #813 (line in Coconut source)


    if not (isinstance)(_coconut_where_found_0, Just):  #808 (line in Coconut source)
        return _coconut_tail_call_of(reply)(ChildNotFound(), state)  #808 (line in Coconut source)
    if (_coconut.isinstance)(_coconut_where_found_0.x[0], (ChildStopped, ChildStartIgnored)):  #810 (line in Coconut source)
        return _coconut_tail_call_of(reply)(ChildDeleted(), state.remove(req.key))  #809 (line in Coconut source)
    return _coconut_tail_call_of(reply)(ChildNotStopped(_coconut_where_found_0.x[0]), state)  #811 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_delete)  #804 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def _on_stop(  #816 (line in Coconut source)
    state: _State,  #817 (line in Coconut source)
    req: _Stop  #818 (line in Coconut source)
    ) -> Process[ProcessReply[StopChildResult, _State]]:  #819 (line in Coconut source)
    _coconut_where_found_1 = state.find(req.key)  #824 (line in Coconut source)


    if (isinstance)(_coconut_where_found_1, Just):  #821 (line in Coconut source)
        return _coconut_tail_call_of(_stop_child(state, _coconut_where_found_1.x).__bind__)(_coconut_partial(reply, StopChildOk()))  #820 (line in Coconut source)
    return _coconut_tail_call_of(reply)(StopChildUnknownId(), state)  #822 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_stop)  #816 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def _on_ignore(state: _State, req: _Ignore) -> Process[ProcessAction[_State]]:  #827 (line in Coconut source)
    key = state.active.get(req.pid)  #828 (line in Coconut source)
    if key is None:  #829 (line in Coconut source)
        return _coconut_tail_call_of(continue_)(state)  #830 (line in Coconut source)
    left = state.forget(req.pid)  #831 (line in Coconut source)
    return _coconut_tail_call_of(continue_)(  #832 (line in Coconut source)
        left.remove(key) if _child_of(state, key)[1].childRestart == Temporary()  #833 (line in Coconut source)
        else left.put(key, ChildStartIgnored()))  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ignore)  #827 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def _on_end(  #838 (line in Coconut source)
    state: _State,  #839 (line in Coconut source)
    gone: ProcessMonitorNotification  #840 (line in Coconut source)
    ) -> Process[ProcessAction[_State]]:  #841 (line in Coconut source)
    _coconut_where_key_0 = state.active.get(gone.pid)  #845 (line in Coconut source)
    _coconut_where_child_0 = nothing if _coconut_where_key_0 is None else state.find(_coconut_where_key_0)  #846 (line in Coconut source)


    if (isinstance)(_coconut_where_child_0, Just):  #842 (line in Coconut source)
        return _coconut_tail_call_of(_restart)(state.forget(gone.pid), _coconut_where_child_0.x, gone.reason)  #842 (line in Coconut source)
    return _coconut_tail_call_of(continue_)(state)  #843 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_end)  #838 (line in Coconut source)


@_coconut_tco  #849 (line in Coconut source)
def _on_delayed(state: _State, req: _Delayed) -> Process[ProcessAction[_State]]:  #849 (line in Coconut source)
    _coconut_where_child_1 = state.find(req.key)  #854 (line in Coconut source)


    # Restarting:


    if (isinstance)(_coconut_where_child_1, Just) and isRestarting(_coconut_where_child_1.x[0]):  #851 (line in Coconut source)
        return _coconut_tail_call_of(_restart_child)(state, _coconut_where_child_1.x, req.reason)  #850 (line in Coconut source)
    return _coconut_tail_call_of(continue_)(state)  #852 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_delayed)  #849 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def _restart(  #860 (line in Coconut source)
    state: _State,  #861 (line in Coconut source)
    child: Child,  #862 (line in Coconut source)
    reason: DiedReason  #863 (line in Coconut source)
    ) -> Process[ProcessAction[_State]]:  #864 (line in Coconut source)
    """What to do about a child that has ended."""  #865 (line in Coconut source)
    ref, spec = child  #866 (line in Coconut source)
    normal = not (isinstance)(reason, DiedException)  #867 (line in Coconut source)
    if normal and spec.childRestart == Intrinsic():  #870 (line in Coconut source)
        return _coconut_tail_call_of(stopWith)(state.ended(spec), ExitNormal())  #869 (line in Coconut source)
    if spec.childRestart == Temporary() or normal and spec.childRestart == Transient():  #872 (line in Coconut source)
        return _coconut_tail_call_of(continue_)(state.ended(spec))  #871 (line in Coconut source)
    if (_coconut.isinstance)(state.strategy, RestartOne):  #876 (line in Coconut source)
        return _coconut_tail_call_of(_restart_child)(state, child, reason)  #875 (line in Coconut source)
    return _coconut_tail_call_of(_restart_branch)(  #877 (line in Coconut source)
            state.put(spec.childKey, ChildStopped()), spec, state.strategy)  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restart)  #860 (line in Coconut source)


@do  #883 (line in Coconut source)
@_coconut_lazy_annotated  #884 (line in Coconut source)
async def _restart_child(  #884 (line in Coconut source)
    state: _State,  #885 (line in Coconut source)
    child: Child,  #886 (line in Coconut source)
    reason: DiedReason  #887 (line in Coconut source)
    ) -> Process[ProcessAction[_State]]:  #888 (line in Coconut source)
    ref, spec = child  #889 (line in Coconut source)
    allowed = state.restarted()  #890 (line in Coconut source)
    if (isinstance)(allowed, Just):  #891 (line in Coconut source)
        started = await _start_known(allowed.x, spec)  #892 (line in Coconut source)
        return continue_(started.x[1]) if (isinstance)(started, Right) else stopWith(  #893 (line in Coconut source)
            allowed.x.put(spec.childKey, ChildStopped()),  #894 (line in Coconut source)
            ExitOther(f"Unrecoverable error in child {spec.childKey}"))  #895 (line in Coconut source)
    if not (isinstance)(spec.childRestartDelay, Just):  #897 (line in Coconut source)
        return _too_often  #898 (line in Coconut source)
    return evalAfter(  #899 (line in Coconut source)
        spec.childRestartDelay.x,  #900 (line in Coconut source)
        _Delayed(spec.childKey, reason),  #901 (line in Coconut source)
        state.put(spec.childKey, ChildRestarting(_last_pid(ref))))  #902 (line in Coconut source)



def _last_pid(ref: ChildRef) -> ProcessId:  #906 (line in Coconut source)
    return T.cast(T.Any, ref).pid  #906 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_pid)  #906 (line in Coconut source)


_too_often: Process[T.Any] = die(ExitOther("ReachedMaxRestartIntensity"))  #909 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #909 (line in Coconut source)


@do  #912 (line in Coconut source)
@_coconut_lazy_annotated  #913 (line in Coconut source)
async def _restart_branch(  #913 (line in Coconut source)
    state: _State,  #914 (line in Coconut source)
    spec: ChildSpec,  #915 (line in Coconut source)
    strategy: _coconut.typing.Union[RestartAll, RestartLeft, RestartRight]  #916 (line in Coconut source)
    ) -> Process[ProcessAction[_State]]:  #917 (line in Coconut source)
    allowed = state.restarted()  #918 (line in Coconut source)
    if not (isinstance)(allowed, Just):  #919 (line in Coconut source)
        return _too_often  #920 (line in Coconut source)
    keys = [other.childKey for _, other in state.children]  #921 (line in Coconut source)
    place = keys.index(spec.childKey)  #922 (line in Coconut source)
    # (those that are concerned, in the order of the mode)
    branch = _ordered(strategy.mode.order, (  #924 (line in Coconut source)
        keys if (_coconut.isinstance)(strategy, RestartAll)  #925 (line in Coconut source)
        else keys[:place + 1] if (_coconut.isinstance)(strategy, RestartLeft)  #926 (line in Coconut source)
        else keys[place:]))  #927 (line in Coconut source)
    return (  #929 (line in Coconut source)
        foldM(_stop_and_start, allowed.x, branch) if (_coconut.isinstance)(strategy.mode, RestartEach)  #930 (line in Coconut source)
        else foldM(_stop_key, allowed.x, branch).__bind__(lambda stopped: foldM(  #931 (line in Coconut source)
            _start_key,  #932 (line in Coconut source)
            stopped,  #933 (line in Coconut source)
            branch if (_coconut.isinstance)(strategy.mode, RestartInOrder) else branch[::-1]))  #934 (line in Coconut source)
        ).__bind__(continue_)  #936 (line in Coconut source)



if TYPE_CHECKING:  #939 (line in Coconut source)
    def _ordered(order: RestartOrder, keys: T.List[T.Any]) -> T.List[T.Any]:  #939 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #939 (line in Coconut source)
            if _coconut.isinstance(order, LeftToRight) or _coconut.isinstance(order, RightToLeft):  #939 (line in Coconut source)
                pass  #939 (line in Coconut source)
            else:  #939 (line in Coconut source)
                _coconut.match_must_be_total(order)  #939 (line in Coconut source)
        if _coconut.isinstance(order, LeftToRight):  #941 (line in Coconut source)
            return keys  #941 (line in Coconut source)
        if _coconut.isinstance(order, RightToLeft):  #942 (line in Coconut source)
            return keys[::-1]  #942 (line in Coconut source)


        raise _coconut.NotImplementedError  #939 (line in Coconut source)
else:  #939 (line in Coconut source)
    @_coconut_match_params('1 order, keys', {"order": 'RestartOrder', "keys": 'T.List[T.Any]', "return": 'T.List[T.Any]'})  #939 (line in Coconut source)
    def _ordered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #939 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #939 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #939 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #939 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #939 (line in Coconut source)
        if not _coconut_match_check_6:  #941 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #941 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)):  #941 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #941 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #941 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, LeftToRight):  #941 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is LeftToRight and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, LeftToRight, 'LeftToRight', 0)  #941 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_19  #941 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #941 (line in Coconut source)
                        if not _coconut_match_kwargs:  #941 (line in Coconut source)
                            _coconut_match_check_6 = True  #941 (line in Coconut source)
            if _coconut_match_check_6:  #941 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #941 (line in Coconut source)

                return keys  #941 (line in Coconut source)

        if not _coconut_match_check_6:  #942 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #942 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)):  #942 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #942 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #942 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, RightToLeft):  #942 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is RightToLeft and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, RightToLeft, 'RightToLeft', 0)  #942 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut_match_temp_22  #942 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #942 (line in Coconut source)
                        if not _coconut_match_kwargs:  #942 (line in Coconut source)
                            _coconut_match_check_6 = True  #942 (line in Coconut source)
            if _coconut_match_check_6:  #942 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #942 (line in Coconut source)

                return keys[::-1]  #942 (line in Coconut source)



        if _coconut_match_check_6 is False:  #939 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ordered', _coconut_match_args, _coconut_match_kwargs)  #939 (line in Coconut source)




def _child_of(state: _State, key: ChildKey) -> Child:  #945 (line in Coconut source)
    return T.cast(Just[Child], state.find(key)).x  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child_of)  #945 (line in Coconut source)


@_coconut_tco  #949 (line in Coconut source)
def _stop_key(state: _State, key: ChildKey) -> Process[_State]:  #949 (line in Coconut source)
    return _coconut_tail_call_of(_stop_child)(state, _child_of(state, key))  #950 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop_key)  #949 (line in Coconut source)


@do  #953 (line in Coconut source)
@_coconut_lazy_annotated  #954 (line in Coconut source)
async def _start_key(state: _State, key: ChildKey) -> Process[_State]:  #954 (line in Coconut source)
    spec = _child_of(state, key)[1]  #955 (line in Coconut source)
    if spec.childRestart == Temporary():  #956 (line in Coconut source)
        return pure(state.remove(key))  #957 (line in Coconut source)
    started = await _start_known(state, spec)  #958 (line in Coconut source)
    return pure(started.x[1]) if (isinstance)(started, Right) else (  #959 (line in Coconut source)
        die(ExitOther(f"child {key} couldn't be restarted: {show(started.x)}")))  #960 (line in Coconut source)



@_coconut_tco  #964 (line in Coconut source)
def _stop_and_start(state: _State, key: ChildKey) -> Process[_State]:  #964 (line in Coconut source)
    # (stopping a temporary child removes it, and then there's none to start)
    return _coconut_tail_call_of(_stop_key(state, key).__bind__)(  #966 (line in Coconut source)
        lambda stopped: _start_key(stopped, key) if (isinstance)(stopped.find(key), Just)  #967 (line in Coconut source)
        else pure(stopped))  #968 (line in Coconut source)


# Stopping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop_and_start)  #964 (line in Coconut source)


@do  #975 (line in Coconut source)
@_coconut_lazy_annotated  #976 (line in Coconut source)
async def _stop_child(state: _State, child: Child) -> Process[_State]:  #976 (line in Coconut source)
    ref, spec = child  #977 (line in Coconut source)
    pid = _running_pid(ref)  #978 (line in Coconut source)
    if not (isinstance)(pid, Just):  #979 (line in Coconut source)
        return pure(  #980 (line in Coconut source)
            state.put(spec.childKey, ChildStopped()) if isRestarting(ref) else state)  #981 (line in Coconut source)
    await _end_child(spec.childStop, pid.x)  #983 (line in Coconut source)
    return pure(state.forget(pid.x).ended(spec))  #984 (line in Coconut source)



if TYPE_CHECKING:  #987 (line in Coconut source)
    @_coconut_tco  #987 (line in Coconut source)
    def _end_child(policy: ChildStopPolicy, pid: ChildPid) -> Process[T.Any]:  #987 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #987 (line in Coconut source)
            if _coconut.isinstance(policy, StopTimeout) or _coconut.isinstance(policy, StopImmediately):  #987 (line in Coconut source)
                pass  #987 (line in Coconut source)
            else:  #987 (line in Coconut source)
                _coconut.match_must_be_total(policy)  #987 (line in Coconut source)
        if _coconut.isinstance(policy, StopTimeout):  #990 (line in Coconut source)
            delay = policy.delay  #990 (line in Coconut source)
            return _ended(pid, exit(pid, ExitShutdown()), delay).__bind__(  #992 (line in Coconut source)
                lambda found: pure(()) if (isinstance)(found, Just)  #993 (line in Coconut source)
                else _end_child(StopImmediately(), pid))  #994 (line in Coconut source)
        if _coconut.isinstance(policy, StopImmediately):  #996 (line in Coconut source)
            return _ended(  #996 (line in Coconut source)
                pid, kill(pid, "StoppedBySupervisor"), Infinity())  #997 (line in Coconut source)


        raise _coconut.NotImplementedError  #987 (line in Coconut source)
else:  #987 (line in Coconut source)
    @_coconut_tco  #987 (line in Coconut source)
    @_coconut_match_params('1 policy, pid', {"policy": 'ChildStopPolicy', "pid": 'ChildPid', "return": 'Process[T.Any]'})  #987 (line in Coconut source)
    def _end_child(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #987 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #987 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #987 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #987 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #987 (line in Coconut source)
        if not _coconut_match_check_7:  #989 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #989 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pid" in _coconut_match_kwargs)):  #989 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #989 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pid")  #989 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, StopTimeout):  #989 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is StopTimeout and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, StopTimeout, 'StopTimeout', 1)  #989 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_temp_25  #989 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #989 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_26[0]  #989 (line in Coconut source)
                        if not _coconut_match_kwargs:  #989 (line in Coconut source)
                            _coconut_match_check_7 = True  #989 (line in Coconut source)
            if _coconut_match_check_7:  #989 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #989 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #989 (line in Coconut source)

                return _coconut_tail_call_of(_ended(pid, exit(pid, ExitShutdown()), delay).__bind__)(  #992 (line in Coconut source)
                    lambda found: pure(()) if (isinstance)(found, Just)  #993 (line in Coconut source)
                    else _end_child(StopImmediately(), pid))  #994 (line in Coconut source)

        if not _coconut_match_check_7:  #996 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #996 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("pid" in _coconut_match_kwargs)):  #996 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #996 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pid")  #996 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, StopImmediately):  #996 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is StopImmediately and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, StopImmediately, 'StopImmediately', 0)  #996 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_temp_28  #996 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #996 (line in Coconut source)
                        if not _coconut_match_kwargs:  #996 (line in Coconut source)
                            _coconut_match_check_7 = True  #996 (line in Coconut source)
            if _coconut_match_check_7:  #996 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #996 (line in Coconut source)

                return _coconut_tail_call_of(_ended)(  #996 (line in Coconut source)
                    pid, kill(pid, "StoppedBySupervisor"), Infinity())  #997 (line in Coconut source)



        if _coconut_match_check_7 is False:  #987 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _end_child', _coconut_match_args, _coconut_match_kwargs)  #987 (line in Coconut source)




@_coconut_tco  #1001 (line in Coconut source)
def _on_shutdown(last: ExitState[_State], _: ExitReason) -> Process[Unit]:  #1001 (line in Coconut source)
    return _coconut_tail_call_of(_stop_all)(last.state.shutdown_mode, last.state)  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_shutdown)  #1001 (line in Coconut source)


if TYPE_CHECKING:  #1005 (line in Coconut source)
    @_coconut_tco  #1005 (line in Coconut source)
    def _stop_all(mode: ShutdownMode, state: _State) -> Process[Unit]:  #1005 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #1005 (line in Coconut source)
            if _coconut.isinstance(mode, SequentialShutdown) or _coconut.isinstance(mode, ParallelShutdown):  #1005 (line in Coconut source)
                pass  #1005 (line in Coconut source)
            else:  #1005 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #1005 (line in Coconut source)
        if _coconut.isinstance(mode, SequentialShutdown):  #1007 (line in Coconut source)
            order = mode.order  #1007 (line in Coconut source)
            return mapM_(  #1007 (line in Coconut source)
                _coconut_partial(_stop_child, state), _ordered(order, [*state.children,]))  #1008 (line in Coconut source)
        if _coconut.isinstance(mode, ParallelShutdown):  #1010 (line in Coconut source)
            return Process.resolve(  #1010 (line in Coconut source)
                mapM(lambda child: spawnLocal(_stop_child(state, child)), [*state.children,])  #1011 (line in Coconut source)
                ).__bind__(_coconut_lambda_partial(mapM_, lambda pid: _ended(pid, pure(()), Infinity())))  #1012 (line in Coconut source)


        raise _coconut.NotImplementedError  #1005 (line in Coconut source)
else:  #1005 (line in Coconut source)
    @_coconut_tco  #1005 (line in Coconut source)
    @_coconut_match_params('1 mode, state', {"mode": 'ShutdownMode', "state": '_State', "return": 'Process[Unit]'})  #1005 (line in Coconut source)
    def _stop_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1005 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1005 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1005 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1005 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1005 (line in Coconut source)
        if not _coconut_match_check_8:  #1007 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1007 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #1007 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #1007 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #1007 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SequentialShutdown):  #1007 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is SequentialShutdown and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, SequentialShutdown, 'SequentialShutdown', 1)  #1007 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_31  #1007 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #1007 (line in Coconut source)
                        _coconut_match_set_name_order = _coconut_match_temp_32[0]  #1007 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1007 (line in Coconut source)
                            _coconut_match_check_8 = True  #1007 (line in Coconut source)
            if _coconut_match_check_8:  #1007 (line in Coconut source)
                order = _coconut_match_set_name_order  #1007 (line in Coconut source)
                state = _coconut_match_set_name_state  #1007 (line in Coconut source)

                return _coconut_tail_call_of(mapM_)(_coconut_partial(  #1007 (line in Coconut source)
                    _stop_child, state), _ordered(order, [*state.children,]))  #1008 (line in Coconut source)

        if not _coconut_match_check_8:  #1010 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1010 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #1010 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #1010 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #1010 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ParallelShutdown):  #1010 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is ParallelShutdown and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, ParallelShutdown, 'ParallelShutdown', 0)  #1010 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #1010 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #1010 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1010 (line in Coconut source)
                            _coconut_match_check_8 = True  #1010 (line in Coconut source)
            if _coconut_match_check_8:  #1010 (line in Coconut source)
                state = _coconut_match_set_name_state  #1010 (line in Coconut source)

                return _coconut_tail_call_of(Process.resolve(  #1010 (line in Coconut source)
                    mapM(lambda child: spawnLocal(_stop_child(state, child)), [*state.children,])  #1011 (line in Coconut source)
                    ).__bind__)(_coconut_lambda_partial(mapM_, lambda pid: _ended(pid, pure(()), Infinity())))  #1012 (line in Coconut source)



        if _coconut_match_check_8 is False:  #1005 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stop_all', _coconut_match_args, _coconut_match_kwargs)  #1005 (line in Coconut source)




_priorities = [  #1015 (line in Coconut source)
    prioritiseCast_(_Ignore, lambda _: setPriority(100)),  #1016 (line in Coconut source)
    prioritiseInfo_(ProcessMonitorNotification, lambda _: setPriority(99)),  #1017 (line in Coconut source)
    prioritiseInfo_(_Delayed, lambda _: setPriority(80)),  #1018 (line in Coconut source)
    prioritiseCall_(_Find, lambda _: setPriority(10))]  #1019 (line in Coconut source)

_definition: ProcessDefinition[_State] = ProcessDefinition(  #1022 (line in Coconut source)
    apiHandlers=[  #1023 (line in Coconut source)
        handleCast(_Ignore, _on_ignore),  #1024 (line in Coconut source)
        handleCall(_Stop, _on_stop),  #1025 (line in Coconut source)
        handleCall(_Delete, _on_delete),  #1026 (line in Coconut source)
        handleCall(_Add, _on_add),  #1027 (line in Coconut source)
        handleCall(_Start, _on_start),  #1028 (line in Coconut source)
        handleCall(_Restart, _on_restart),  #1029 (line in Coconut source)
        handleCall(_Find, _on_find),  #1030 (line in Coconut source)
        handleCall(_List, _on_list),  #1031 (line in Coconut source)
        handleCall(_Stats, _on_stats)],  #1032 (line in Coconut source)
    infoHandlers=[  #1034 (line in Coconut source)
        handleInfo(ProcessMonitorNotification, _on_end),  #1035 (line in Coconut source)
        handleInfo(_Delayed, _on_delayed)],  #1036 (line in Coconut source)
    shutdownHandler=_on_shutdown,  #1038 (line in Coconut source)
    unhandledMessagePolicy=Drop())  #1039 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1022 (line in Coconut source)


__all__ = [  #1043 (line in Coconut source)
    "SupervisorPid",  #1044 (line in Coconut source)
    "ChildPid",  #1045 (line in Coconut source)
    "ChildKey",  #1046 (line in Coconut source)
    "StaticLabel",  #1047 (line in Coconut source)
    "MaxRestarts",  #1048 (line in Coconut source)
    "maxRestarts",  #1049 (line in Coconut source)
    "RestartLimit",  #1050 (line in Coconut source)
    "limit",  #1051 (line in Coconut source)
    "defaultLimits",  #1052 (line in Coconut source)
    "RestartOrder",  #1053 (line in Coconut source)
    "LeftToRight",  #1054 (line in Coconut source)
    "RightToLeft",  #1055 (line in Coconut source)
    "RestartMode",  #1056 (line in Coconut source)
    "RestartEach",  #1057 (line in Coconut source)
    "RestartInOrder",  #1058 (line in Coconut source)
    "RestartRevOrder",  #1059 (line in Coconut source)
    "ShutdownMode",  #1060 (line in Coconut source)
    "SequentialShutdown",  #1061 (line in Coconut source)
    "ParallelShutdown",  #1062 (line in Coconut source)
    "RestartStrategy",  #1063 (line in Coconut source)
    "RestartOne",  #1064 (line in Coconut source)
    "RestartAll",  #1065 (line in Coconut source)
    "RestartLeft",  #1066 (line in Coconut source)
    "RestartRight",  #1067 (line in Coconut source)
    "restartOne",  #1068 (line in Coconut source)
    "restartAll",  #1069 (line in Coconut source)
    "restartLeft",  #1070 (line in Coconut source)
    "restartRight",  #1071 (line in Coconut source)
    "getRestartIntensity",  #1072 (line in Coconut source)
    "ChildRef",  #1073 (line in Coconut source)
    "ChildRunning",  #1074 (line in Coconut source)
    "ChildRunningExtra",  #1075 (line in Coconut source)
    "ChildRestarting",  #1076 (line in Coconut source)
    "ChildStopped",  #1077 (line in Coconut source)
    "ChildStartIgnored",  #1078 (line in Coconut source)
    "isRunning",  #1079 (line in Coconut source)
    "isRestarting",  #1080 (line in Coconut source)
    "ChildType",  #1081 (line in Coconut source)
    "Worker",  #1082 (line in Coconut source)
    "Supervisor",  #1083 (line in Coconut source)
    "RestartPolicy",  #1084 (line in Coconut source)
    "Permanent",  #1085 (line in Coconut source)
    "Temporary",  #1086 (line in Coconut source)
    "Transient",  #1087 (line in Coconut source)
    "Intrinsic",  #1088 (line in Coconut source)
    "ChildStopPolicy",  #1089 (line in Coconut source)
    "StopTimeout",  #1090 (line in Coconut source)
    "StopImmediately",  #1091 (line in Coconut source)
    "RegisteredName",  #1092 (line in Coconut source)
    "LocalName",  #1093 (line in Coconut source)
    "CustomRegister",  #1094 (line in Coconut source)
    "ChildStart",  #1095 (line in Coconut source)
    "RunClosure",  #1096 (line in Coconut source)
    "CreateHandle",  #1097 (line in Coconut source)
    "ChildSpec",  #1098 (line in Coconut source)
    "Child",  #1099 (line in Coconut source)
    "toChildStart",  #1100 (line in Coconut source)
    "ChildInitFailure",  #1101 (line in Coconut source)
    "ChildInitIgnore",  #1102 (line in Coconut source)
    "StartFailure",  #1103 (line in Coconut source)
    "StartFailureDuplicateChild",  #1104 (line in Coconut source)
    "StartFailureAlreadyRunning",  #1105 (line in Coconut source)
    "StartFailureBadClosure",  #1106 (line in Coconut source)
    "StartFailureDied",  #1107 (line in Coconut source)
    "AddChildResult",  #1108 (line in Coconut source)
    "ChildAdded",  #1109 (line in Coconut source)
    "ChildFailedToStart",  #1110 (line in Coconut source)
    "StartChildResult",  #1111 (line in Coconut source)
    "ChildStartOk",  #1112 (line in Coconut source)
    "ChildStartFailed",  #1113 (line in Coconut source)
    "ChildStartUnknownId",  #1114 (line in Coconut source)
    "RestartChildResult",  #1115 (line in Coconut source)
    "ChildRestartOk",  #1116 (line in Coconut source)
    "ChildRestartFailed",  #1117 (line in Coconut source)
    "ChildRestartUnknownId",  #1118 (line in Coconut source)
    "DeleteChildResult",  #1119 (line in Coconut source)
    "ChildDeleted",  #1120 (line in Coconut source)
    "ChildNotFound",  #1121 (line in Coconut source)
    "ChildNotStopped",  #1122 (line in Coconut source)
    "StopChildResult",  #1123 (line in Coconut source)
    "StopChildOk",  #1124 (line in Coconut source)
    "StopChildUnknownId",  #1125 (line in Coconut source)
    "SupervisorStats",  #1126 (line in Coconut source)
    "start",  #1127 (line in Coconut source)
    "run",  #1128 (line in Coconut source)
    "statistics",  #1129 (line in Coconut source)
    "lookupChild",  #1130 (line in Coconut source)
    "listChildren",  #1131 (line in Coconut source)
    "addChild",  #1132 (line in Coconut source)
    "startChild",  #1133 (line in Coconut source)
    "startNewChild",  #1134 (line in Coconut source)
    "deleteChild",  #1135 (line in Coconut source)
    "stopChild",  #1136 (line in Coconut source)
    "restartChild",  #1137 (line in Coconut source)
    "shutdown",  #1138 (line in Coconut source)
    "shutdownAndWait"]  #1139 (line in Coconut source)
