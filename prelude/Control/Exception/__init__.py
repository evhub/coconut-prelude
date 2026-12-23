#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86535dc6

# Compiled with Coconut version 3.4.0-post_dev35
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
import inspect as _inspect  #26 (line in Coconut source)

from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.util import unalias  #29 (line in Coconut source)
from prelude.base.types import Either  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import Maybe  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import Unit  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import ErrorCall  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import NonTermination  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import FixIOException  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import Left  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import Right  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import Just  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.types import nothing  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.base.classes import Monadic  #32 (line in Coconut source)
from prelude.base.classes import fmap  #32 (line in Coconut source)
from prelude.base.classes import bind  #32 (line in Coconut source)
from prelude.base.classes import seqM  #32 (line in Coconut source)
from prelude.base.classes import pure  #32 (line in Coconut source)
from prelude.base.masking import MaskingState  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import Unmasked  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import MaskedInterruptible  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import MaskedUninterruptible  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import _masking_state  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import _stronger  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import _with_mask  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import _run_forked  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.base.masking import _throw_to  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Data.Either import fromExpected  #44 (line in Coconut source)


SomeException = Exception  #47 (line in Coconut source)
IOException = OSError  #48 (line in Coconut source)
ArithException = ArithmeticError  #49 (line in Coconut source)
Overflow = OverflowError  #50 (line in Coconut source)
DivideByZero = ZeroDivisionError  #51 (line in Coconut source)
ArrayException = IndexError  #52 (line in Coconut source)
AssertionFailed = AssertionError  #53 (line in Coconut source)
StackOverflow = RecursionError  #54 (line in Coconut source)
HeapOverflow = MemoryError  #55 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #56 (line in Coconut source)

#: -- a match statement or a pattern-matching function that no case matched
PatternMatchFail = MatchError  #59 (line in Coconut source)
#: -- a class method that has no definition
NoMethodError = NotImplementedError  #61 (line in Coconut source)
#: -- a constructor called without all of its fields
RecConError = TypeError  #63 (line in Coconut source)
#: -- a field that the constructor doesn't have
RecSelError = AttributeError  #65 (line in Coconut source)
TypeError = RecConError  #66 (line in Coconut source)


class Underflow(ArithmeticError):  #69 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #73 (line in Coconut source)
    def __str__(self) -> str:  #74 (line in Coconut source)
        return "arithmetic underflow"  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #77 (line in Coconut source)
    """An ArithException: loss of precision."""  #78 (line in Coconut source)
    def __str__(self) -> str:  #79 (line in Coconut source)
        return "loss of precision"  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

class Denormal(ArithmeticError):  #82 (line in Coconut source)
    """An ArithException: a denormalized number."""  #83 (line in Coconut source)
    def __str__(self) -> str:  #84 (line in Coconut source)
        return "denormal"  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #87 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #88 (line in Coconut source)
    def __str__(self) -> str:  #89 (line in Coconut source)
        return "Ratio has zero denominator"  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #89 (line in Coconut source)

class NestedAtomically(Exception):  #92 (line in Coconut source)
    """The exception raised by running atomically inside a transaction (as with unsafePerformIO)."""  #93 (line in Coconut source)
    def __str__(self) -> str:  #94 (line in Coconut source)
        return "Control.Concurrent.STM.atomically was nested"  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

class BlockedIndefinitelyOnMVar(Exception):  #97 (line in Coconut source)
    """The exception raised by waiting for an MVar that no thread can fill or empty any more."""  #98 (line in Coconut source)
    def __str__(self) -> str:  #99 (line in Coconut source)
        return "thread blocked indefinitely in an MVar operation"  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #99 (line in Coconut source)

class BlockedIndefinitelyOnSTM(Exception):  #102 (line in Coconut source)
    """The exception raised by retrying a transaction when no thread can change its TVars any more."""  #103 (line in Coconut source)
    def __str__(self) -> str:  #104 (line in Coconut source)
        return "thread blocked indefinitely in an STM transaction"  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #104 (line in Coconut source)

