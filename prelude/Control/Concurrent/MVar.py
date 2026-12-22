#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x60911da2

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Control/Concurrent/MVar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.MVar: synchronized mutable variables that are either
empty or full.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import threading as _threading  #7 (line in Coconut source)

from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.Control.Exception import mask  #12 (line in Coconut source)
from prelude.Control.Exception import mask_  #12 (line in Coconut source)
from prelude.Control.Exception import onException  #12 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #12 (line in Coconut source)
from prelude.Control.Exception import _wait_on  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
class MVar(_coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    data MVar a
    -- takeMVar blocks while the MVar is empty, and putMVar while it's full;
    --  if no thread is left that could end the wait, they raise
    --  BlockedIndefinitelyOnMVar
    """  #21 (line in Coconut source)
    __slots__ = ("_value", "_full", "_cond", "__weakref__")  #22 (line in Coconut source)

    def __init__(self) -> None:  #24 (line in Coconut source)
        self._value: T.Any = None  # NOQA (MVar is mutable by design)  #25 (line in Coconut source)
        self._full = False  # NOQA (MVar is mutable by design)  #26 (line in Coconut source)
        self._cond = _threading.Condition()  # NOQA (MVar is mutable by design)  #27 (line in Coconut source)


    def _take(self, block: bool=True) -> T.Any:  #29 (line in Coconut source)
        with self._cond:  #30 (line in Coconut source)
            if not self._full and not block:  #31 (line in Coconut source)
                return nothing  #32 (line in Coconut source)
            _wait_on(self._cond, lambda: self._full, BlockedIndefinitelyOnMVar)  #33 (line in Coconut source)
            value = self._value  #34 (line in Coconut source)
            self._value = None  # NOQA (MVar is mutable by design)  #35 (line in Coconut source)
            self._full = False  # NOQA (MVar is mutable by design)  #36 (line in Coconut source)
            self._cond.notify_all()  #37 (line in Coconut source)
            return Just(value) if not block else value  #38 (line in Coconut source)


    def _put(self, value: _coconut_typevar_A_0, block: bool=True) -> T.Any:  #40 (line in Coconut source)
        with self._cond:  #41 (line in Coconut source)
            if self._full and not block:  #42 (line in Coconut source)
                return False  #43 (line in Coconut source)
            _wait_on(self._cond, lambda: not self._full, BlockedIndefinitelyOnMVar)  #44 (line in Coconut source)
            self._value = value  # NOQA (MVar is mutable by design)  #45 (line in Coconut source)
            self._full = True  # NOQA (MVar is mutable by design)  #46 (line in Coconut source)
            self._cond.notify_all()  #47 (line in Coconut source)
            return True if not block else ()  #48 (line in Coconut source)


    def _read(self, block: bool=True) -> T.Any:  #50 (line in Coconut source)
        with self._cond:  #51 (line in Coconut source)
            if not block:  #52 (line in Coconut source)
                return Just(self._value) if self._full else nothing  #53 (line in Coconut source)
            _wait_on(self._cond, lambda: self._full, BlockedIndefinitelyOnMVar)  #54 (line in Coconut source)
            return self._value  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return "<MVar>"  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)

def _new_full(x: T.Any) -> MVar:  #60 (line in Coconut source)
    mvar = MVar()  #61 (line in Coconut source)
    mvar._put(x)  #62 (line in Coconut source)
    return mvar  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_full)  #60 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def newMVar(x: _coconut_typevar_A_1) -> IO[MVar[_coconut_typevar_A_1]]:  #66 (line in Coconut source)
    """
    newMVar :: a -> IO (MVar a)
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _new_full(x))  #70 (line in Coconut source)


#: newEmptyMVar :: IO (MVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMVar)  #66 (line in Coconut source)


