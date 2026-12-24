#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c2c832b

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/System/FSNotify/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FSNotify (the fsnotify package): being told when files change.

    @do
    async def report(manager: WatchManager) -> IO[Unit]:
        await watchTree(manager, "src", e => e.eventPath.endswith(".hs"), \\print)
        return threadDelay(60 * 10**6)

    unsafePerformIO(withManager(report))

A WatchManager keeps track of what's being watched until it's stopped, and
runs the actions, one at a time unless its WatchConfig says otherwise. On Linux
it's inotify that tells of changes; elsewhere, by default, this looks at the
directories twice a second.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import join  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.foldable import mapM_  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #24 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncWithUnmask  #24 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #24 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #25 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #25 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #25 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #25 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #26 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #26 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #26 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #26 (line in Coconut source)
from prelude.Control.Exception import bracket  #27 (line in Coconut source)
from prelude.Control.Exception import mask_  #27 (line in Coconut source)
from prelude.Control.Exception import onException  #27 (line in Coconut source)
from prelude.Control.Exception.Safe import handleAny  #28 (line in Coconut source)
from prelude.Control.Monad import forever  #29 (line in Coconut source)
from prelude.Control.Monad import void  #29 (line in Coconut source)
from prelude.System.FSNotify import Linux as _Linux  #30 (line in Coconut source)
from prelude.System.FSNotify import Polling as _Polling  #30 (line in Coconut source)
from prelude.System.FSNotify.Types import _Listen  #31 (line in Coconut source)
from prelude.System.FSNotify.Types import EventIsDirectory  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import Event  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import WatchMode  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import ThreadingMode  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import WatchConfig  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import act  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import EventChannel  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import ActionPredicate  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import Action  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import StopListening  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import IsFile  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import IsDirectory  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import Added  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import Modified  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import ModifiedAttributes  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import Removed  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import WatchedDirectoryRemoved  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import CloseWrite  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import Unknown  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import WatchModePoll  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import WatchModeOS  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import SingleThread  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import ThreadPerWatch  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.System.FSNotify.Types import ThreadPerEvent  # NOQA (re-exported)  #32 (line in Coconut source)

#: actions that are waiting to be run
if TYPE_CHECKING:  #60 (line in Coconut source)
    _Queue = _coconut.TypeAliasType("_Queue", 'Chan[(_coconut.typing.Tuple[Action, Event])]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _Queue = _coconut_type_alias('_Queue', 'Chan[(_coconut.typing.Tuple[Action, Event])]', _coconut.globals())  #60 (line in Coconut source)



class WatchManager(_coconut.typing.NamedTuple("WatchManager", [("config", 'WatchConfig'), ("listen", '_Listen'), ("shared", '_coconut.typing.Optional[(_coconut.typing.Tuple[_Queue, Async[T.Any]])]'), ("stops", 'MVar[T.List[StopListening]]')])):  #63 (line in Coconut source)
    """
    data WatchManager
    -- what's needed to watch directories. (It also holds how to watch one, the
    --  thread for every watch's actions, if there's just one, and what stops
    --  each of the watches)
    """  #69 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('config', 'listen', 'shared', 'stops')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        config: WatchConfig  #63 (line in Coconut source)
        listen: _Listen  #63 (line in Coconut source)
        shared: _coconut.typing.Optional[(_coconut.typing.Tuple[_Queue, Async[T.Any]])]  #63 (line in Coconut source)
        stops: MVar[T.List[StopListening]]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, listen, shared, stops,) = _coconut.data_field_getters(4)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __repr__(self) -> str:  #70 (line in Coconut source)
        return "<WatchManager>"  #70 (line in Coconut source)


#: defaultConfig :: WatchConfig
#: -- the operating system's way if there's one, or else looking twice a
#: --  second, and one thread for all of the actions; if one raises an
#: --  exception, prints it

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'listen', 'shared', 'stops'))  #70 (line in Coconut source)

defaultConfig: WatchConfig = WatchConfig(  #77 (line in Coconut source)
    WatchModeOS() if _Linux.available else WatchModePoll(500000))  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@do  #82 (line in Coconut source)
