#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x79be19de

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.masking import _masked  #13 (line in Coconut source)
from prelude.base.masking import _wait_on  #13 (line in Coconut source)
from prelude.System.Mem.Weak import Weak  #14 (line in Coconut source)
from prelude.System.Mem.Weak import mkWeakPtr  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
class MVar(_coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data MVar a
    -- takeMVar blocks while the MVar is empty, and putMVar while it's full;
    --  if no thread is left that could end the wait, they raise
    --  BlockedIndefinitelyOnMVar
    """  #23 (line in Coconut source)
    __slots__ = ("_value", "_full", "_cond", "__weakref__")  #24 (line in Coconut source)

    def __init__(self) -> None:  #26 (line in Coconut source)
        self._value: T.Any = None  # NOQA (MVar is mutable by design)  #27 (line in Coconut source)
        self._full = False  # NOQA (MVar is mutable by design)  #28 (line in Coconut source)
        self._cond = _threading.Condition()  # NOQA (MVar is mutable by design)  #29 (line in Coconut source)


    def _take(self, block: bool=True) -> T.Any:  #31 (line in Coconut source)
        with self._cond:  #32 (line in Coconut source)
            if not self._full and not block:  #33 (line in Coconut source)
                return nothing  #34 (line in Coconut source)
            _wait_on(self._cond, lambda: self._full, BlockedIndefinitelyOnMVar)  #35 (line in Coconut source)
            value = self._value  #36 (line in Coconut source)
            self._value = None  # NOQA (MVar is mutable by design)  #37 (line in Coconut source)
            self._full = False  # NOQA (MVar is mutable by design)  #38 (line in Coconut source)
            self._cond.notify_all()  #39 (line in Coconut source)
            return Just(value) if not block else value  #40 (line in Coconut source)


    def _put(self, value: _coconut_typevar_A_0, block: bool=True) -> T.Any:  #42 (line in Coconut source)
        with self._cond:  #43 (line in Coconut source)
            if self._full and not block:  #44 (line in Coconut source)
                return False  #45 (line in Coconut source)
            _wait_on(self._cond, lambda: not self._full, BlockedIndefinitelyOnMVar)  #46 (line in Coconut source)
            self._value = value  # NOQA (MVar is mutable by design)  #47 (line in Coconut source)
            self._full = True  # NOQA (MVar is mutable by design)  #48 (line in Coconut source)
            self._cond.notify_all()  #49 (line in Coconut source)
            return True if not block else ()  #50 (line in Coconut source)


    def _read(self, block: bool=True) -> T.Any:  #52 (line in Coconut source)
        with self._cond:  #53 (line in Coconut source)
            if not block:  #54 (line in Coconut source)
                return Just(self._value) if self._full else nothing  #55 (line in Coconut source)
            _wait_on(self._cond, lambda: self._full, BlockedIndefinitelyOnMVar)  #56 (line in Coconut source)
            return self._value  #57 (line in Coconut source)


    def __repr__(self) -> str:  #59 (line in Coconut source)
        return "<MVar>"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

def _new_full(x: T.Any) -> MVar:  #62 (line in Coconut source)
    mvar = MVar()  #63 (line in Coconut source)
    mvar._put(x)  #64 (line in Coconut source)
    return mvar  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_full)  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def newMVar(x: _coconut_typevar_A_1) -> IO[MVar[_coconut_typevar_A_1]]:  #68 (line in Coconut source)
    """
    newMVar :: a -> IO (MVar a)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _new_full(x))  #72 (line in Coconut source)


#: newEmptyMVar :: IO (MVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newMVar)  #68 (line in Coconut source)