class Deadlock(Exception):  #107 (line in Coconut source)
    """An exception for deadlocks (GHC's runtime, and this one, raise BlockedIndefinitelyOnMVar or -STM)."""  #108 (line in Coconut source)
    def __str__(self) -> str:  #109 (line in Coconut source)
        return "<<deadlock>>"  #109 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

class SomeAsyncException(BaseException):  #112 (line in Coconut source)
    """
    data SomeAsyncException = forall e. Exception e => SomeAsyncException e
    -- the superclass of the exceptions that are thrown to other threads
    """  #116 (line in Coconut source)


class AsyncException(SomeAsyncException):  #119 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #124 (line in Coconut source)


class ThreadKilled(AsyncException):  #127 (line in Coconut source)
    """The exception killThread throws to a thread."""  #128 (line in Coconut source)
    def __str__(self) -> str:  #129 (line in Coconut source)
        return "thread killed"  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #129 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #132 (line in Coconut source)

def toException(exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #132 (line in Coconut source)
    """
    toException :: Exception e => e -> SomeException
    -- the identity, since SomeException is a superclass here
    """  #136 (line in Coconut source)
    return exc  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toException)  #132 (line in Coconut source)


asyncExceptionToException = toException  #140 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", bound='BaseException', infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def fromException(exc_type: T.Type[_coconut_typevar_E_1], exc: BaseException) -> Maybe[_coconut_typevar_E_1]:  #143 (line in Coconut source)
    """
    fromException :: Exception e => SomeException -> Maybe e
    -- Just(exc) if it's an exc_type (like cast(tp, x), this takes the type
    --  that Haskell would infer)
    """  #148 (line in Coconut source)
    if (isinstance)(exc, exc_type):  #149 (line in Coconut source)
        return _coconut_tail_call_of(Just)(exc)  #149 (line in Coconut source)
    return nothing  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromException)  #143 (line in Coconut source)


asyncExceptionFromException = fromException  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #155 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #159 (line in Coconut source)
    if (defines)(exc, "__displayException__"):  # type: ignore  #160 (line in Coconut source)
        return _coconut_tail_call_of(method(exc, "__displayException__"))()  # type: ignore  #160 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #155 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #163 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #164 (line in Coconut source)
    try:  #165 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #166 (line in Coconut source)
        hints = T.get_type_hints(handler)  #167 (line in Coconut source)
    except Exception:  #168 (line in Coconut source)
        return Exception  #169 (line in Coconut source)
    if not params or params[0] not in hints:  #170 (line in Coconut source)
        return Exception  #171 (line in Coconut source)
    ann = unalias(hints[params[0]])  #172 (line in Coconut source)
    args = T.get_args(ann)  #173 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #163 (line in Coconut source)