async def _worker() -> IO[(_coconut.typing.Tuple[_Queue, Async[T.Any]])]:  #83 (line in Coconut source)
    """A thread that runs actions one after the other."""  #84 (line in Coconut source)
    queue: _Queue = await newChan  #85 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            unmask = _coconut.typing.cast(_coconut.typing.Any, None)  #86 (line in Coconut source)
        else:  #86 (line in Coconut source)
            try: unmask = _coconut_lambda_locals_0['unmask'] if 'unmask' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #86 (line in Coconut source)
            except _coconut.NameError: pass  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(action(event)) for [action, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #87 (line in Coconut source)
        else:  #86 (line in Coconut source)
            @_coconut_tco  #86 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
                _coconut_match_check_0 = False  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_sentinel  #86 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_sentinel  #86 (line in Coconut source)
                    action = _coconut_sentinel  #86 (line in Coconut source)
                    event = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #86 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_0[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_0[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    action = _coconut_match_set_name_action  #86 (line in Coconut source)
                    event = _coconut_match_set_name_event  #86 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #86 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'readChan(queue).__bind__(def ((action, event)) => action(event))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
                if _coconut_match_check_0 is False:  #86 (line in Coconut source)
                    raise _coconut_FunctionMatchError('readChan(queue).__bind__(def ((action, event)) => action(event))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
                return _coconut_tail_call_of(action)(event)  #87 (line in Coconut source)

        return _coconut_lambda_0  #86 (line in Coconut source)
    thread = await asyncWithUnmask(lambda unmask: unmask(forever(  #86 (line in Coconut source)
        readChan(queue).__bind__(((lambda _coconut_lambda_arg_0: ([(action(event)) for [action, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #87 (line in Coconut source)
        (lambda: (lambda: unmask, ))))))))  #86 (line in Coconut source)
    return IO.__pure__((queue, thread))  #89 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_worker)  #82 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    def _listener(mode: WatchMode) -> _Listen:  #92 (line in Coconut source)
        """How a mode watches directories."""  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(mode, _coconut.unhandled_data_type(WatchModePoll, 1)[0] or WatchModePoll) or _coconut.isinstance(mode, _coconut.unhandled_data_type(WatchModeOS, 0)[0] or WatchModeOS):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #92 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, WatchModePoll, 'WatchModePoll', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, WatchModeOS, 'WatchModeOS', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, WatchModeOS, 'WatchModeOS', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut.isinstance(mode, WatchModePoll):  #95 (line in Coconut source)
            interval = _coconut.fields_of(WatchModePoll)(mode)[0]  #95 (line in Coconut source)
            return _coconut_partial(_Polling.listen, interval)  #95 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(WatchModeOS, _coconut.typing.cast(WatchModeOS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_0):  #96 (line in Coconut source)
            if _Linux.available:  #96 (line in Coconut source)
                return _Linux.listen  #96 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(WatchModeOS, _coconut.typing.cast(WatchModeOS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_1):  #97 (line in Coconut source)
            raise OSError(  #98 (line in Coconut source)
                "fsnotify: this operating system can't tell of changes; use WatchModePoll")  #99 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'WatchMode', "return": '_Listen'})  #92 (line in Coconut source)
    def _listener(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """How a mode watches directories."""  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, WatchModePoll):  #95 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, WatchModePoll, 'WatchModePoll', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_interval = _coconut_match_temp_2[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                interval = _coconut_match_set_name_interval  #95 (line in Coconut source)

                return _coconut_partial(_Polling.listen, interval)  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, WatchModeOS):  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, WatchModeOS, 'WatchModeOS', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                if _Linux.available:  #96 (line in Coconut source)

                    return _Linux.listen  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_1 = False  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, WatchModeOS):  #97 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, WatchModeOS, 'WatchModeOS', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)

                raise OSError(  #98 (line in Coconut source)
                    "fsnotify: this operating system can't tell of changes; use WatchModePoll")  #99 (line in Coconut source)



        if _coconut_match_check_1 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _listener:', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




@do  #103 (line in Coconut source)
async def startManagerConf(conf: WatchConfig) -> IO[WatchManager]:  #104 (line in Coconut source)
    """
    startManagerConf :: WatchConfig -> IO WatchManager
    -- a manager has to be stopped with stopManager, so withManagerConf is
    --  usually better
    """  #109 (line in Coconut source)
    listen = await IO(lambda: _listener(conf.confWatchMode))  #110 (line in Coconut source)
    stops: MVar[T.List[StopListening]] = await newMVar([])  #111 (line in Coconut source)
    shared = (await _worker()) if conf.confThreadingMode == SingleThread() else None  #112 (line in Coconut source)
    return IO.__pure__(WatchManager(conf, listen, shared, stops))  #113 (line in Coconut source)


#: startManager :: IO WatchManager

if not TYPE_CHECKING: _coconut_lazy_annotate_def(startManagerConf)  #103 (line in Coconut source)


startManager: IO[WatchManager] = startManagerConf(defaultConfig)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@do  #120 (line in Coconut source)
async def stopManager(manager: WatchManager) -> IO[Unit]:  #121 (line in Coconut source)
    """
    stopManager :: WatchManager -> IO ()
    -- stops all of its watches; actions for events that haven't been handled
    --  yet aren't run
    """  #126 (line in Coconut source)
    stops = await swapMVar(manager.stops, [])  #127 (line in Coconut source)
    await mapM_(ident, stops)  #128 (line in Coconut source)
    if manager.shared is None:  #129 (line in Coconut source)
        return pure(())  #130 (line in Coconut source)
    _, thread = manager.shared  #131 (line in Coconut source)
    return cancel(thread)  #132 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopManager)  #120 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def withManagerConf(conf: WatchConfig, body: _coconut.typing.Callable[[WatchManager], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #135 (line in Coconut source)
    """withManagerConf :: WatchConfig -> (WatchManager -> IO a) -> IO a"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startManagerConf(conf), stopManager, body)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManagerConf)  #135 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def withManager(body: _coconut.typing.Callable[[WatchManager], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #140 (line in Coconut source)
    """
    withManager :: (WatchManager -> IO a) -> IO a
    -- everything that's watched is until the end of the body
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(withManagerConf)(defaultConfig, body)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManager)  #140 (line in Coconut source)


@do  #148 (line in Coconut source)
async def _listen(  #149 (line in Coconut source)
    recursive: bool,  #150 (line in Coconut source)
    manager: WatchManager,  #151 (line in Coconut source)
    path: str,  #152 (line in Coconut source)
    wanted: ActionPredicate,  #153 (line in Coconut source)
    callback: Action  #154 (line in Coconut source)
    ) -> IO[StopListening]:  #155 (line in Coconut source)
    """Watches a directory; the result only stops it once, whoever does it."""  #156 (line in Coconut source)
    stop = await manager.listen(  #157 (line in Coconut source)
        recursive, path, lambda e: callback(e) if wanted(e) else pure(()))  #158 (line in Coconut source)
    once = await newMVar(stop)  #160 (line in Coconut source)
    stop_once: StopListening = join(swapMVar(once, pure(())))  #161 (line in Coconut source)
    await modifyMVar_(manager.stops, lambda stops: pure([stop_once, *stops]))  #162 (line in Coconut source)
    return IO.__pure__(stop_once.__bind__(lambda _: modifyMVar_(  #163 (line in Coconut source)
        manager.stops, lambda stops: pure([s for s in stops if s is not stop_once]))))  #164 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #148 (line in Coconut source)


def _queued(queue: _Queue, action: Action) -> Action:  #168 (line in Coconut source)
    return lambda event: writeChan(  #168 (line in Coconut source)
        queue, (action, event))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_queued)  #168 (line in Coconut source)


@do  #173 (line in Coconut source)
async def _run(  #174 (line in Coconut source)
    recursive: bool,  #175 (line in Coconut source)
    manager: WatchManager,  #176 (line in Coconut source)
    path: str,  #177 (line in Coconut source)
    wanted: ActionPredicate,  #178 (line in Coconut source)
    action: Action  #179 (line in Coconut source)
    ) -> IO[StopListening]:  #180 (line in Coconut source)
    """Watches a directory, running the action in the right thread."""  #181 (line in Coconut source)
    handled: Action = lambda event: handleAny(  #182 (line in Coconut source)
        manager.config.confOnHandlerException, action(event))  #183 (line in Coconut source)
    if manager.config.confThreadingMode == ThreadPerEvent():  #185 (line in Coconut source)
        return _listen(  #186 (line in Coconut source)
            recursive,  #187 (line in Coconut source)
            manager,  #188 (line in Coconut source)
            path,  #189 (line in Coconut source)
            wanted,  #190 (line in Coconut source)
            lambda event: void(asyncWithUnmask(lambda unmask: unmask(handled(event)))))  #191 (line in Coconut source)
    if manager.shared is not None:  #193 (line in Coconut source)
        shared_queue, _ = manager.shared  #194 (line in Coconut source)
        return _listen(recursive, manager, path, wanted, _queued(shared_queue, handled))  #195 (line in Coconut source)
    queue, thread = await _worker()  #196 (line in Coconut source)
    stop = await (  #197 (line in Coconut source)
        (onException)(  #199 (line in Coconut source)
        _listen(recursive, manager, path, wanted, _queued(queue, handled)),  #198 (line in Coconut source)
        cancel(thread)))  #199 (line in Coconut source)
    await modifyMVar_(manager.stops, lambda stops: pure([*stops, cancel(thread)]))  #201 (line in Coconut source)
    return IO.__pure__(stop.__bind__(lambda _: cancel(thread)))  #202 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #173 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def watchDirChan(  #205 (line in Coconut source)
    manager: WatchManager,  #206 (line in Coconut source)
    path: str,  #207 (line in Coconut source)
    wanted: ActionPredicate,  #208 (line in Coconut source)
    chan: Chan[Event]  #209 (line in Coconut source)
    ) -> IO[StopListening]:  #210 (line in Coconut source)
    """
    watchDirChan :: WatchManager -> FilePath -> ActionPredicate -> EventChannel -> IO StopListening
    -- like watchDir, but writes the events to a channel
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_listen(False, manager, path, wanted, _coconut_partial(writeChan, chan)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(watchDirChan)  #205 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def watchTreeChan(  #218 (line in Coconut source)
    manager: WatchManager,  #219 (line in Coconut source)
    path: str,  #220 (line in Coconut source)
    wanted: ActionPredicate,  #221 (line in Coconut source)
    chan: Chan[Event]  #222 (line in Coconut source)
    ) -> IO[StopListening]:  #223 (line in Coconut source)
    """
    watchTreeChan :: WatchManager -> FilePath -> ActionPredicate -> EventChannel -> IO StopListening
    -- like watchTree, but writes the events to a channel
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_listen(True, manager, path, wanted, _coconut_partial(writeChan, chan)))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(watchTreeChan)  #218 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def watchDir(  #231 (line in Coconut source)
    manager: WatchManager,  #232 (line in Coconut source)
    path: str,  #233 (line in Coconut source)
    wanted: ActionPredicate,  #234 (line in Coconut source)
    action: Action  #235 (line in Coconut source)
    ) -> IO[StopListening]:  #236 (line in Coconut source)
    """
    watchDir :: WatchManager -> FilePath -> ActionPredicate -> Action -> IO StopListening
    -- runs the action for each of the wanted events about what's right in a
    --  directory, until the manager stops, or the result is run
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_run(False, manager, path, wanted, action))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(watchDir)  #231 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def watchTree(  #245 (line in Coconut source)
    manager: WatchManager,  #246 (line in Coconut source)
    path: str,  #247 (line in Coconut source)
    wanted: ActionPredicate,  #248 (line in Coconut source)
    action: Action  #249 (line in Coconut source)
    ) -> IO[StopListening]:  #250 (line in Coconut source)
    """
    watchTree :: WatchManager -> FilePath -> ActionPredicate -> Action -> IO StopListening
    -- like watchDir, for everything in the directory at any depth
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_run(True, manager, path, wanted, action))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(watchTree)  #245 (line in Coconut source)


