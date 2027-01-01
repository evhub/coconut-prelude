#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4da89583

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Control/Concurrent/Lock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Lock (the concurrent-extra package): locks that one thread
at a time can have. The threads that wait for one get it in the order that
they asked. Import it qualified:

    import prelude.Control.Concurrent.Lock as Lock

    lock = await Lock.new
    await Lock.with_(lock, putStrLn("one line at a time"))

(with_ is Haskell's with, as Python has a statement called that.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Control.Concurrent.MVar import isEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #18 (line in Coconut source)
from prelude.Control.Exception import bracket_  #28 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #28 (line in Coconut source)
from prelude.Control.Exception import mask  #28 (line in Coconut source)
from prelude.Control.Exception import onException  #28 (line in Coconut source)
from prelude.Control.Exception import throwIO  #28 (line in Coconut source)
from prelude.Data.Maybe import isJust  #29 (line in Coconut source)


class Lock(_coconut.NamedTuple("Lock", [("un", 'MVar[Unit]')])):  #32 (line in Coconut source)
    """
    data Lock -- an MVar that's empty while someone has the lock
    """  #35 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('un',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        un: MVar[Unit]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (un,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __repr__(self) -> str:  #36 (line in Coconut source)
        return "<Lock>"  #36 (line in Coconut source)


    #: new :: IO Lock

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('un',))  #36 (line in Coconut source)

new: IO[Lock] = fmap(Lock, newMVar(()))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: newAcquired :: IO Lock -- one that's taken already
newAcquired: IO[Lock] = fmap(Lock, newEmptyMVar)  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def acquire(lock: Lock) -> IO[Unit]:  #46 (line in Coconut source)
    """
    acquire :: Lock -> IO () -- waits until nobody has it, and takes it
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(takeMVar)(lock.un)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def tryAcquire(lock: Lock) -> IO[bool]:  #53 (line in Coconut source)
    """
    tryAcquire :: Lock -> IO Bool -- takes it if nobody has it, without waiting
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(tryTakeMVar(lock.un).__fmap__)(isJust)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAcquire)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _released(ok: bool, message: str) -> IO[Unit]:  #60 (line in Coconut source)
    if ok:  #61 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #61 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(ErrorCall(message))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_released)  #60 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def release(lock: Lock) -> IO[Unit]:  #64 (line in Coconut source)
    """
    release :: Lock -> IO () -- it's an error if nobody has it
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(tryPutMVar(lock.un, ()).__bind__)(_coconut_complex_partial(  #68 (line in Coconut source)
        _released, {1: "Control.Concurrent.Lock.release: Can't release unlocked Lock!"}, 2, ()))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(release)  #64 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def with_(lock: Lock, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #73 (line in Coconut source)
    """
    with :: Lock -> IO a -> IO a -- releases it also if there's an exception
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(acquire(lock), release(lock), action)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def _trying(acquiring: IO[bool], releasing: IO[Unit], action: IO[_coconut_typevar_A_1]) -> IO[Maybe[_coconut_typevar_A_1]]:  #80 (line in Coconut source)
    """The action's result, if it could be run with whatever acquiring gets."""  #81 (line in Coconut source)

    @do  #83 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "IO": lambda: not TYPE_CHECKING and IO, "_coconut_typevar_A_1": lambda: not TYPE_CHECKING and _coconut_typevar_A_1, "Maybe": lambda: not TYPE_CHECKING and Maybe})  #84 (line in Coconut source)
    async def tried(restore: _coconut.typing.Callable[[IO[_coconut_typevar_A_1]], IO[_coconut_typevar_A_1]]) -> IO[Maybe[_coconut_typevar_A_1]]:  #84 (line in Coconut source)
        if not await acquiring:  #85 (line in Coconut source)
            return IO.__pure__(nothing)  #86 (line in Coconut source)
        result = await onException(restore(action), releasing)  #87 (line in Coconut source)
        await releasing  #88 (line in Coconut source)
        return IO.__pure__(Just(result))  #89 (line in Coconut source)


    return _coconut_tail_call_of(mask)(tried)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #80 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def tryWith(lock: Lock, action: IO[_coconut_typevar_A_2]) -> IO[Maybe[_coconut_typevar_A_2]]:  #94 (line in Coconut source)
    """
    tryWith :: Lock -> IO a -> IO (Maybe a) -- Nothing, at once, if someone has it
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(tryAcquire(lock), release(lock), action)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWith)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def wait(lock: Lock) -> IO[Unit]:  #101 (line in Coconut source)
    """
    wait :: Lock -> IO () -- until nobody has it, without taking it
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(readMVar)(lock.un)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def locked(lock: Lock) -> IO[bool]:  #108 (line in Coconut source)
    """
    locked :: Lock -> IO Bool -- which might not be true any more once you know
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyMVar)(lock.un)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locked)  #108 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "Lock",  #116 (line in Coconut source)
    "new",  #117 (line in Coconut source)
    "newAcquired",  #118 (line in Coconut source)
    "acquire",  #119 (line in Coconut source)
    "tryAcquire",  #120 (line in Coconut source)
    "release",  #121 (line in Coconut source)
    "with_",  #122 (line in Coconut source)
    "tryWith",  #123 (line in Coconut source)
    "wait",  #124 (line in Coconut source)
    "locked"]  #125 (line in Coconut source)
