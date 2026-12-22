#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa55d68a

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Control/Exception/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception: throwing and catching exceptions in IO.

Haskell picks which exceptions a handler catches from the handler's type;
here, the handler's first parameter's annotation (if any) does the same,
e.g. catch(action, def (e: ZeroDivisionError) => ...) only catches
ZeroDivisionErrors, and unannotated handlers catch any Exception.

Asynchronous exceptions work as in GHC: throwTo (and killThread in
Control.Concurrent) raises an exception in another thread, and mask defers
the exceptions thrown to a thread until it unmasks (or calls the restore
function mask gives it), so bracket, finally_, and bracketOnError always
release what they acquire. Python delivers an asynchronous exception
between bytecodes, so a thread blocked in a single long call (a
time.sleep, a lock) receives it when that call returns. AsyncExceptions
are BaseExceptions, like SystemExit, so a handler that catches any
Exception doesn't catch them.

As in GHC, a thread that can never be woken gets an exception instead of
hanging: when every thread is waiting for an MVar, a transaction's TVars,
or another thread to finish (and so none can wake any of the others), the
waits raise BlockedIndefinitelyOnMVar or BlockedIndefinitelyOnSTM.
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)
import ctypes as _ctypes  #26 (line in Coconut source)
import inspect as _inspect  #27 (line in Coconut source)
import signal as _signal  #28 (line in Coconut source)
import sys as _sys  #29 (line in Coconut source)
import threading as _threading  #30 (line in Coconut source)
import weakref as _weakref  #31 (line in Coconut source)

from prelude.base.instances import defines  #33 (line in Coconut source)
from prelude.base.instances import method  #33 (line in Coconut source)
from prelude.util import unalias  #34 (line in Coconut source)
from prelude.base.types import Either  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import Maybe  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import Unit  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import ErrorCall  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import NonTermination  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import FixIOException  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import Left  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import Right  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import Just  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.types import nothing  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.base.classes import fmap  #37 (line in Coconut source)
from prelude.base.classes import bind  #37 (line in Coconut source)
from prelude.base.classes import seqM  #37 (line in Coconut source)
from prelude.base.classes import pure  #37 (line in Coconut source)
from prelude.Data.Either import fromExpected  #38 (line in Coconut source)


SomeException = Exception  #41 (line in Coconut source)
IOException = OSError  #42 (line in Coconut source)
ArithException = ArithmeticError  #43 (line in Coconut source)
Overflow = OverflowError  #44 (line in Coconut source)
DivideByZero = ZeroDivisionError  #45 (line in Coconut source)
ArrayException = IndexError  #46 (line in Coconut source)
AssertionFailed = AssertionError  #47 (line in Coconut source)
StackOverflow = RecursionError  #48 (line in Coconut source)
HeapOverflow = MemoryError  #49 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #50 (line in Coconut source)

#: -- a match statement or a pattern-matching function that no case matched
PatternMatchFail = MatchError  #53 (line in Coconut source)
#: -- a class method that has no definition
NoMethodError = NotImplementedError  #55 (line in Coconut source)
#: -- a constructor called without all of its fields
RecConError = TypeError  #57 (line in Coconut source)
#: -- a field that the constructor doesn't have
RecSelError = AttributeError  #59 (line in Coconut source)
TypeError = RecConError  #60 (line in Coconut source)


class Underflow(ArithmeticError):  #63 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #67 (line in Coconut source)
    def __str__(self) -> str:  #68 (line in Coconut source)
        return "arithmetic underflow"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #71 (line in Coconut source)
    """An ArithException: loss of precision."""  #72 (line in Coconut source)
    def __str__(self) -> str:  #73 (line in Coconut source)
        return "loss of precision"  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

class Denormal(ArithmeticError):  #76 (line in Coconut source)
    """An ArithException: a denormalized number."""  #77 (line in Coconut source)
    def __str__(self) -> str:  #78 (line in Coconut source)
        return "denormal"  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #81 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #82 (line in Coconut source)
    def __str__(self) -> str:  #83 (line in Coconut source)
        return "Ratio has zero denominator"  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