__all__ = [  #258 (line in Coconut source)
    "WatchManager",  #259 (line in Coconut source)
    "defaultConfig",  #260 (line in Coconut source)
    "startManagerConf",  #261 (line in Coconut source)
    "startManager",  #262 (line in Coconut source)
    "stopManager",  #263 (line in Coconut source)
    "withManagerConf",  #264 (line in Coconut source)
    "withManager",  #265 (line in Coconut source)
    "watchDirChan",  #266 (line in Coconut source)
    "watchTreeChan",  #267 (line in Coconut source)
    "watchDir",  #268 (line in Coconut source)
    "watchTree",  #269 (line in Coconut source)
    "EventIsDirectory",  #270 (line in Coconut source)
    "Event",  #271 (line in Coconut source)
    "WatchMode",  #272 (line in Coconut source)
    "ThreadingMode",  #273 (line in Coconut source)
    "WatchConfig",  #274 (line in Coconut source)
    "act",  #275 (line in Coconut source)
    "EventChannel",  #276 (line in Coconut source)
    "ActionPredicate",  #277 (line in Coconut source)
    "Action",  #278 (line in Coconut source)
    "StopListening",  #279 (line in Coconut source)
    "IsFile",  #280 (line in Coconut source)
    "IsDirectory",  #281 (line in Coconut source)
    "Added",  #282 (line in Coconut source)
    "Modified",  #283 (line in Coconut source)
    "ModifiedAttributes",  #284 (line in Coconut source)
    "Removed",  #285 (line in Coconut source)
    "WatchedDirectoryRemoved",  #286 (line in Coconut source)
    "CloseWrite",  #287 (line in Coconut source)
    "Unknown",  #288 (line in Coconut source)
    "WatchModePoll",  #289 (line in Coconut source)
    "WatchModeOS",  #290 (line in Coconut source)
    "SingleThread",  #291 (line in Coconut source)
    "ThreadPerWatch",  #292 (line in Coconut source)
    "ThreadPerEvent"]  #293 (line in Coconut source)
