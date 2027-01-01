#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad3e8020

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Concurrent/MVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.MVar: synchronized mutable variables that are either
empty or full.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
import threading as _threading  #7 (line in Coconut source)
from collections import deque as _deque  #8 (line in Coconut source)

from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.Control.Exception import mask  #13 (line in Coconut source)
from prelude.Control.Exception import mask_  #13 (line in Coconut source)
from prelude.Control.Exception import onException  #13 (line in Coconut source)
from prelude.Control.Exception import _calling  #13 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #13 (line in Coconut source)
from prelude.base.masking import _masked  #20 (line in Coconut source)
from prelude.base.masking import _wait_on  #20 (line in Coconut source)
from prelude.System.Mem.Weak import Weak  #21 (line in Coconut source)
from prelude.System.Mem.Weak import mkWeakPtr  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
class MVar(_coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data MVar a
    -- takeMVar blocks while the MVar is empty, and putMVar while it's full;
    --  if no thread is left that could end the wait, they raise
    --  BlockedIndefinitelyOnMVar. The threads that are waiting have their
    --  turns in the order in which they came, so that no other thread can
    --  keep an MVar to itself
    """  #32 (line in Coconut source)
    __slots__ = (  #33 (line in Coconut source)
        "_value", "_full", "_lock", "_takers", "_putters", "_readers", "__weakref__")  #34 (line in Coconut source)

    def __init__(self) -> None:  #37 (line in Coconut source)
        self._value: T.Any = None  # NOQA (MVar is mutable by design)  #38 (line in Coconut source)
        self._full = False  # NOQA (MVar is mutable by design)  #39 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (MVar is mutable by design)  #40 (line in Coconut source)
        # what each waiting thread is waiting on, in order; a reader's has a list for the value
        self._takers: _deque[_threading.Condition] = _deque()  # NOQA (MVar is mutable by design)  #42 (line in Coconut source)
        self._putters: _deque[_threading.Condition] = _deque()  # NOQA (MVar is mutable by design)  #43 (line in Coconut source)
        self._readers: _deque[(_coconut.typing.Tuple[_threading.Condition, T.List[_coconut_typevar_A_0]])] = _deque()  # NOQA (MVar is mutable by design)  #44 (line in Coconut source)


    def _wait_turn(self, queue: _deque[_threading.Condition], full: bool) -> None:  #46 (line in Coconut source)
        """Waits until this thread is the first in queue and the MVar is as full as it needs to be."""  #47 (line in Coconut source)
        me = _threading.Condition(self._lock)  #48 (line in Coconut source)
        queue.append(me)  # NOQA (MVar is mutable by design)  #49 (line in Coconut source)
        try:  #50 (line in Coconut source)
            _wait_on(  #51 (line in Coconut source)
                me,  #52 (line in Coconut source)
                lambda: self._full is full and queue[0] is me,  #53 (line in Coconut source)
                BlockedIndefinitelyOnMVar)  #54 (line in Coconut source)
        except BaseException:  #56 (line in Coconut source)
            # (this might have been the thread whose turn it was)
            queue.remove(me)  # NOQA (MVar is mutable by design)  #58 (line in Coconut source)
            _wake(queue)  #59 (line in Coconut source)
            raise  #60 (line in Coconut source)
        queue.popleft()  # NOQA (MVar is mutable by design)  #61 (line in Coconut source)


    def _take(self, block: bool=True) -> T.Any:  #63 (line in Coconut source)
        with self._lock:  #64 (line in Coconut source)
            if self._takers or not self._full:  #65 (line in Coconut source)
                if not block:  #66 (line in Coconut source)
                    return nothing  #67 (line in Coconut source)
                self._wait_turn(self._takers, full=True)  #68 (line in Coconut source)
            value = self._value  #69 (line in Coconut source)
            self._value = None  # NOQA (MVar is mutable by design)  #70 (line in Coconut source)
            self._full = False  # NOQA (MVar is mutable by design)  #71 (line in Coconut source)
            _wake(self._putters)  #72 (line in Coconut source)
            return Just(value) if not block else value  #73 (line in Coconut source)


    def _put(self, value: _coconut_typevar_A_0, block: bool=True) -> T.Any:  #75 (line in Coconut source)
        with self._lock:  #76 (line in Coconut source)
            if self._putters or self._full:  #77 (line in Coconut source)
                if not block:  #78 (line in Coconut source)
                    return False  #79 (line in Coconut source)
                self._wait_turn(self._putters, full=False)  #80 (line in Coconut source)
            self._value = value  # NOQA (MVar is mutable by design)  #81 (line in Coconut source)
            self._full = True  # NOQA (MVar is mutable by design)  #82 (line in Coconut source)
            # as in GHC, everyone who's reading gets the value before anyone can take it
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(cell.append(value) or cond.notify()) for [cond, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
            else:  #84 (line in Coconut source)
                @_coconut_tco  #84 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
                    if TYPE_CHECKING:  #84 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut.unmatched  #84 (line in Coconut source)
                        _coconut_match_set_name_cell = _coconut.unmatched  #84 (line in Coconut source)
                        cond = _coconut.unmatched  #86 (line in Coconut source)
                        cell = _coconut.unmatched  #86 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #84 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #84 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((cond, cell))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #84 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((cond, cell))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_0[0]  #84 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_0[1]  #84 (line in Coconut source)
                    if _coconut_match_kwargs:  #84 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((cond, cell))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
                    cond = _coconut_match_set_name_cond  #84 (line in Coconut source)
                    cell = _coconut_match_set_name_cell  #84 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #84 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((cond, cell))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
                    if TYPE_CHECKING:  #84 (line in Coconut source)
                        return cell.append(value) or cond.notify()  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        _coconut_tail_operand_0 = cell.append(value)  #86 (line in Coconut source)
                        if _coconut_tail_operand_0:  #86 (line in Coconut source)
                            return _coconut_tail_operand_0  #86 (line in Coconut source)
                        return _coconut_tail_call_of(cond.notify)()  #86 (line in Coconut source)


            (  #84 (line in Coconut source)
                (consume)(  #87 (line in Coconut source)
                (map)(((lambda _coconut_lambda_arg_0: ([(cell.append(value) or cond.notify()) for [cond, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #86 (line in Coconut source)
                self._readers)))  #85 (line in Coconut source)
            self._readers.clear()  # NOQA (MVar is mutable by design)  #89 (line in Coconut source)
            _wake(self._takers)  #90 (line in Coconut source)
            return True if not block else ()  #91 (line in Coconut source)


    def _read(self, block: bool=True) -> T.Any:  #93 (line in Coconut source)
        with self._lock:  #94 (line in Coconut source)
            if not block:  #95 (line in Coconut source)
                return Just(self._value) if self._full else nothing  #96 (line in Coconut source)
            if self._full:  #97 (line in Coconut source)
                return self._value  #98 (line in Coconut source)
            cell: T.List[_coconut_typevar_A_0] = []  #99 (line in Coconut source)
            reader = (_threading.Condition(self._lock), cell)  #100 (line in Coconut source)
            self._readers.append(reader)  # NOQA (MVar is mutable by design)  #101 (line in Coconut source)
            try:  #102 (line in Coconut source)
                _wait_on(reader[0], lambda: bool(cell), BlockedIndefinitelyOnMVar)  #103 (line in Coconut source)
            finally:  #104 (line in Coconut source)
                if not cell:  #105 (line in Coconut source)
                    self._readers.remove(reader)  # NOQA (MVar is mutable by design)  #106 (line in Coconut source)
            return cell[0]  #107 (line in Coconut source)


    def __repr__(self) -> str:  #109 (line in Coconut source)
        return "<MVar>"  #109 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

def _wake(queue: _deque[_threading.Condition]) -> None:  #112 (line in Coconut source)
    """Wakes the thread whose turn it is, if any."""  #113 (line in Coconut source)
    if queue:  #114 (line in Coconut source)
        queue[0].notify()  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wake)  #112 (line in Coconut source)


def _new_full(x: T.Any) -> MVar:  #118 (line in Coconut source)
    mvar = MVar()  #119 (line in Coconut source)
    mvar._put(x)  #120 (line in Coconut source)
    return mvar  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_full)  #118 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _take(mvar: MVar) -> T.Any:  #124 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: mvar._take())  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #124 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _put(mvar: MVar, x: T.Any) -> Unit:  #125 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: mvar._put(x))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #125 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _read(mvar: MVar) -> T.Any:  #126 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: mvar._read())  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #126 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _try_take(mvar: MVar) -> Maybe[T.Any]:  #127 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: mvar._take(block=False))  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_take)  #127 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _try_put(mvar: MVar, x: T.Any) -> bool:  #128 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: mvar._put(x, block=False))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_put)  #128 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _try_read(mvar: MVar) -> Maybe[T.Any]:  #129 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: mvar._read(block=False))  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_read)  #129 (line in Coconut source)


def _is_empty(mvar: MVar) -> bool:  #130 (line in Coconut source)
    return not mvar._full  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_empty)  #130 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def newMVar(x: _coconut_typevar_A_1) -> IO[MVar[_coconut_typevar_A_1]]:  #133 (line in Coconut source)
    """
    newMVar :: a -> IO (MVar a)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_new_full, x))  #137 (line in Coconut source)