class NestedAtomically(Exception):  #86 (line in Coconut source)
    """The exception raised by running atomically inside a transaction (as with unsafePerformIO)."""  #87 (line in Coconut source)
    def __str__(self) -> str:  #88 (line in Coconut source)
        return "Control.Concurrent.STM.atomically was nested"  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

class BlockedIndefinitelyOnMVar(Exception):  #91 (line in Coconut source)
    """The exception raised by waiting for an MVar that no thread can fill or empty any more."""  #92 (line in Coconut source)
    def __str__(self) -> str:  #93 (line in Coconut source)
        return "thread blocked indefinitely in an MVar operation"  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

class BlockedIndefinitelyOnSTM(Exception):  #96 (line in Coconut source)
    """The exception raised by retrying a transaction when no thread can change its TVars any more."""  #97 (line in Coconut source)
    def __str__(self) -> str:  #98 (line in Coconut source)
        return "thread blocked indefinitely in an STM transaction"  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

class Deadlock(Exception):  #101 (line in Coconut source)
    """An exception for deadlocks (GHC's runtime, and this one, raise BlockedIndefinitelyOnMVar or -STM)."""  #102 (line in Coconut source)
    def __str__(self) -> str:  #103 (line in Coconut source)
        return "<<deadlock>>"  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class SomeAsyncException(BaseException):  #106 (line in Coconut source)
    """
    data SomeAsyncException = forall e. Exception e => SomeAsyncException e
    -- the superclass of the exceptions that are thrown to other threads
    """  #110 (line in Coconut source)


class AsyncException(SomeAsyncException):  #113 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #118 (line in Coconut source)


class ThreadKilled(AsyncException):  #121 (line in Coconut source)
    """The exception killThread throws to a thread."""  #122 (line in Coconut source)
    def __str__(self) -> str:  #123 (line in Coconut source)
        return "thread killed"  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #126 (line in Coconut source)

def toException(exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #126 (line in Coconut source)
    """
    toException :: Exception e => e -> SomeException
    -- the identity, since SomeException is a superclass here
    """  #130 (line in Coconut source)
    return exc  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toException)  #126 (line in Coconut source)


asyncExceptionToException = toException  #134 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", bound='BaseException', infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def fromException(exc_type: T.Type[_coconut_typevar_E_1], exc: BaseException) -> Maybe[_coconut_typevar_E_1]:  #137 (line in Coconut source)
    """
    fromException :: Exception e => SomeException -> Maybe e
    -- Just(exc) if it's an exc_type (like cast(tp, x), this takes the type
    --  that Haskell would infer)
    """  #142 (line in Coconut source)
    if (isinstance)(exc, exc_type):  #143 (line in Coconut source)
        return _coconut_tail_call_of(Just)(exc)  #143 (line in Coconut source)
    return nothing  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromException)  #137 (line in Coconut source)


asyncExceptionFromException = fromException  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #149 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #153 (line in Coconut source)
    if (defines)(exc, "__displayException__"):  # type: ignore  #154 (line in Coconut source)
        return _coconut_tail_call_of(method(exc, "__displayException__"))()  # type: ignore  #154 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #149 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #157 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #158 (line in Coconut source)
    try:  #159 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #160 (line in Coconut source)
        hints = T.get_type_hints(handler)  #161 (line in Coconut source)
    except Exception:  #162 (line in Coconut source)
        return Exception  #163 (line in Coconut source)
    if not params or params[0] not in hints:  #164 (line in Coconut source)
        return Exception  #165 (line in Coconut source)
    ann = unalias(hints[params[0]])  #166 (line in Coconut source)
    args = T.get_args(ann)  #167 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #157 (line in Coconut source)