newEmptyMVar: IO[MVar[T.Any]] = IO(MVar)  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def takeMVar(mvar: MVar[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #79 (line in Coconut source)
    """
    takeMVar :: MVar a -> IO a
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: mvar._take()))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeMVar)  #79 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def putMVar(mvar: MVar[_coconut_typevar_A_3], x: _coconut_typevar_A_3) -> IO[Unit]:  #86 (line in Coconut source)
    """
    putMVar :: MVar a -> a -> IO ()
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: mvar._put(x)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putMVar)  #86 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def readMVar(mvar: MVar[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #93 (line in Coconut source)
    """
    readMVar :: MVar a -> IO a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: mvar._read()))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMVar)  #93 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def tryTakeMVar(mvar: MVar[_coconut_typevar_A_5]) -> IO[Maybe[_coconut_typevar_A_5]]:  #100 (line in Coconut source)
    """
    tryTakeMVar :: MVar a -> IO (Maybe a)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: mvar._take(block=False)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeMVar)  #100 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def tryPutMVar(mvar: MVar[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> IO[bool]:  #107 (line in Coconut source)
    """
    tryPutMVar :: MVar a -> a -> IO Bool
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: mvar._put(x, block=False)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutMVar)  #107 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def tryReadMVar(mvar: MVar[_coconut_typevar_A_7]) -> IO[Maybe[_coconut_typevar_A_7]]:  #114 (line in Coconut source)
    """
    tryReadMVar :: MVar a -> IO (Maybe a)
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masked(lambda: mvar._read(block=False)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadMVar)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def isEmptyMVar(mvar: MVar[T.Any]) -> IO[bool]:  #121 (line in Coconut source)
    """
    isEmptyMVar :: MVar a -> IO Bool
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: not mvar._full)  #125 (line in Coconut source)


# The rest are defined as in base: masked, so that an exception (even one
# thrown by another thread) can't leave the MVar empty.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyMVar)  #121 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def swapMVar(mvar: MVar[_coconut_typevar_A_8], new: _coconut_typevar_A_8) -> IO[_coconut_typevar_A_8]:  #132 (line in Coconut source)
    """
    swapMVar :: MVar a -> a -> IO a
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda old: (seqM)(putMVar(mvar, new), pure(old)))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapMVar)  #132 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def withMVar(mvar: MVar[_coconut_typevar_A_9], func: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #139 (line in Coconut source)
    """
    withMVar :: MVar a -> (a -> IO b) -> IO b
    -- runs func on the MVar's value, putting the value back afterwards
    --  (even if func raises)
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(takeMVar(mvar), (lambda value: (bind)(onException(restore(func(value)), putMVar(mvar, value)), (lambda result: (seqM)(putMVar(mvar, value), pure(result))))))))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMVar)  #139 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def withMVarMasked(mvar: MVar[_coconut_typevar_A_10], func: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_B_1]]) -> IO[_coconut_typevar_B_1]:  #153 (line in Coconut source)
    """
    withMVarMasked :: MVar a -> (a -> IO b) -> IO b
    -- like withMVar, but func runs masked too
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda value: (bind)(onException(func(value), putMVar(mvar, value)), (lambda result: (seqM)(putMVar(mvar, value), pure(result)))))))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMVarMasked)  #153 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def modifyMVar(mvar: MVar[_coconut_typevar_A_11], func: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[(_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_B_2])]]) -> IO[_coconut_typevar_B_2]:  #166 (line in Coconut source)
    """
    modifyMVar :: MVar a -> (a -> IO (a, b)) -> IO b
    -- exception-safe: restores the old value if func raises
    """  #170 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            restore = value = _coconut.typing.cast(_coconut.typing.Any, None)  #171 (line in Coconut source)
        else:  #171 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
            try: value = _coconut_lambda_locals_0['value'] if 'value' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
        @_coconut_tco  #171 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #171 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
            _coconut_match_check_0 = False  #171 (line in Coconut source)
            _coconut_match_temp_0 = False  #171 (line in Coconut source)
            _coconut_match_set_name_new_value = _coconut_sentinel  #171 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                new_value = _coconut_sentinel  #171 (line in Coconut source)
                result = _coconut_sentinel  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #171 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #171 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #171 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #171 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #171 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #171 (line in Coconut source)
                    _coconut_match_set_name_new_value = _coconut_match_temp_1[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_1[1]  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                if _coconut_match_set_name_new_value is not _coconut_sentinel:  #171 (line in Coconut source)
                    new_value = _coconut_match_set_name_new_value  #171 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #171 (line in Coconut source)
                    result = _coconut_match_set_name_result  #171 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #171 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
            if _coconut_match_check_0 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))', _coconut_match_args)  #171 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(putMVar(mvar, new_value), pure(result))  #171 (line in Coconut source)

        return _coconut_lambda_0  #171 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(takeMVar(mvar), (lambda value: (bind)(onException(restore(func(value)), putMVar(mvar, value)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, lambda: value, )))))))))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVar)  #166 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def modifyMVar_(mvar: MVar[_coconut_typevar_A_12], func: _coconut.typing.Callable[[_coconut_typevar_A_12], IO[_coconut_typevar_A_12]]) -> IO[Unit]:  #179 (line in Coconut source)
    """
    modifyMVar_ :: MVar a -> (a -> IO a) -> IO ()
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(takeMVar(mvar), (lambda value: (bind)(onException(restore(func(value)), putMVar(mvar, value)), _coconut_partial(putMVar, mvar))))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVar_)  #179 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def modifyMVarMasked(mvar: MVar[_coconut_typevar_A_13], func: _coconut.typing.Callable[[_coconut_typevar_A_13], IO[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_3])]]) -> IO[_coconut_typevar_B_3]:  #191 (line in Coconut source)
    """
    modifyMVarMasked :: MVar a -> (a -> IO (a, b)) -> IO b
    -- like modifyMVar, but func runs masked too
    """  #195 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            value = _coconut.typing.cast(_coconut.typing.Any, None)  #196 (line in Coconut source)
        else:  #196 (line in Coconut source)
            try: value = _coconut_lambda_locals_1['value'] if 'value' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #196 (line in Coconut source)
            except _coconut.NameError: pass  #196 (line in Coconut source)
        @_coconut_tco  #196 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #196 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
            _coconut_match_check_1 = False  #196 (line in Coconut source)
            _coconut_match_temp_2 = False  #196 (line in Coconut source)
            _coconut_match_set_name_new_value = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                new_value = _coconut_sentinel  #196 (line in Coconut source)
                result = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #196 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #196 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #196 (line in Coconut source)
                    _coconut_match_set_name_new_value = _coconut_match_temp_3[0]  #196 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_3[1]  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                if _coconut_match_set_name_new_value is not _coconut_sentinel:  #196 (line in Coconut source)
                    new_value = _coconut_match_set_name_new_value  #196 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #196 (line in Coconut source)
                    result = _coconut_match_set_name_result  #196 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_2):  #196 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
            if _coconut_match_check_1 is False:  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('`bind` (def ((new_value, result)) => putMVar(mvar, new_value) `seqM` pure(result))', _coconut_match_args)  #196 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(putMVar(mvar, new_value), pure(result))  #196 (line in Coconut source)

        return _coconut_lambda_1  #196 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda value: (bind)(onException(func(value), putMVar(mvar, value)), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: value, ))))))))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVarMasked)  #191 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def modifyMVarMasked_(mvar: MVar[_coconut_typevar_A_14], func: _coconut.typing.Callable[[_coconut_typevar_A_14], IO[_coconut_typevar_A_14]]) -> IO[Unit]:  #204 (line in Coconut source)
    """
    modifyMVarMasked_ :: MVar a -> (a -> IO a) -> IO ()
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(mask_)((bind)(takeMVar(mvar), (lambda value: (bind)(onException(func(value), putMVar(mvar, value)), _coconut_partial(putMVar, mvar)))))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyMVarMasked_)  #204 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def mkWeakMVar(mvar: MVar[_coconut_typevar_A_15], finalizer: IO[T.Any]) -> IO[Weak[MVar[_coconut_typevar_A_15]]]:  #211 (line in Coconut source)
    """
    mkWeakMVar :: MVar a -> IO () -> IO (Weak (MVar a))
    -- a weak pointer to it, with a finalizer to run when nothing refers to
    --  it any more
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(mkWeakPtr)(mvar, Just(finalizer))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeakMVar)  #211 (line in Coconut source)


def addMVarFinalizer(mvar: MVar[T.Any], finalizer: IO[T.Any]) -> IO[Unit]:  #220 (line in Coconut source)
    """
    addMVarFinalizer :: MVar a -> IO () -> IO ()
    -- runs finalizer when nothing refers to mvar any more
    """  #224 (line in Coconut source)
    return (fmap)(const(()), mkWeakMVar(mvar, finalizer))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMVarFinalizer)  #220 (line in Coconut source)


__all__ = ["MVar", "newMVar", "newEmptyMVar", "takeMVar", "putMVar", "readMVar", "tryTakeMVar", "tryPutMVar", "modifyMVar", "modifyMVar_", "tryReadMVar", "isEmptyMVar", "swapMVar", "withMVar", "withMVarMasked", "modifyMVarMasked", "modifyMVarMasked_", "mkWeakMVar", "addMVarFinalizer"]  #228 (line in Coconut source)