def throw(exc: BaseException) -> T.Any:  #177 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #180 (line in Coconut source)
    raise exc  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def throwIO(exc: BaseException) -> IO[T.Any]:  #184 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #184 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #191 (line in Coconut source)
    @_coconut.typing.overload  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def evaluate(x: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #191 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    @_coconut.typing.overload  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def evaluate(x: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #191 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def evaluate(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('0 x')  #196 (line in Coconut source)
    def evaluate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #191 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #191 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_0:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #199 (line in Coconut source)
                x = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #199 (line in Coconut source)
                if (callable)(_coconut_match_temp_0):  #199 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_match_check_0:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)

                return _coconut_tail_call_of(IO)(x)  #199 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #200 (line in Coconut source)
                x = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #200 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)
                x = _coconut_match_set_name_x  #200 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: x)  #200 (line in Coconut source)



        if _coconut_match_check_0 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluate[A]:', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #203 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #209 (line in Coconut source)
    try:  #210 (line in Coconut source)
        return Expected(unIO(action))  #211 (line in Coconut source)
    except BaseException as err:  #212 (line in Coconut source)
        return _coconut_tail_call_of(Expected)(error=err)  # type: ignore  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #203 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def catch(action: IO[_coconut_typevar_A_1], handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_0]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #216 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #221 (line in Coconut source)
# (checked now, since the action of await m `catch` f, which is (await m) `catch` f, isn't one)
    io = asIO(action)  #223 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(io).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #216 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #227 (line in Coconut source)
if TYPE_CHECKING:  #227 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #227 (line in Coconut source)
        __match_args__ = ('handler',)  #227 (line in Coconut source)
        def __new__(cls, handler: '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]'):  #227 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #227 (line in Coconut source)
        @_coconut.property  #227 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]':  #227 (line in Coconut source)
            raise _coconut.NotImplementedError()  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #227 (line in Coconut source)
        __slots__ = ()  #227 (line in Coconut source)
class Handler(_coconut_data_fields_Handler[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #227 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #232 (line in Coconut source)


    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('handler',)  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        handler: _coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #227 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def catches(action: IO[_coconut_typevar_A_3], handlers: _coconut.typing.Iterable[Handler[_coconut_typevar_B_1]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #235 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #239 (line in Coconut source)
    hs = tuple(handlers)  #240 (line in Coconut source)
    io = asIO(action)  #241 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(io).handle(BaseException, lambda e: _first_handler(hs, e)).unwrap())  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #235 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> T.Any:  #245 (line in Coconut source)
    handler = next((h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), None)  #246 (line in Coconut source)
    if handler is None:  #247 (line in Coconut source)
        raise exc  #248 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(T.cast(IO[T.Any], handler(exc)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #245 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", bound='BaseException', infer_variance=True)  #252 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def mapException(func: _coconut.typing.Callable[[_coconut_typevar_E_2], BaseException], thunk: _coconut.typing.Callable[[], _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #252 (line in Coconut source)
    """
    mapException :: (Exception e1, Exception e2) => (e1 -> e2) -> a -> a
    -- the value of thunk() (Haskell's a is lazy), with func applied to any
    --  exception that it raises of the type func's parameter is annotated with
    """  #257 (line in Coconut source)
    result = safe_call(thunk)  #258 (line in Coconut source)
    if (isinstance)(result.error, _handled_type(func)):  #259 (line in Coconut source)
        raise func(T.cast(_coconut_typevar_E_2, result.error)) from result.error  #260 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapException)  #252 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_2]], action: IO[_coconut_typevar_A_5]) -> IO[_coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #264 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, handler)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #271 (line in Coconut source)
    result = _attempt(action)  #272 (line in Coconut source)
    if result:  #273 (line in Coconut source)
        return result.result  #274 (line in Coconut source)
    _coconut_match_to_0 = pred(result.error)  #275 (line in Coconut source)
    _coconut_match_check_1 = False  #275 (line in Coconut source)
    if TYPE_CHECKING:  #275 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #275 (line in Coconut source)
        b = _coconut_sentinel  #275 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #275 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #275 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_2[0]  #275 (line in Coconut source)
            _coconut_match_check_1 = True  #275 (line in Coconut source)
    if _coconut_match_check_1:  #275 (line in Coconut source)
        b = _coconut_match_set_name_b  #275 (line in Coconut source)
    if _coconut_match_check_1:  #275 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(b))  #276 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #271 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #280 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_3]], action: IO[_coconut_typevar_A_6], handler: _coconut.typing.Callable[[_coconut_typevar_B_3], IO[_coconut_typevar_A_6]]) -> IO[_coconut_typevar_A_6]:  #280 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(pred, action, handler))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #280 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #289 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_4]], handler: _coconut.typing.Callable[[_coconut_typevar_B_4], IO[_coconut_typevar_A_7]], action: IO[_coconut_typevar_A_7]) -> IO[_coconut_typevar_A_7]:  #289 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, action, handler)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #289 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def try_(action: IO[_coconut_typevar_A_8], exc_type: T.Any=Exception) -> IO[Either[T.Any, _coconut_typevar_A_8]]:  #296 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (fromExpected)(_attempt(action).expect_error(exc_type)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #296 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_5]], action: IO[_coconut_typevar_A_9]) -> IO[Either[_coconut_typevar_B_5, _coconut_typevar_A_9]]:  #306 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #306 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def bracket(acquire: IO[_coconut_typevar_A_10], release: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_C_0]]) -> IO[_coconut_typevar_C_0]:  #313 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #320 (line in Coconut source)
        ((bind)(acquire, (lambda resource:  #321 (line in Coconut source)
            (bind)(  #323 (line in Coconut source)
            onException(restore(use(resource)), release(resource)),  #322 (line in Coconut source)
            (lambda result: (seqM)(release(resource), pure(result))))))))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #313 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def bracket_(before: IO[T.Any], after: IO[T.Any], action: IO[_coconut_typevar_C_1]) -> IO[_coconut_typevar_C_1]:  #328 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #328 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def bracketOnError(acquire: IO[_coconut_typevar_A_11], release: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[_coconut_typevar_C_2]]) -> IO[_coconut_typevar_C_2]:  #335 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(acquire, (lambda resource: onException(restore(use(resource)), release(resource)))))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #335 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def finally_(action: IO[_coconut_typevar_A_12], finalizer: IO[T.Any]) -> IO[_coconut_typevar_A_12]:  #343 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #346 (line in Coconut source)
    io = asIO(action)  #347 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(onException(restore(io), finalizer), (lambda result: (seqM)(finalizer, pure(result)))))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #343 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def onException(action: IO[_coconut_typevar_A_13], handler: IO[T.Any]) -> IO[_coconut_typevar_A_13]:  #351 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #355 (line in Coconut source)
    io = asIO(action)  #356 (line in Coconut source)

    def run() -> T.Any:  #358 (line in Coconut source)
        try:  #359 (line in Coconut source)
            return unIO(io)  #360 (line in Coconut source)
        except BaseException:  #361 (line in Coconut source)
            unIO(handler)  #362 (line in Coconut source)
            raise  #363 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T})  #358 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #365 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #351 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO]) -> T.Any:  #371 (line in Coconut source)
    old = _masking_state()  #372 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(  #373 (line in Coconut source)
        _stronger(old, state), lambda: unIO(body(lambda action: IO(lambda: _with_mask(old, lambda: unIO(action))))))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #371 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_14]]) -> IO[_coconut_typevar_A_14]:  #378 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masking(MaskedInterruptible(), body))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #378 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #387 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def mask_(action: IO[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #387 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: action)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #387 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #394 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_16]]) -> IO[_coconut_typevar_A_16]:  #394 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- like mask, but even waiting for an MVar can't be interrupted
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masking(MaskedUninterruptible(), body))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #394 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def uninterruptibleMask_(action: IO[_coconut_typevar_A_17]) -> IO[_coconut_typevar_A_17]:  #402 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: action)  #406 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #402 (line in Coconut source)