def throw(exc: BaseException) -> T.Any:  #171 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #174 (line in Coconut source)
    raise exc  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def throwIO(exc: BaseException) -> IO[T.Any]:  #178 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #178 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #185 (line in Coconut source)
    @_coconut.typing.overload  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def evaluate(x: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #185 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
    @_coconut.typing.overload  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def evaluate(x: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #185 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def evaluate(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_mark_as_match  #190 (line in Coconut source)
    def evaluate(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #185 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #185 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #185 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #185 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_0:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                x = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                if (callable)(_coconut_match_temp_0):  #193 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #193 (line in Coconut source)
                    x = _coconut_match_set_name_x  #193 (line in Coconut source)

            if _coconut_match_check_0:  #193 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(x)  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                x = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_match_check_0:  #194 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #194 (line in Coconut source)
                    x = _coconut_match_set_name_x  #194 (line in Coconut source)

            if _coconut_match_check_0:  #194 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: x)  #194 (line in Coconut source)



        if _coconut_match_check_0 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluate[A]:', _coconut_match_args)  #185 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #197 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #203 (line in Coconut source)
    try:  #204 (line in Coconut source)
        return Expected(unIO(action))  #205 (line in Coconut source)
    except BaseException as err:  #206 (line in Coconut source)
        return _coconut_tail_call_of(Expected)(error=err)  # type: ignore  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #197 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def catch(action: IO[_coconut_typevar_A_1], handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_0]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #210 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(action).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #210 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #219 (line in Coconut source)
if TYPE_CHECKING:  #219 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #219 (line in Coconut source)
        __match_args__ = ('handler',)  #219 (line in Coconut source)
        def __new__(cls, handler: '_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]'):  #219 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #219 (line in Coconut source)
        @_coconut.property  #219 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #219 (line in Coconut source)
        __slots__ = ()  #219 (line in Coconut source)
class Handler(_coconut_data_fields_Handler[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #219 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #224 (line in Coconut source)


    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('handler',)  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #219 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #227 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def catches(action: IO[_coconut_typevar_A_3], handlers: _coconut.typing.Iterable[Handler[_coconut_typevar_B_1]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #227 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #231 (line in Coconut source)
    hs = tuple(handlers)  #232 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(action).handle(BaseException, lambda e: _first_handler(hs, e)).unwrap())  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #227 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> T.Any:  #236 (line in Coconut source)
    handler = next((h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), None)  #237 (line in Coconut source)
    if handler is None:  #238 (line in Coconut source)
        raise exc  #239 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(handler(exc))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #236 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", bound='BaseException', infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def mapException(func: _coconut.typing.Callable[[_coconut_typevar_E_2], BaseException], thunk: _coconut.typing.Callable[[], _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #243 (line in Coconut source)
    """
    mapException :: (Exception e1, Exception e2) => (e1 -> e2) -> a -> a
    -- the value of thunk() (Haskell's a is lazy), with func applied to any
    --  exception that it raises of the type func's parameter is annotated with
    """  #248 (line in Coconut source)
    result = safe_call(thunk)  #249 (line in Coconut source)
    if (isinstance)(result.error, _handled_type(func)):  #250 (line in Coconut source)
        raise func(T.cast(_coconut_typevar_E_2, result.error)) from result.error  #251 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapException)  #243 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #255 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #255 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_2]], action: IO[_coconut_typevar_A_5]) -> IO[_coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #255 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, handler)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #262 (line in Coconut source)
    result = _attempt(action)  #263 (line in Coconut source)
    if result:  #264 (line in Coconut source)
        return result.result  #265 (line in Coconut source)
    _coconut_match_to_0 = pred(result.error)  #266 (line in Coconut source)
    _coconut_match_check_1 = False  #266 (line in Coconut source)
    _coconut_match_set_name_b = _coconut_sentinel  #266 (line in Coconut source)
    if TYPE_CHECKING:  #266 (line in Coconut source)
        b = _coconut_sentinel  #266 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #266 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  #266 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #266 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_2[0]  #266 (line in Coconut source)
            _coconut_match_check_1 = True  #266 (line in Coconut source)
    if _coconut_match_check_1:  #266 (line in Coconut source)
        if _coconut_match_set_name_b is not _coconut_sentinel:  #266 (line in Coconut source)
            b = _coconut_match_set_name_b  #266 (line in Coconut source)
    if _coconut_match_check_1:  #266 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(b))  #267 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #262 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #271 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_3]], action: IO[_coconut_typevar_A_6], handler: _coconut.typing.Callable[[_coconut_typevar_B_3], IO[_coconut_typevar_A_6]]) -> IO[_coconut_typevar_A_6]:  #271 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(pred, action, handler))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #271 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #280 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_4]], handler: _coconut.typing.Callable[[_coconut_typevar_B_4], IO[_coconut_typevar_A_7]], action: IO[_coconut_typevar_A_7]) -> IO[_coconut_typevar_A_7]:  #280 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, action, handler)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #280 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def try_(action: IO[_coconut_typevar_A_8], exc_type: T.Any=Exception) -> IO[Either[T.Any, _coconut_typevar_A_8]]:  #287 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (fromExpected)(_attempt(action).expect_error(exc_type)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #287 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_5]], action: IO[_coconut_typevar_A_9]) -> IO[Either[_coconut_typevar_B_5, _coconut_typevar_A_9]]:  #297 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #297 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #304 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def bracket(acquire: IO[_coconut_typevar_A_10], release: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_C_0]]) -> IO[_coconut_typevar_C_0]:  #304 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(acquire, (lambda resource: (bind)(onException(restore(use(resource)), release(resource)), (lambda result: (seqM)(release(resource), pure(result))))))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #304 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def bracket_(before: IO[T.Any], after: IO[T.Any], action: IO[_coconut_typevar_C_1]) -> IO[_coconut_typevar_C_1]:  #319 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #319 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def bracketOnError(acquire: IO[_coconut_typevar_A_11], release: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[_coconut_typevar_C_2]]) -> IO[_coconut_typevar_C_2]:  #326 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(acquire, (lambda resource: onException(restore(use(resource)), release(resource)))))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #326 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def finally_(action: IO[_coconut_typevar_A_12], finalizer: IO[T.Any]) -> IO[_coconut_typevar_A_12]:  #334 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(onException(restore(action), finalizer), (lambda result: (seqM)(finalizer, pure(result)))))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #334 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def onException(action: IO[_coconut_typevar_A_13], handler: IO[T.Any]) -> IO[_coconut_typevar_A_13]:  #341 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #345 (line in Coconut source)

    def run() -> T.Any:  #347 (line in Coconut source)
        try:  #348 (line in Coconut source)
            return unIO(action)  #349 (line in Coconut source)
        except BaseException:  #350 (line in Coconut source)
            unIO(handler)  #351 (line in Coconut source)
            raise  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #347 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #354 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #341 (line in Coconut source)


class _coconut_union_MaskingState(_coconut.union_base):  #360 (line in Coconut source)
    """
    data MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible
    """  #363 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unmasked], _coconut.typing.Type[MaskedInterruptible], _coconut.typing.Type[MaskedUninterruptible]], ...]]'  #360 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaskingState]]'  #360 (line in Coconut source)
    else:  #360 (line in Coconut source)
        _coconut_union_variants = ('Unmasked', 'MaskedInterruptible', 'MaskedUninterruptible')  #360 (line in Coconut source)
_coconut.class_named(_coconut_py_str('MaskingState'))(_coconut_union_MaskingState)  #360 (line in Coconut source)
class Unmasked(_coconut_union_MaskingState, _coconut.collections.namedtuple("Unmasked", ()), _coconut.union_variant):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ()  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)

class MaskedInterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedInterruptible", ()), _coconut.union_variant):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ()  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

class MaskedUninterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedUninterruptible", ()), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ()  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)



if TYPE_CHECKING:  #360 (line in Coconut source)
    MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    _coconut_union_MaskingState.__union_variants__ = (Unmasked, MaskedInterruptible, MaskedUninterruptible)  #360 (line in Coconut source)
    _coconut_union_MaskingState.__union__ = _coconut_union_MaskingState  #360 (line in Coconut source)
    MaskingState = _coconut_union_MaskingState  #360 (line in Coconut source)

_mask_lock = _threading.Lock()  #369 (line in Coconut source)
#: each thread's masking state, by thread ident (absent means Unmasked)
_mask_states: T.Dict[int, MaskingState] = {}  #371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #371 (line in Coconut source)
#: the exceptions thrown to each masked thread, waiting for it to unmask
_pending: T.Dict[int, T.List[BaseException]] = {}  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)
#: the forked threads that have finished their action, which throwTo leaves alone
_finished: _weakref.WeakSet[_threading.Thread] = _weakref.WeakSet()  #375 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #375 (line in Coconut source)


def _swap_mask(state: MaskingState) -> MaskingState:  #378 (line in Coconut source)
    """Sets this thread's masking state and returns the old one; unmasking raises the first exception thrown to the thread while it was masked."""  #379 (line in Coconut source)
    me = _threading.get_ident()  #380 (line in Coconut source)
    with _mask_lock:  #381 (line in Coconut source)
        old = _mask_states.get(me, Unmasked())  #382 (line in Coconut source)
        _mask_states[me] = state  # NOQA (per-thread masking state)  #383 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(state, Unmasked) else []  # NOQA (per-thread masking state)  #384 (line in Coconut source)
    if thrown:  #385 (line in Coconut source)
        raise thrown[0]  #386 (line in Coconut source)
    return old  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap_mask)  #378 (line in Coconut source)


def _with_mask(state: MaskingState, action: T.Any) -> T.Any:  #390 (line in Coconut source)
    old = _swap_mask(state)  #391 (line in Coconut source)
    try:  #392 (line in Coconut source)
        return unIO(action)  #393 (line in Coconut source)
    finally:  #394 (line in Coconut source)
        _swap_mask(old)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mask)  #390 (line in Coconut source)


if TYPE_CHECKING:  #398 (line in Coconut source)
    def _stronger(old: MaskingState, state: MaskingState) -> MaskingState:  #398 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #398 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    @_coconut_mark_as_match  #398 (line in Coconut source)
    def _stronger(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #398 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #398 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #398 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #398 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #398 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #398 (line in Coconut source)
        if not _coconut_match_check_2:  #401 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], MaskedUninterruptible)):  #401 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #401 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #401 (line in Coconut source)
                if TYPE_CHECKING:  #401 (line in Coconut source)
                    old = _coconut_sentinel  #401 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[0]  #401 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #401 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, MaskedUninterruptible):  #401 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, MaskedUninterruptible, 'MaskedUninterruptible', 0)  #401 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #401 (line in Coconut source)
                            if not _coconut_match_kwargs:  #401 (line in Coconut source)
                                _coconut_match_check_2 = True  #401 (line in Coconut source)
                if _coconut_match_check_2:  #401 (line in Coconut source)
                    if _coconut_match_set_name_old is not _coconut_sentinel:  #401 (line in Coconut source)
                        old = _coconut_match_set_name_old  #401 (line in Coconut source)

            if _coconut_match_check_2:  #401 (line in Coconut source)

                    return old  #401 (line in Coconut source)

        if not _coconut_match_check_2:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                state = _coconut_sentinel  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #402 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_5  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_2 = True  #402 (line in Coconut source)
            if _coconut_match_check_2:  #402 (line in Coconut source)
                if _coconut_match_set_name_state is not _coconut_sentinel:  #402 (line in Coconut source)
                    state = _coconut_match_set_name_state  #402 (line in Coconut source)

            if _coconut_match_check_2:  #402 (line in Coconut source)

                    return state  #402 (line in Coconut source)



        if _coconut_match_check_2 is False:  #398 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stronger:', _coconut_match_args)  #398 (line in Coconut source)




@_coconut_tco  #405 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #405 (line in Coconut source)
    def run() -> T.Any:  #406 (line in Coconut source)
        old = _swap_mask(_stronger(_mask_states.get(_threading.get_ident(), Unmasked()), state))  #407 (line in Coconut source)
        try:  #408 (line in Coconut source)
            return unIO(body(lambda action: IO(lambda: _with_mask(old, action))))  #409 (line in Coconut source)
        finally:  #410 (line in Coconut source)
            _swap_mask(old)  #411 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #406 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #405 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_14]]) -> IO[_coconut_typevar_A_14]:  #416 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(_masking)(MaskedInterruptible(), body)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #416 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def mask_(action: IO[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #425 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: action)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #425 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #432 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_16]]) -> IO[_coconut_typevar_A_16]:  #432 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- like mask, but even waiting for an MVar can't be interrupted
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_masking)(MaskedUninterruptible(), body)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #432 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def uninterruptibleMask_(action: IO[_coconut_typevar_A_17]) -> IO[_coconut_typevar_A_17]:  #440 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: action)  #444 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #440 (line in Coconut source)


getMaskingState: IO[MaskingState] = IO(lambda: _mask_states.get(_threading.get_ident(), Unmasked()))  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)