newEmptyMVar: IO[MVar[T.Any]] = IO(MVar)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def takeMVar(mvar: MVar[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #77 (line in Coconut source)
    """
    takeMVar :: MVar a -> IO a
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mvar._take())  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeMVar)  #77 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def putMVar(mvar: MVar[_coconut_typevar_A_3], x: _coconut_typevar_A_3) -> IO[Unit]:  #84 (line in Coconut source)
    """
    putMVar :: MVar a -> a -> IO ()
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mvar._put(x))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMVar)  #84 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def readMVar(mvar: MVar[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #91 (line in Coconut source)
    """
    readMVar :: MVar a -> IO a
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mvar._read())  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMVar)  #91 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def tryTakeMVar(mvar: MVar[_coconut_typevar_A_5]) -> IO[Maybe[_coconut_typevar_A_5]]:  #98 (line in Coconut source)
    """
    tryTakeMVar :: MVar a -> IO (Maybe a)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mvar._take(block=False))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeMVar)  #98 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def tryPutMVar(mvar: MVar[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> IO[bool]:  #105 (line in Coconut source)
    """
    tryPutMVar :: MVar a -> a -> IO Bool
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mvar._put(x, block=False))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutMVar)  #105 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def tryReadMVar(mvar: MVar[_coconut_typevar_A_7]) -> IO[Maybe[_coconut_typevar_A_7]]:  #112 (line in Coconut source)
    """
    tryReadMVar :: MVar a -> IO (Maybe a)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: mvar._read(block=False))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadMVar)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def isEmptyMVar(mvar: MVar[T.Any]) -> IO[bool]:  #119 (line in Coconut source)
    """
    isEmptyMVar :: MVar a -> IO Bool
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not mvar._full)  #123 (line in Coconut source)


# The rest are defined as in base: masked, so that an exception (even one
# thrown by another thread) can't leave the MVar empty.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyMVar)  #119 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def swapMVar(mvar: MVar[_coconut_typevar_A_8], new: _coconut_typevar_A_8) -> IO[_coconut_typevar_A_8]:  #130 (line in Coconut source)
    """
    swapMVar :: MVar a -> a -> IO a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda old: (seqM)(putMVar(mvar, new), pure(old)))))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapMVar)  #130 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def withMVar(mvar: MVar[_coconut_typevar_A_9], func: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #137 (line in Coconut source)
    """
    withMVar :: MVar a -> (a -> IO b) -> IO b
    -- runs func on the MVar's value, putting the value back afterwards
    --  (even if func raises)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(takeMVar(mvar), (lambda value: (bind)(onException(restore(func(value)), putMVar(mvar, value)), (lambda result: (seqM)(putMVar(mvar, value), pure(result))))))))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMVar)  #137 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def withMVarMasked(mvar: MVar[_coconut_typevar_A_10], func: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #151 (line in Coconut source)
    """
    withMVarMasked :: MVar a -> (a -> IO b) -> IO b
    -- like withMVar, but func runs masked too
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda value: (bind)(onException(func(value), putMVar(mvar, value)), (lambda result: (seqM)(putMVar(mvar, value), pure(result)))))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMVarMasked)  #151 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def modifyMVar(mvar: MVar[_coconut_typevar_A_11], func: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_2])]]) -> IO[_coconut_typevar_B_2]:  #164 (line in Coconut source)
    """
    modifyMVar :: MVar a -> (a -> IO (a, b)) -> IO b
    -- exception-safe: restores the old value if func raises
    """  #168 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            restore = value = _coconut.typing.cast(_coconut.typing.Any, None)  #169 (line in Coconut source)
        else:  #169 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #169 (line in Coconut source)
            except _coconut.NameError: pass  #169 (line in Coconut source)
            try: value = _coconut_lambda_locals_0['value'] if 'value' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #169 (line in Coconut source)
            except _coconut.NameError: pass  #169 (line in Coconut source)
        @_coconut_tco  #169 (line in Coconut source)
        @_coconut_mark_as_match  #169 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
            _coconut_match_check_0 = False  #169 (line in Coconut source)
            _coconut_match_temp_0 = False  #169 (line in Coconut source)
            _coconut_match_set_name_new_value = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                new_value = _coconut_sentinel  #169 (line in Coconut source)
                result = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #169 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #169 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #169 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #169 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #169 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #169 (line in Coconut source)
                    _coconut_match_set_name_new_value = _coconut_match_temp_1[0]  #169 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_1[1]  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_0 = True  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)
                if _coconut_match_set_name_new_value is not _coconut_sentinel:  #169 (line in Coconut source)
                    new_value = _coconut_match_set_name_new_value  #169 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #169 (line in Coconut source)
                    result = _coconut_match_set_name_result  #169 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #169 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)
            if _coconut_match_check_0 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))', _coconut_match_args)  #169 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(putMVar(mvar, new_value), pure(result))  #169 (line in Coconut source)

        return _coconut_lambda_0  #169 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(takeMVar(mvar), (lambda value: (bind)(onException(restore(func(value)), putMVar(mvar, value)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: value, )))))))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVar)  #164 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def modifyMVar_(mvar: MVar[_coconut_typevar_A_12], func: _coconut.typing.Callable[[_coconut_typevar_A_12], IO[_coconut_typevar_A_12]]) -> IO[Unit]:  #177 (line in Coconut source)
    """
    modifyMVar_ :: MVar a -> (a -> IO a) -> IO ()
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(takeMVar(mvar), (lambda value: (bind)(onException(restore(func(value)), putMVar(mvar, value)), _coconut_partial(putMVar, mvar))))))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVar_)  #177 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def modifyMVarMasked(mvar: MVar[_coconut_typevar_A_13], func: _coconut.typing.Callable[[_coconut_typevar_A_13], IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_3])]]) -> IO[_coconut_typevar_B_3]:  #189 (line in Coconut source)
    """
    modifyMVarMasked :: MVar a -> (a -> IO (a, b)) -> IO b
    -- like modifyMVar, but func runs masked too
    """  #193 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            value = _coconut.typing.cast(_coconut.typing.Any, None)  #194 (line in Coconut source)
        else:  #194 (line in Coconut source)
            try: value = _coconut_lambda_locals_1['value'] if 'value' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #194 (line in Coconut source)
            except _coconut.NameError: pass  #194 (line in Coconut source)
        @_coconut_tco  #194 (line in Coconut source)
        @_coconut_mark_as_match  #194 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
            _coconut_match_check_1 = False  #194 (line in Coconut source)
            _coconut_match_temp_2 = False  #194 (line in Coconut source)
            _coconut_match_set_name_new_value = _coconut_sentinel  #194 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                new_value = _coconut_sentinel  #194 (line in Coconut source)
                result = _coconut_sentinel  #194 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #194 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #194 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #194 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #194 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #194 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #194 (line in Coconut source)
                    _coconut_match_set_name_new_value = _coconut_match_temp_3[0]  #194 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_3[1]  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                if _coconut_match_set_name_new_value is not _coconut_sentinel:  #194 (line in Coconut source)
                    new_value = _coconut_match_set_name_new_value  #194 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #194 (line in Coconut source)
                    result = _coconut_match_set_name_result  #194 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_2):  #194 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
            if _coconut_match_check_1 is False:  #194 (line in Coconut source)
                raise _coconut_FunctionMatchError('`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))', _coconut_match_args)  #194 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(putMVar(mvar, new_value), pure(result))  #194 (line in Coconut source)

        return _coconut_lambda_1  #194 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda value: (bind)(onException(func(value), putMVar(mvar, value)), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: value, ))))))))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVarMasked)  #189 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def modifyMVarMasked_(mvar: MVar[_coconut_typevar_A_14], func: _coconut.typing.Callable[[_coconut_typevar_A_14], IO[_coconut_typevar_A_14]]) -> IO[Unit]:  #202 (line in Coconut source)
    """
    modifyMVarMasked_ :: MVar a -> (a -> IO a) -> IO ()
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda value: (bind)(onException(func(value), putMVar(mvar, value)), _coconut_partial(putMVar, mvar)))))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVarMasked_)  #202 (line in Coconut source)


__all__ = ["MVar", "newMVar", "newEmptyMVar", "takeMVar", "putMVar", "readMVar", "tryTakeMVar", "tryPutMVar", "modifyMVar", "modifyMVar_", "tryReadMVar", "isEmptyMVar", "swapMVar", "withMVar", "withMVarMasked", "modifyMVarMasked", "modifyMVarMasked_"]  #209 (line in Coconut source)