getMaskingState: IO[MaskingState] = IO(_masking_state)  #410 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def interruptible(action: IO[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #413 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #418 (line in Coconut source)
        _with_mask(Unmasked(), lambda: unIO(action)) if (isinstance)(_masking_state(), MaskedInterruptible)  #419 (line in Coconut source)
        else unIO(action)))  #420 (line in Coconut source)


#: allowInterrupt :: IO ()
#: -- raises an exception that's been thrown to the thread, if there is one,
#: --  even inside mask
if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #413 (line in Coconut source)


allowInterrupt: IO[Unit] = interruptible(IO.__pure__(()))  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)


def _run_thread(state: MaskingState, action: T.Any) -> None:  #430 (line in Coconut source)
    """
    Runs a forked thread's action with the given masking state (as in GHC,
    being killed or blocked indefinitely ends it quietly).
    """  #434 (line in Coconut source)
    try:  #435 (line in Coconut source)
        _run_forked(state, lambda: unIO(action))  #436 (line in Coconut source)
    except (ThreadKilled, BlockedIndefinitelyOnMVar, BlockedIndefinitelyOnSTM):  #437 (line in Coconut source)
        pass  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_thread)  #430 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO[Unit]:  #441 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _throw_to(thread.thread if (hasattr)(thread, "thread") else thread, exc) or ())  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #441 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #453 (line in Coconut source)