def _interruptible_point() -> None:  #451 (line in Coconut source)
    """Raises the first exception thrown to this thread if it's masked interruptibly (an unmasked thread gets them at once anyway)."""  #452 (line in Coconut source)
    me = _threading.get_ident()  #453 (line in Coconut source)
    with _mask_lock:  #454 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(_mask_states.get(me), MaskedInterruptible) else []  # NOQA (per-thread masking state)  #455 (line in Coconut source)
    if thrown:  #456 (line in Coconut source)
        raise thrown[0]  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible_point)  #451 (line in Coconut source)


class _Wait():  #460 (line in Coconut source)
    """
    A thread's current wait: whether what it's waiting for has happened, how
    many times it has checked, and the state that every thread's wait was in
    when it first looked as if none of them could end.
    """  #465 (line in Coconut source)
    __slots__ = ("ready", "steps", "stuck")  #466 (line in Coconut source)

    def __init__(self, ready: _coconut.typing.Callable[[], bool]) -> None:  #468 (line in Coconut source)
        self.ready = ready  # NOQA (initialization)  #469 (line in Coconut source)
        self.steps = 0  # NOQA (counted by the waiting thread)  #470 (line in Coconut source)
        self.stuck: T.Dict[int, T.Tuple[_Wait, int]] = {}  # NOQA (kept by the waiting thread)  #471 (line in Coconut source)


