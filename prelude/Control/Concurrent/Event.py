#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58c1a913

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Control/Concurrent/Event.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Event (the concurrent-extra package): things that threads
wait to happen, as with Python's threading.Event. Import it qualified:

    import prelude.Control.Concurrent.Event as Event

    ready = await Event.new
    await forkIO(prepare `seqM` Event.\\set(ready))
    await Event.wait(ready)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import Broadcast  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import broadcast  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import listen  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import listenTimeout  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import new as newBroadcast  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import newBroadcasting  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import signal as signalBroadcast  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import silence  #15 (line in Coconut source)
from prelude.Control.Concurrent.Broadcast import tryListen  #15 (line in Coconut source)
from prelude.Data.Maybe import isJust  #26 (line in Coconut source)


class Event(_coconut.NamedTuple("Event", [("evBroadcast", 'Broadcast[Unit]')])):  #29 (line in Coconut source)
    """
    data Event -- a Broadcast of nothing but the fact that it's happened
    """  #32 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('evBroadcast',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        evBroadcast: Broadcast[Unit]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (evBroadcast,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __repr__(self) -> str:  #33 (line in Coconut source)
        return "<Event>"  #33 (line in Coconut source)


    #: new :: IO Event -- one that's cleared

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('evBroadcast',))  #33 (line in Coconut source)

new: IO[Event] = fmap(Event, newBroadcast)  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

#: newSet :: IO Event
newSet: IO[Event] = fmap(Event, newBroadcasting(()))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def wait(event: Event) -> IO[Unit]:  #43 (line in Coconut source)
    """
    wait :: Event -> IO () -- until it's set
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(listen)(event.evBroadcast)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def waitTimeout(event: Event, micros: int) -> IO[bool]:  #50 (line in Coconut source)
    """
    waitTimeout :: Event -> Integer -> IO Bool -- False if it took too long
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(listenTimeout(event.evBroadcast, micros).__fmap__)(isJust)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitTimeout)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def isSet(event: Event) -> IO[bool]:  #57 (line in Coconut source)
    """
    isSet :: Event -> IO Bool
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(tryListen(event.evBroadcast).__fmap__)(isJust)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSet)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def set(event: Event) -> IO[Unit]:  #64 (line in Coconut source)
    """
    set :: Event -> IO () -- wakes everyone up that waits for it, now or later
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(broadcast)(event.evBroadcast, ())  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def signal(event: Event) -> IO[Unit]:  #71 (line in Coconut source)
    """
    signal :: Event -> IO () -- wakes up those that wait now, and clears it
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(signalBroadcast)(event.evBroadcast, ())  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signal)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def clear(event: Event) -> IO[Unit]:  #78 (line in Coconut source)
    """
    clear :: Event -> IO ()
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(silence)(event.evBroadcast)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clear)  #78 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "Event",  #86 (line in Coconut source)
    "new",  #87 (line in Coconut source)
    "newSet",  #88 (line in Coconut source)
    "wait",  #89 (line in Coconut source)
    "waitTimeout",  #90 (line in Coconut source)
    "isSet",  #91 (line in Coconut source)
    "set",  #92 (line in Coconut source)
    "signal",  #93 (line in Coconut source)
    "clear"]  #94 (line in Coconut source)