def assert_(cond: bool, x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #453 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #456 (line in Coconut source)
    if not cond:  #457 (line in Coconut source)
        raise AssertionError("Assertion failed")  #458 (line in Coconut source)
    return x  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #453 (line in Coconut source)


__all__ = [  #462 (line in Coconut source)
    "SomeException",  #463 (line in Coconut source)
    "IOException",  #464 (line in Coconut source)
    "ArithException",  #465 (line in Coconut source)
    "ArrayException",  #466 (line in Coconut source)
    "AssertionFailed",  #467 (line in Coconut source)
    "StackOverflow",  #468 (line in Coconut source)
    "HeapOverflow",  #469 (line in Coconut source)
    "UserInterrupt",  #470 (line in Coconut source)
    "PatternMatchFail",  #471 (line in Coconut source)
    "NoMethodError",  #472 (line in Coconut source)
    "RecConError",  #473 (line in Coconut source)
    "RecSelError",  #474 (line in Coconut source)
    "TypeError",  #475 (line in Coconut source)
    "NestedAtomically",  #476 (line in Coconut source)
    "BlockedIndefinitelyOnMVar",  #477 (line in Coconut source)
    "BlockedIndefinitelyOnSTM",  #478 (line in Coconut source)
    "Deadlock",  #479 (line in Coconut source)
    "SomeAsyncException",  #480 (line in Coconut source)
    "AsyncException",  #481 (line in Coconut source)
    "ThreadKilled",  #482 (line in Coconut source)
    "toException",  #483 (line in Coconut source)
    "fromException",  #484 (line in Coconut source)
    "asyncExceptionToException",  #485 (line in Coconut source)
    "asyncExceptionFromException",  #486 (line in Coconut source)
    "displayException",  #487 (line in Coconut source)
    "Handler",  #488 (line in Coconut source)
    "catches",  #489 (line in Coconut source)
    "ErrorCall",  #490 (line in Coconut source)
    "NonTermination",  #491 (line in Coconut source)
    "FixIOException",  #492 (line in Coconut source)
    "Overflow",  #493 (line in Coconut source)
    "Underflow",  #494 (line in Coconut source)
    "LossOfPrecision",  #495 (line in Coconut source)
    "DivideByZero",  #496 (line in Coconut source)
    "Denormal",  #497 (line in Coconut source)
    "RatioZeroDenominator",  #498 (line in Coconut source)
    "IOError",  #499 (line in Coconut source)
    "ioError",  #500 (line in Coconut source)
    "userError",  #501 (line in Coconut source)
    "throw",  #502 (line in Coconut source)
    "throwIO",  #503 (line in Coconut source)
    "evaluate",  #504 (line in Coconut source)
    "mapException",  #505 (line in Coconut source)
    "catch",  #506 (line in Coconut source)
    "handle",  #507 (line in Coconut source)
    "catchJust",  #508 (line in Coconut source)
    "handleJust",  #509 (line in Coconut source)
    "try_",  #510 (line in Coconut source)
    "tryJust",  #511 (line in Coconut source)
    "bracket",  #512 (line in Coconut source)
    "bracket_",  #513 (line in Coconut source)
    "bracketOnError",  #514 (line in Coconut source)
    "finally_",  #515 (line in Coconut source)
    "onException",  #516 (line in Coconut source)
    "MaskingState",  #517 (line in Coconut source)
    "Unmasked",  #518 (line in Coconut source)
    "MaskedInterruptible",  #519 (line in Coconut source)
    "MaskedUninterruptible",  #520 (line in Coconut source)
    "mask",  #521 (line in Coconut source)
    "mask_",  #522 (line in Coconut source)
    "uninterruptibleMask",  #523 (line in Coconut source)
    "uninterruptibleMask_",  #524 (line in Coconut source)
    "getMaskingState",  #525 (line in Coconut source)
    "interruptible",  #526 (line in Coconut source)
    "allowInterrupt",  #527 (line in Coconut source)
    "throwTo",  #528 (line in Coconut source)
    "assert_"]  #529 (line in Coconut source)