#: what each blocked thread is waiting for, by thread ident

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (kept by the waiting thread)  #471 (line in Coconut source)

_waits: T.Dict[int, _Wait] = {}  #475 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #475 (line in Coconut source)


def _handles_signals() -> bool:  #478 (line in Coconut source)
    """Whether the program has signal handlers, which could wake a thread at any time."""  #479 (line in Coconut source)
    return any((callable(handler) and handler is not _signal.default_int_handler for handler in map(_signal.getsignal, _signal.valid_signals())))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handles_signals)  #478 (line in Coconut source)


def _deadlocked(wait: _Wait) -> bool:  #486 (line in Coconut source)
    """
    Whether no thread can ever be woken: every Python thread (running code
    outside the prelude counts as being able to wake the others) is in the
    same wait as when this first looked, none of them has what it's waiting
    for, and each has checked since then, so that no exception thrown to one
    of them can still be on its way.
    """  #493 (line in Coconut source)
    if len(_waits) < _threading.active_count():  #494 (line in Coconut source)
        return False  #495 (line in Coconut source)
    waits = {tid: _waits.get(tid) for tid in _sys._current_frames()}  #496 (line in Coconut source)
    if waits != {tid: w for tid, (w, _) in wait.stuck.items()}:  #497 (line in Coconut source)
        wait.stuck = {tid: (w, w.steps) for tid, w in waits.items() if w is not None}  # NOQA (starting over)  #498 (line in Coconut source)
        return False  #499 (line in Coconut source)
    return (all((w.steps >= steps + 2 and not w.ready() for w, steps in wait.stuck.values())) and all((_waits.get(tid) is w for tid, w in waits.items())) and not _handles_signals())  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deadlocked)  #486 (line in Coconut source)