#: newEmptyMVar :: IO (MVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMVar)  #133 (line in Coconut source)


newEmptyMVar: IO[MVar[T.Any]] = IO(MVar)  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def takeMVar(mvar: MVar[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #144 (line in Coconut source)
    """
    takeMVar :: MVar a -> IO a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_take, mvar))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeMVar)  #144 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def putMVar(mvar: MVar[_coconut_typevar_A_3], x: _coconut_typevar_A_3) -> IO[Unit]:  #151 (line in Coconut source)
    """
    putMVar :: MVar a -> a -> IO ()
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_put, mvar, x))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMVar)  #151 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def readMVar(mvar: MVar[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #158 (line in Coconut source)
    """
    readMVar :: MVar a -> IO a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_read, mvar))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMVar)  #158 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def tryTakeMVar(mvar: MVar[_coconut_typevar_A_5]) -> IO[Maybe[_coconut_typevar_A_5]]:  #165 (line in Coconut source)
    """
    tryTakeMVar :: MVar a -> IO (Maybe a)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_try_take, mvar))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeMVar)  #165 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def tryPutMVar(mvar: MVar[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> IO[bool]:  #172 (line in Coconut source)
    """
    tryPutMVar :: MVar a -> a -> IO Bool
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_try_put, mvar, x))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutMVar)  #172 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def tryReadMVar(mvar: MVar[_coconut_typevar_A_7]) -> IO[Maybe[_coconut_typevar_A_7]]:  #179 (line in Coconut source)
    """
    tryReadMVar :: MVar a -> IO (Maybe a)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_try_read, mvar))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadMVar)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def isEmptyMVar(mvar: MVar[T.Any]) -> IO[bool]:  #186 (line in Coconut source)
    """
    isEmptyMVar :: MVar a -> IO Bool
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_is_empty, mvar))  #190 (line in Coconut source)


# The rest are defined as in base: masked, so that an exception (even one
# thrown by another thread) can't leave the MVar empty.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyMVar)  #186 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def swapMVar(mvar: MVar[_coconut_typevar_A_8], new: _coconut_typevar_A_8) -> IO[_coconut_typevar_A_8]:  #197 (line in Coconut source)
    """
    swapMVar :: MVar a -> a -> IO a
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda old: (seqM)(putMVar(mvar, new), pure(old)))))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapMVar)  #197 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def withMVar(mvar: MVar[_coconut_typevar_A_9], func: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #204 (line in Coconut source)
    """
    withMVar :: MVar a -> (a -> IO b) -> IO b
    -- runs func on the MVar's value, putting the value back afterwards
    --  (even if func raises)
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #210 (line in Coconut source)
        ((bind)(takeMVar(mvar), (lambda value:  #211 (line in Coconut source)
            (bind)(  #213 (line in Coconut source)
            onException(restore(_calling(func, value)), putMVar(mvar, value)),  #212 (line in Coconut source)
            (lambda result: (seqM)(putMVar(mvar, value), pure(result))))))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMVar)  #204 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def withMVarMasked(mvar: MVar[_coconut_typevar_A_10], func: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #218 (line in Coconut source)
    """
    withMVarMasked :: MVar a -> (a -> IO b) -> IO b
    -- like withMVar, but func runs masked too
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(  #223 (line in Coconut source)
        (bind)  #224 (line in Coconut source)
        (  #223 (line in Coconut source)
        takeMVar(mvar), (lambda value:  #224 (line in Coconut source)
            (bind)(  #226 (line in Coconut source)
            onException(_calling(func, value), putMVar(mvar, value)),  #225 (line in Coconut source)
            (lambda result: (seqM)(putMVar(mvar, value), pure(result)))))))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMVarMasked)  #218 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def modifyMVar(mvar: MVar[_coconut_typevar_A_11], func: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_2])]]) -> IO[_coconut_typevar_B_2]:  #231 (line in Coconut source)
    """
    modifyMVar :: MVar a -> (a -> IO (a, b)) -> IO b
    -- exception-safe: restores the old value if func raises
    """  #235 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            restore = value = _coconut.typing.cast(_coconut.typing.Any, None)  #236 (line in Coconut source)
        else:  #236 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #236 (line in Coconut source)
            except _coconut.NameError: pass  #236 (line in Coconut source)
            try: value = _coconut_lambda_locals_0['value'] if 'value' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #236 (line in Coconut source)
            except _coconut.NameError: pass  #236 (line in Coconut source)
        @_coconut_tco  #236 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #236 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_set_name_new_value = _coconut.unmatched  #236 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #236 (line in Coconut source)
                new_value = _coconut.unmatched  #240 (line in Coconut source)
                result = _coconut.unmatched  #240 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #236 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((new_value, result))', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #236 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #236 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((new_value, result))', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)
            _coconut_match_set_name_new_value = _coconut_match_temp_1[0]  #236 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_1[1]  #236 (line in Coconut source)
            if _coconut_match_kwargs:  #236 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((new_value, result))', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)
            new_value = _coconut_match_set_name_new_value  #236 (line in Coconut source)
            result = _coconut_match_set_name_result  #236 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #236 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_value, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(putMVar(mvar, new_value), pure(result))  #240 (line in Coconut source)

        return _coconut_lambda_1  #236 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #236 (line in Coconut source)
        ((bind)(takeMVar(mvar), (lambda value:  #237 (line in Coconut source)
            (bind)(  #239 (line in Coconut source)
            onException(restore(_calling(func, value)), putMVar(mvar, value)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: value, )))))))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVar)  #231 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def modifyMVar_(mvar: MVar[_coconut_typevar_A_12], func: _coconut.typing.Callable[[_coconut_typevar_A_12], IO[_coconut_typevar_A_12]]) -> IO[Unit]:  #246 (line in Coconut source)
    """
    modifyMVar_ :: MVar a -> (a -> IO a) -> IO ()
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #250 (line in Coconut source)
        ((bind)(takeMVar(mvar), (lambda value:  #251 (line in Coconut source)
            (bind)(  #253 (line in Coconut source)
            onException(restore(_calling(func, value)), putMVar(mvar, value)),  #252 (line in Coconut source)
            _coconut_partial(putMVar, mvar))))))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVar_)  #246 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def modifyMVarMasked(mvar: MVar[_coconut_typevar_A_13], func: _coconut.typing.Callable[[_coconut_typevar_A_13], IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_3])]]) -> IO[_coconut_typevar_B_3]:  #258 (line in Coconut source)
    """
    modifyMVarMasked :: MVar a -> (a -> IO (a, b)) -> IO b
    -- like modifyMVar, but func runs masked too
    """  #262 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #263 (line in Coconut source)
        if TYPE_CHECKING:  #263 (line in Coconut source)
            value = _coconut.typing.cast(_coconut.typing.Any, None)  #263 (line in Coconut source)
        else:  #263 (line in Coconut source)
            try: value = _coconut_lambda_locals_1['value'] if 'value' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #263 (line in Coconut source)
            except _coconut.NameError: pass  #263 (line in Coconut source)
        @_coconut_tco  #263 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #263 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_set_name_new_value = _coconut.unmatched  #263 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #263 (line in Coconut source)
                new_value = _coconut.unmatched  #267 (line in Coconut source)
                result = _coconut.unmatched  #267 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((new_value, result))', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #263 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((new_value, result))', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
            _coconut_match_set_name_new_value = _coconut_match_temp_2[0]  #263 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_2[1]  #263 (line in Coconut source)
            if _coconut_match_kwargs:  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((new_value, result))', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
            new_value = _coconut_match_set_name_new_value  #263 (line in Coconut source)
            result = _coconut_match_set_name_result  #263 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #263 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_value, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(putMVar(mvar, new_value), pure(result))  #267 (line in Coconut source)

        return _coconut_lambda_2  #263 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(  #263 (line in Coconut source)
        (bind)  #264 (line in Coconut source)
        (  #263 (line in Coconut source)
        takeMVar(mvar), (lambda value:  #264 (line in Coconut source)
            (bind)(  #266 (line in Coconut source)
            onException(_calling(func, value), putMVar(mvar, value)), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: value, ))))))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVarMasked)  #258 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def modifyMVarMasked_(mvar: MVar[_coconut_typevar_A_14], func: _coconut.typing.Callable[[_coconut_typevar_A_14], IO[_coconut_typevar_A_14]]) -> IO[Unit]:  #273 (line in Coconut source)
    """
    modifyMVarMasked_ :: MVar a -> (a -> IO a) -> IO ()
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(  #277 (line in Coconut source)
        (bind)  #279 (line in Coconut source)
        (  #277 (line in Coconut source)
        takeMVar(mvar),  #278 (line in Coconut source)
            (lambda value:  #280 (line in Coconut source)
            (bind)(  #282 (line in Coconut source)
            onException(  #280 (line in Coconut source)
                _calling(func, value), putMVar(mvar, value)),  #281 (line in Coconut source)
            _coconut_partial(putMVar, mvar)))))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVarMasked_)  #273 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def mkWeakMVar(mvar: MVar[_coconut_typevar_A_15], finalizer: IO[T.Any]) -> IO[Weak[MVar[_coconut_typevar_A_15]]]:  #287 (line in Coconut source)
    """
    mkWeakMVar :: MVar a -> IO () -> IO (Weak (MVar a))
    -- a weak pointer to it, with a finalizer to run when nothing refers to
    --  it any more
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(mkWeakPtr)(mvar, Just(finalizer))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakMVar)  #287 (line in Coconut source)


def addMVarFinalizer(mvar: MVar[T.Any], finalizer: IO[T.Any]) -> IO[Unit]:  #296 (line in Coconut source)
    """
    addMVarFinalizer :: MVar a -> IO () -> IO ()
    -- runs finalizer when nothing refers to mvar any more
    """  #300 (line in Coconut source)
    return (fmap)(const(()), mkWeakMVar(mvar, finalizer))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMVarFinalizer)  #296 (line in Coconut source)


__all__ = [  #304 (line in Coconut source)
    "MVar",  #305 (line in Coconut source)
    "newMVar",  #306 (line in Coconut source)
    "newEmptyMVar",  #307 (line in Coconut source)
    "takeMVar",  #308 (line in Coconut source)
    "putMVar",  #309 (line in Coconut source)
    "readMVar",  #310 (line in Coconut source)
    "tryTakeMVar",  #311 (line in Coconut source)
    "tryPutMVar",  #312 (line in Coconut source)
    "modifyMVar",  #313 (line in Coconut source)
    "modifyMVar_",  #314 (line in Coconut source)
    "tryReadMVar",  #315 (line in Coconut source)
    "isEmptyMVar",  #316 (line in Coconut source)
    "swapMVar",  #317 (line in Coconut source)
    "withMVar",  #318 (line in Coconut source)
    "withMVarMasked",  #319 (line in Coconut source)
    "modifyMVarMasked",  #320 (line in Coconut source)
    "modifyMVarMasked_",  #321 (line in Coconut source)
    "mkWeakMVar",  #322 (line in Coconut source)
    "addMVarFinalizer"]  #323 (line in Coconut source)
