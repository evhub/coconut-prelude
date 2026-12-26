#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x281c2828

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/GHC/Conc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
GHC.Conc: finding out about threads (and the rest of STM and
Control.Concurrent that GHC defines here).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import os as _os  #7 (line in Coconut source)
import threading as _threading  #8 (line in Coconut source)

from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.masking import _waits  #12 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import forkOn  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import getNumCapabilities  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import killThread  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import threadCapability  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import threadWaitRead  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import threadWaitWrite  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import throwTo  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent import yield_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVar  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  # NOQA (re-exported)  #29 (line in Coconut source)


class _coconut_union_BlockReason(_coconut.union_base):  #32 (line in Coconut source)
    """
    data BlockReason = BlockedOnMVar | BlockedOnSTM | ...
    -- BlockedOnMVar includes waiting for a thread to finish
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BlockedOnMVar], _coconut.typing.Type[BlockedOnSTM]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BlockReason]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('BlockedOnMVar', 'BlockedOnSTM')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BlockReason = _coconut.class_named(_coconut_py_str('BlockReason'))(_coconut_union_BlockReason)  #32 (line in Coconut source)
class BlockedOnMVar(_coconut_union_BlockReason, _coconut.collections.namedtuple("BlockedOnMVar", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class BlockedOnSTM(_coconut_union_BlockReason, _coconut.collections.namedtuple("BlockedOnSTM", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)



if TYPE_CHECKING:  #32 (line in Coconut source)
    BlockReason = BlockedOnMVar | BlockedOnSTM  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_BlockReason.__union_variants__ = (BlockedOnMVar, BlockedOnSTM)  #32 (line in Coconut source)
    _coconut_union_BlockReason.__union__ = _coconut_union_BlockReason  #32 (line in Coconut source)
    BlockReason = _coconut_union_BlockReason  #32 (line in Coconut source)

class _coconut_union_ThreadStatus(_coconut.union_base):  #41 (line in Coconut source)
    """
    data ThreadStatus = ThreadRunning | ThreadFinished | ThreadBlocked BlockReason
    -- a thread that's blocked in Python code outside the prelude, as on a
    --  lock, counts as running
    """  #46 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ThreadRunning], _coconut.typing.Type[ThreadFinished], _coconut.typing.Type[ThreadBlocked]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ThreadStatus]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('ThreadRunning', 'ThreadFinished', 'ThreadBlocked')  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ThreadStatus = _coconut.class_named(_coconut_py_str('ThreadStatus'))(_coconut_union_ThreadStatus)  #41 (line in Coconut source)
class ThreadRunning(_coconut_union_ThreadStatus, _coconut.collections.namedtuple("ThreadRunning", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class ThreadFinished(_coconut_union_ThreadStatus, _coconut.collections.namedtuple("ThreadFinished", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class ThreadBlocked(_coconut_union_ThreadStatus, _coconut.NamedTuple("ThreadBlocked", [("reason", 'BlockReason')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('reason',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        reason: BlockReason  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #49 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    ThreadStatus = ThreadRunning | ThreadFinished | ThreadBlocked  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_ThreadStatus.__union_variants__ = (ThreadRunning, ThreadFinished, ThreadBlocked)  #41 (line in Coconut source)
    _coconut_union_ThreadStatus.__union__ = _coconut_union_ThreadStatus  #41 (line in Coconut source)
    ThreadStatus = _coconut_union_ThreadStatus  #41 (line in Coconut source)

def _status(thread: _threading.Thread) -> ThreadStatus:  #52 (line in Coconut source)
    wait = _waits.get(thread.ident) if thread.ident is not None else None  #53 (line in Coconut source)
    return (  #54 (line in Coconut source)
        ThreadFinished() if getattr(thread, "_finished", False) or not thread.is_alive()  #55 (line in Coconut source)
        else ThreadRunning() if wait is None  #56 (line in Coconut source)
        else ThreadBlocked(  #57 (line in Coconut source)
            BlockedOnMVar()  #58 (line in Coconut source)
            if wait.blocked is BlockedIndefinitelyOnMVar  #59 (line in Coconut source)
            else BlockedOnSTM()))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_status)  #52 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def threadStatus(tid: ThreadId) -> IO[ThreadStatus]:  #65 (line in Coconut source)
    """
    threadStatus :: ThreadId -> IO ThreadStatus
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _status(tid.thread))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadStatus)  #65 (line in Coconut source)


def _label(thread: _threading.Thread, name: str) -> Unit:  #72 (line in Coconut source)
    thread.name = name  # NOQA (labelling the thread is the point)  #73 (line in Coconut source)
    return ()  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def labelThread(tid: ThreadId, name: str) -> IO[Unit]:  #77 (line in Coconut source)
    """
    labelThread :: ThreadId -> String -> IO ()
    -- names the Python thread, which shows up in tracebacks and debuggers
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _label(tid.thread, name))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelThread)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def threadLabel(tid: ThreadId) -> IO[Maybe[str]]:  #85 (line in Coconut source)
    """
    threadLabel :: ThreadId -> IO (Maybe String)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(tid.thread.name) if tid.thread.name else nothing)  #89 (line in Coconut source)


#: listThreads :: IO [ThreadId]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(threadLabel)  #85 (line in Coconut source)


listThreads: IO[T.List[ThreadId]] = IO(  #93 (line in Coconut source)
    lambda: (list)((map)(ThreadId, _threading.enumerate())))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: getNumProcessors :: IO Int
getNumProcessors: IO[int] = IO(lambda: _os.cpu_count() or 1)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "BlockReason",  #102 (line in Coconut source)
    "BlockedOnMVar",  #103 (line in Coconut source)
    "BlockedOnSTM",  #104 (line in Coconut source)
    "ThreadStatus",  #105 (line in Coconut source)
    "ThreadRunning",  #106 (line in Coconut source)
    "ThreadFinished",  #107 (line in Coconut source)
    "ThreadBlocked",  #108 (line in Coconut source)
    "threadStatus",  #109 (line in Coconut source)
    "labelThread",  #110 (line in Coconut source)
    "threadLabel",  #111 (line in Coconut source)
    "listThreads",  #112 (line in Coconut source)
    "getNumProcessors",  #113 (line in Coconut source)
    "ThreadId",  #114 (line in Coconut source)
    "forkIO",  #115 (line in Coconut source)
    "forkIOWithUnmask",  #116 (line in Coconut source)
    "forkOn",  #117 (line in Coconut source)
    "getNumCapabilities",  #118 (line in Coconut source)
    "killThread",  #119 (line in Coconut source)
    "myThreadId",  #120 (line in Coconut source)
    "threadCapability",  #121 (line in Coconut source)
    "threadDelay",  #122 (line in Coconut source)
    "threadWaitRead",  #123 (line in Coconut source)
    "threadWaitWrite",  #124 (line in Coconut source)
    "throwTo",  #125 (line in Coconut source)
    "yield_",  #126 (line in Coconut source)
    "STM",  #127 (line in Coconut source)
    "TVar",  #128 (line in Coconut source)
    "atomically",  #129 (line in Coconut source)
    "retry",  #130 (line in Coconut source)
    "orElse",  #131 (line in Coconut source)
    "newTVar",  #132 (line in Coconut source)
    "readTVar",  #133 (line in Coconut source)
    "writeTVar"]  #134 (line in Coconut source)