def _wait_until(step: _coconut.typing.Callable[[], T.Any], ready: _coconut.typing.Callable[[], bool], blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #507 (line in Coconut source)
    """
    Repeats step, which should wait for a moment, until ready(), as an
    interruptible operation: as in GHC, exceptions thrown to the thread
    arrive while it waits, even inside mask (but not uninterruptibleMask),
    so a thread blocked on an MVar or in atomically can be killed. The steps
    have to be short, since Python only delivers an asynchronous exception
    between bytecodes. Raises blocked() if no thread can make it ready.
    """  #515 (line in Coconut source)
    if ready():  #516 (line in Coconut source)
        return  #517 (line in Coconut source)
    me = _threading.get_ident()  #518 (line in Coconut source)
    outer = _waits.get(me)  # (a signal handler or finalizer can wait while its thread does)  #519 (line in Coconut source)
    wait = _Wait(ready)  #520 (line in Coconut source)
    _waits[me] = wait  # NOQA (each thread's current wait)  #521 (line in Coconut source)
    try:  #522 (line in Coconut source)
        while not ready():  #523 (line in Coconut source)
            _interruptible_point()  #524 (line in Coconut source)
            step()  #525 (line in Coconut source)
            wait.steps += 1  # NOQA (counting steps)  #526 (line in Coconut source)
            if _deadlocked(wait):  #527 (line in Coconut source)
                raise blocked()  #528 (line in Coconut source)
    finally:  #529 (line in Coconut source)
        if outer is None:  #530 (line in Coconut source)
            _waits.pop(me, None)  # NOQA (each thread's current wait)  #531 (line in Coconut source)
        else:  #532 (line in Coconut source)
            _waits[me] = outer  # NOQA (each thread's current wait)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_until)  #507 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def _wait_on(cond: _threading.Condition, ready: _coconut.typing.Callable[[], bool], blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #536 (line in Coconut source)
    """_wait_until for something that's announced on cond, which the caller holds."""  #537 (line in Coconut source)
    return _coconut_tail_call_of(_wait_until)(lambda: cond.wait(0.05), ready, blocked)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_on)  #536 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #541 (line in Coconut source)

@_coconut_tco  #541 (line in Coconut source)
def interruptible(action: IO[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #541 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _with_mask(Unmasked(), action) if (isinstance)(_mask_states.get(_threading.get_ident()), MaskedInterruptible) else unIO(action))  #546 (line in Coconut source)


#: allowInterrupt :: IO ()
#: -- raises an exception that's been thrown to the thread, if there is one,
#: --  even inside mask
if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #541 (line in Coconut source)


allowInterrupt: IO[Unit] = interruptible(IO.__pure__(()))  #556 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #556 (line in Coconut source)


def _async_raise(thread_ident: int, exc: BaseException) -> None:  #559 (line in Coconut source)
    """Raises exc in another thread (CPython raises an instance of the class it's given, so the class makes exc itself)."""  #560 (line in Coconut source)
    def _coconut_lambda_0(cls, *args, **kwargs):  #561 (line in Coconut source)
        return exc  #561 (line in Coconut source)

    carrier = type(type(exc).__name__, (type(exc),), {"__new__": (_coconut_lambda_0)})  #561 (line in Coconut source)
    _ctypes.pythonapi.PyThreadState_SetAsyncExc(_ctypes.c_ulong(thread_ident), _ctypes.py_object(carrier))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_raise)  #559 (line in Coconut source)


def _throw_to(thread: _threading.Thread, exc: BaseException) -> None:  #565 (line in Coconut source)
    if thread is _threading.current_thread():  #566 (line in Coconut source)
        raise exc  #567 (line in Coconut source)
    with _mask_lock:  #568 (line in Coconut source)
        if thread in _finished or not thread.is_alive() or thread.ident is None:  #569 (line in Coconut source)
            pass  #570 (line in Coconut source)
        elif (isinstance)(_mask_states.get(thread.ident, Unmasked()), Unmasked):  #571 (line in Coconut source)
            _async_raise(thread.ident, exc)  #572 (line in Coconut source)
        else:  #573 (line in Coconut source)
            _pending.setdefault(thread.ident, []).append(exc)  # NOQA (exceptions waiting for a masked thread)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to)  #565 (line in Coconut source)


def _run_thread(state: MaskingState, action: T.Any) -> None:  #577 (line in Coconut source)
    """
    Runs a forked thread's action with the given masking state (as in GHC,
    being killed or blocked indefinitely ends it quietly). When the action is done, the thread is marked finished
    without unmasking, so that an exception thrown to it while it was masked
    is dropped (as GHC drops one thrown to a finished thread) instead of
    escaping the thread; this also forgets the thread's masking state, since
    a later thread can get the same ident.
    """  #585 (line in Coconut source)
    me = _threading.get_ident()  #586 (line in Coconut source)
    with _mask_lock:  #587 (line in Coconut source)
        _mask_states[me] = state  # NOQA (per-thread masking state)  #588 (line in Coconut source)
    try:  #589 (line in Coconut source)
        unIO(action)  #590 (line in Coconut source)
    except (ThreadKilled, BlockedIndefinitelyOnMVar, BlockedIndefinitelyOnSTM):  #591 (line in Coconut source)
        pass  #592 (line in Coconut source)
    finally:  #593 (line in Coconut source)
        with _mask_lock:  #594 (line in Coconut source)
            _finished.add(_threading.current_thread())  # NOQA (finished threads)  #595 (line in Coconut source)
            _mask_states.pop(me, None)  # NOQA (per-thread masking state)  #596 (line in Coconut source)
            _pending.pop(me, None)  # NOQA (exceptions waiting for a masked thread)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_thread)  #577 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO[Unit]:  #600 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _throw_to(thread.thread if (hasattr)(thread, "thread") else thread, exc) or ())  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #600 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #612 (line in Coconut source)

def assert_(cond: bool, x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #612 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #615 (line in Coconut source)
    if not cond:  #616 (line in Coconut source)
        raise AssertionError("Assertion failed")  #617 (line in Coconut source)
    return x  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #612 (line in Coconut source)


__all__ = ["SomeException", "IOException", "ArithException", "ArrayException", "AssertionFailed", "StackOverflow", "HeapOverflow", "UserInterrupt", "PatternMatchFail", "NoMethodError", "RecConError", "RecSelError", "TypeError", "NestedAtomically", "BlockedIndefinitelyOnMVar", "BlockedIndefinitelyOnSTM", "Deadlock", "SomeAsyncException", "AsyncException", "ThreadKilled", "toException", "fromException", "asyncExceptionToException", "asyncExceptionFromException", "displayException", "Handler", "catches", "ErrorCall", "NonTermination", "FixIOException", "Overflow", "Underflow", "LossOfPrecision", "DivideByZero", "Denormal", "RatioZeroDenominator", "IOError", "ioError", "userError", "throw", "throwIO", "evaluate", "mapException", "catch", "handle", "catchJust", "handleJust", "try_", "tryJust", "bracket", "bracket_", "bracketOnError", "finally_", "onException", "MaskingState", "Unmasked", "MaskedInterruptible", "MaskedUninterruptible", "mask", "mask_", "uninterruptibleMask", "uninterruptibleMask_", "getMaskingState", "interruptible", "allowInterrupt", "throwTo", "assert_"]  #621 (line in Coconut source)
