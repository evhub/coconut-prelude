#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde1019da

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Control/Exception.coco by the Coconut compiler; edit that file rather than this one.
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
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)
import ctypes as _ctypes  #21 (line in Coconut source)
import inspect as _inspect  #22 (line in Coconut source)
import threading as _threading  #23 (line in Coconut source)
import weakref as _weakref  #24 (line in Coconut source)

from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.util import unalias  #27 (line in Coconut source)
from prelude.base.types import Either  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import Maybe  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import Unit  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import ErrorCall  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import NonTermination  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import FixIOException  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import Left  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import Right  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.types import Just  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.classes import bind  #30 (line in Coconut source)
from prelude.base.classes import seqM  #30 (line in Coconut source)
from prelude.base.classes import pure  #30 (line in Coconut source)
from prelude.Data.Either import fromExpected  #31 (line in Coconut source)


SomeException = Exception  #34 (line in Coconut source)
IOException = OSError  #35 (line in Coconut source)
ArithException = ArithmeticError  #36 (line in Coconut source)
Overflow = OverflowError  #37 (line in Coconut source)
DivideByZero = ZeroDivisionError  #38 (line in Coconut source)
ArrayException = IndexError  #39 (line in Coconut source)
AssertionFailed = AssertionError  #40 (line in Coconut source)
StackOverflow = RecursionError  #41 (line in Coconut source)
HeapOverflow = MemoryError  #42 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #43 (line in Coconut source)


class Underflow(ArithmeticError):  #46 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #50 (line in Coconut source)
    def __str__(self) -> str:  #51 (line in Coconut source)
        return "arithmetic underflow"  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #54 (line in Coconut source)
    """An ArithException: loss of precision."""  #55 (line in Coconut source)
    def __str__(self) -> str:  #56 (line in Coconut source)
        return "loss of precision"  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

class Denormal(ArithmeticError):  #59 (line in Coconut source)
    """An ArithException: a denormalized number."""  #60 (line in Coconut source)
    def __str__(self) -> str:  #61 (line in Coconut source)
        return "denormal"  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #61 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #64 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #65 (line in Coconut source)
    def __str__(self) -> str:  #66 (line in Coconut source)
        return "Ratio has zero denominator"  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #66 (line in Coconut source)

class AsyncException(BaseException):  #69 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #74 (line in Coconut source)


class ThreadKilled(AsyncException):  #77 (line in Coconut source)
    """The exception killThread throws to a thread."""  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #81 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #85 (line in Coconut source)
    if (defines)(exc, "__displayException__"):  # type: ignore  #86 (line in Coconut source)
        return _coconut_tail_call_of(method(exc, "__displayException__"))()  # type: ignore  #86 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #81 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #89 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #90 (line in Coconut source)
    try:  #91 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #92 (line in Coconut source)
        hints = T.get_type_hints(handler)  #93 (line in Coconut source)
    except Exception:  #94 (line in Coconut source)
        return Exception  #95 (line in Coconut source)
    if not params or params[0] not in hints:  #96 (line in Coconut source)
        return Exception  #97 (line in Coconut source)
    ann = unalias(hints[params[0]])  #98 (line in Coconut source)
    args = T.get_args(ann)  #99 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #89 (line in Coconut source)


def throw(exc: BaseException) -> T.Any:  #103 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #106 (line in Coconut source)
    raise exc  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def throwIO(exc: BaseException) -> IO[T.Any]:  #110 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #110 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def evaluate(x: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #117 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def evaluate(x: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #117 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def evaluate(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_mark_as_match  #122 (line in Coconut source)
    def evaluate(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #117 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #117 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #117 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #125 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                x = _coconut_sentinel  #125 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                if (callable)(_coconut_match_temp_0):  #125 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #125 (line in Coconut source)
                    x = _coconut_match_set_name_x  #125 (line in Coconut source)

            if _coconut_match_check_0:  #125 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(x)  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                x = _coconut_sentinel  #126 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)

            if _coconut_match_check_0:  #126 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: x)  #126 (line in Coconut source)



        if _coconut_match_check_0 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluate[A]:', _coconut_match_args)  #117 (line in Coconut source)




@_coconut_tco  #129 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #129 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #135 (line in Coconut source)
    try:  #136 (line in Coconut source)
        return Expected(unIO(action))  #137 (line in Coconut source)
    except BaseException as err:  #138 (line in Coconut source)
        return _coconut_tail_call_of(Expected)(error=err)  # type: ignore  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #129 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def catch(action: IO[_coconut_typevar_A_1], handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_0]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #142 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(action).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #142 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #151 (line in Coconut source)
if TYPE_CHECKING:  #151 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #151 (line in Coconut source)
        __match_args__ = ('handler',)  #151 (line in Coconut source)
        def __new__(cls, handler: '_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]'):  #151 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #151 (line in Coconut source)
        __slots__ = ()  #151 (line in Coconut source)
class Handler(_coconut_data_fields_Handler[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #151 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #156 (line in Coconut source)


    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('handler',)  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def catches(action: IO[_coconut_typevar_A_3], handlers: _coconut.typing.Iterable[Handler[_coconut_typevar_B_1]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #159 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #163 (line in Coconut source)
    hs = tuple(handlers)  #164 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(action).handle(BaseException, lambda e: _first_handler(hs, e)).unwrap())  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #159 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> T.Any:  #168 (line in Coconut source)
    handler = next((h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), None)  #169 (line in Coconut source)
    if handler is None:  #170 (line in Coconut source)
        raise exc  #171 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(handler(exc))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #168 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_2]], action: IO[_coconut_typevar_A_4]) -> IO[_coconut.typing.Union[_coconut_typevar_A_4, _coconut_typevar_B_2]]:  #175 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, handler)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #182 (line in Coconut source)
    result = _attempt(action)  #183 (line in Coconut source)
    if result:  #184 (line in Coconut source)
        return result.result  #185 (line in Coconut source)
    _coconut_match_to_0 = pred(result.error)  #186 (line in Coconut source)
    _coconut_match_check_1 = False  #186 (line in Coconut source)
    if TYPE_CHECKING:  #186 (line in Coconut source)
        _coconut_match_temp_2 = False  # type: _coconut.bool  #186 (line in Coconut source)
        b = _coconut_sentinel  #186 (line in Coconut source)
    _coconut_match_temp_3 = Just  #186 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_3)):  #186 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #186 (line in Coconut source)
        _coconut_match_check_1 = True  #186 (line in Coconut source)
    if _coconut_match_check_1:  #186 (line in Coconut source)
        _coconut_match_check_1 = False  #186 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_temp_4:  #186 (line in Coconut source)
                if TYPE_CHECKING:  #186 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_to_0  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #186 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_5) >= 1:  #186 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_5[0]  #186 (line in Coconut source)
                    _coconut_match_temp_6 = (_coconut.len(_coconut_match_temp_5) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_5) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_5[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_5) == 1  #186 (line in Coconut source)
                    if _coconut_match_temp_6:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #186 (line in Coconut source)
                    b = _coconut_match_set_name_b  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            if not _coconut_match_temp_4:  #186 (line in Coconut source)
                if TYPE_CHECKING:  #186 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_match_to_0, Just)  #186 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_self_match(Just, _coconut_match_to_0)  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_self_match(Just, _coconut_match_to_0)  #186 (line in Coconut source)
                _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                _coconut_match_check_1 = False  #186 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #186 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #186 (line in Coconut source)
                    if _coconut_match_temp_2:  #186 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_to_0  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
                    if _coconut_match_check_1:  #186 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #186 (line in Coconut source)
                            b = _coconut_match_set_name_b  #186 (line in Coconut source)

                if not _coconut_match_check_1:  #186 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #186 (line in Coconut source)
                    if not _coconut_match_temp_2:  #186 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #186 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_7) is not _coconut.tuple:  #186 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #186 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_7) < 1:  #186 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #186 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_7[0], _coconut_sentinel)  #186 (line in Coconut source)
                        if _coconut_match_temp_8 is not _coconut_sentinel:  #186 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
                    if _coconut_match_check_1:  #186 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #186 (line in Coconut source)
                            b = _coconut_match_set_name_b  #186 (line in Coconut source)




    if _coconut_match_check_1:  #186 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(b))  #187 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #182 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_3]], action: IO[_coconut_typevar_A_5], handler: _coconut.typing.Callable[[_coconut_typevar_B_3], IO[_coconut_typevar_A_5]]) -> IO[_coconut_typevar_A_5]:  #191 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(pred, action, handler))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #191 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_4]], handler: _coconut.typing.Callable[[_coconut_typevar_B_4], IO[_coconut_typevar_A_6]], action: IO[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #200 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, action, handler)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #200 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def try_(action: IO[_coconut_typevar_A_7], exc_type: T.Any=Exception) -> IO[Either[T.Any, _coconut_typevar_A_7]]:  #207 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (fromExpected)(_attempt(action).expect_error(exc_type)))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #207 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_5]], action: IO[_coconut_typevar_A_8]) -> IO[Either[_coconut_typevar_B_5, _coconut_typevar_A_8]]:  #217 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #217 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def bracket(acquire: IO[_coconut_typevar_A_9], release: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_9], IO[_coconut_typevar_C_0]]) -> IO[_coconut_typevar_C_0]:  #224 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: ((bind)(acquire, (lambda resource: (bind)(onException(restore(use(resource)), release(resource)), (lambda result: (seqM)(release(resource), pure(result))))))))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #224 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def bracket_(before: IO[T.Any], after: IO[T.Any], action: IO[_coconut_typevar_C_1]) -> IO[_coconut_typevar_C_1]:  #239 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #239 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #246 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def bracketOnError(acquire: IO[_coconut_typevar_A_10], release: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_C_2]]) -> IO[_coconut_typevar_C_2]:  #246 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(acquire, (lambda resource: onException(restore(use(resource)), release(resource)))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #246 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def finally_(action: IO[_coconut_typevar_A_11], finalizer: IO[T.Any]) -> IO[_coconut_typevar_A_11]:  #254 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (bind)(onException(restore(action), finalizer), (lambda result: (seqM)(finalizer, pure(result)))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #254 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def onException(action: IO[_coconut_typevar_A_12], handler: IO[T.Any]) -> IO[_coconut_typevar_A_12]:  #261 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #265 (line in Coconut source)

    def run() -> T.Any:  #267 (line in Coconut source)
        try:  #268 (line in Coconut source)
            return unIO(action)  #269 (line in Coconut source)
        except BaseException:  #270 (line in Coconut source)
            unIO(handler)  #271 (line in Coconut source)
            raise  #272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #267 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #274 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #261 (line in Coconut source)


class _coconut_union_MaskingState(_coconut.union_base):  #280 (line in Coconut source)
    """
    data MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible
    """  #283 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    if TYPE_CHECKING:  #280 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unmasked], _coconut.typing.Type[MaskedInterruptible], _coconut.typing.Type[MaskedUninterruptible]], ...]]'  #280 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaskingState]]'  #280 (line in Coconut source)
    else:  #280 (line in Coconut source)
        _coconut_union_variants = ('Unmasked', 'MaskedInterruptible', 'MaskedUninterruptible')  #280 (line in Coconut source)
_coconut_union_MaskingState.__name__ = _coconut_union_MaskingState.__qualname__ = _coconut_py_str('MaskingState')  #280 (line in Coconut source)
class Unmasked(_coconut_union_MaskingState, _coconut.collections.namedtuple("Unmasked", ()), _coconut.union_variant):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ()  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)

class MaskedInterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedInterruptible", ()), _coconut.union_variant):  #285 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ()  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)

class MaskedUninterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedUninterruptible", ()), _coconut.union_variant):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)



if TYPE_CHECKING:  #280 (line in Coconut source)
    MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    _coconut_union_MaskingState.__union_variants__ = (Unmasked, MaskedInterruptible, MaskedUninterruptible)  #280 (line in Coconut source)
    _coconut_union_MaskingState.__union__ = _coconut_union_MaskingState  #280 (line in Coconut source)
    MaskingState = _coconut_union_MaskingState  #280 (line in Coconut source)

_mask_lock = _threading.Lock()  #289 (line in Coconut source)
#: each thread's masking state, by thread ident (absent means Unmasked)
_mask_states: T.Dict[int, MaskingState] = {}  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)
#: the exceptions thrown to each masked thread, waiting for it to unmask
_pending: T.Dict[int, T.List[BaseException]] = {}  #293 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #293 (line in Coconut source)
#: the forked threads that have finished their action, which throwTo leaves alone
_finished: _weakref.WeakSet[_threading.Thread] = _weakref.WeakSet()  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)


def _swap_mask(state: MaskingState) -> MaskingState:  #298 (line in Coconut source)
    """Sets this thread's masking state and returns the old one; unmasking raises the first exception thrown to the thread while it was masked."""  #299 (line in Coconut source)
    me = _threading.get_ident()  #300 (line in Coconut source)
    with _mask_lock:  #301 (line in Coconut source)
        old = _mask_states.get(me, Unmasked())  #302 (line in Coconut source)
        _mask_states[me] = state  # NOQA (per-thread masking state)  #303 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(state, Unmasked) else []  # NOQA (per-thread masking state)  #304 (line in Coconut source)
    if thrown:  #305 (line in Coconut source)
        raise thrown[0]  #306 (line in Coconut source)
    return old  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap_mask)  #298 (line in Coconut source)


def _with_mask(state: MaskingState, action: T.Any) -> T.Any:  #310 (line in Coconut source)
    old = _swap_mask(state)  #311 (line in Coconut source)
    try:  #312 (line in Coconut source)
        return unIO(action)  #313 (line in Coconut source)
    finally:  #314 (line in Coconut source)
        _swap_mask(old)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mask)  #310 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    def _stronger(old: MaskingState, state: MaskingState) -> MaskingState:  #318 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #318 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    @_coconut_mark_as_match  #318 (line in Coconut source)
    def _stronger(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #318 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #318 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #318 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #318 (line in Coconut source)
        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #318 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #318 (line in Coconut source)
        if not _coconut_match_check_2:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #321 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_sentinel  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_sentinel  #321 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_sentinel  #321 (line in Coconut source)
                old = _coconut_sentinel  #321 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("old")  #321 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_9  #321 (line in Coconut source)
                _coconut_match_temp_11 = MaskedUninterruptible  #321 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, _coconut_match_temp_11)):  #321 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                        _coconut_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_match_check_2:  #321 (line in Coconut source)
                _coconut_match_check_2 = False  #321 (line in Coconut source)
                if not _coconut_match_check_2:  #321 (line in Coconut source)
                    if _coconut_match_temp_10:  #321 (line in Coconut source)
                        if TYPE_CHECKING:  #321 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_9, MaskedUninterruptible)  #321 (line in Coconut source)
                        _coconut_match_temp_12 = (_coconut_tuple_len(_coconut_match_temp_9) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_9, i) == _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_9, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_9) == 0  #321 (line in Coconut source)
                        if _coconut_match_temp_12:  #321 (line in Coconut source)
                            _coconut_match_check_2 = True  #321 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #321 (line in Coconut source)
                    if not _coconut_match_temp_10:  #321 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_self_match(MaskedUninterruptible, _coconut_match_temp_9)  #321 (line in Coconut source)
                        _coconut_match_check_2 = True  #321 (line in Coconut source)
                    if _coconut_match_check_2:  #321 (line in Coconut source)
                        _coconut_match_check_2 = False  #321 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #321 (line in Coconut source)
                            if _coconut_match_temp_13:  #321 (line in Coconut source)
                                _coconut_match_check_2 = True  #321 (line in Coconut source)

                        if not _coconut_match_check_2:  #321 (line in Coconut source)
                            if not _coconut_match_temp_13:  #321 (line in Coconut source)
                                _coconut_match_check_2 = True  #321 (line in Coconut source)




            if _coconut_match_check_2:  #321 (line in Coconut source)
                if _coconut_match_set_name_old is not _coconut_sentinel:  #321 (line in Coconut source)
                    old = _coconut_match_set_name_old  #321 (line in Coconut source)

            if _coconut_match_check_2:  #321 (line in Coconut source)

                    return old  #321 (line in Coconut source)

        if not _coconut_match_check_2:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #322 (line in Coconut source)
                state = _coconut_sentinel  #322 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #322 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_14  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_2 = True  #322 (line in Coconut source)
            if _coconut_match_check_2:  #322 (line in Coconut source)
                if _coconut_match_set_name_state is not _coconut_sentinel:  #322 (line in Coconut source)
                    state = _coconut_match_set_name_state  #322 (line in Coconut source)

            if _coconut_match_check_2:  #322 (line in Coconut source)

                    return state  #322 (line in Coconut source)



        if _coconut_match_check_2 is False:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stronger:', _coconut_match_args)  #318 (line in Coconut source)




@_coconut_tco  #325 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #325 (line in Coconut source)
    def run() -> T.Any:  #326 (line in Coconut source)
        old = _swap_mask(_stronger(_mask_states.get(_threading.get_ident(), Unmasked()), state))  #327 (line in Coconut source)
        try:  #328 (line in Coconut source)
            return unIO(body(lambda action: IO(lambda: _with_mask(old, action))))  #329 (line in Coconut source)
        finally:  #330 (line in Coconut source)
            _swap_mask(old)  #331 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #326 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #325 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_13]]) -> IO[_coconut_typevar_A_13]:  #336 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_masking)(MaskedInterruptible(), body)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #336 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def mask_(action: IO[_coconut_typevar_A_14]) -> IO[_coconut_typevar_A_14]:  #345 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: action)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #345 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_15]]) -> IO[_coconut_typevar_A_15]:  #352 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- the same as mask here, since no operation is interruptible, except
    --  that getMaskingState reports it
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_masking)(MaskedUninterruptible(), body)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #352 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def uninterruptibleMask_(action: IO[_coconut_typevar_A_16]) -> IO[_coconut_typevar_A_16]:  #361 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: action)  #365 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #361 (line in Coconut source)


getMaskingState: IO[MaskingState] = IO(lambda: _mask_states.get(_threading.get_ident(), Unmasked()))  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)


def _interruptible_point() -> None:  #372 (line in Coconut source)
    """Raises the first exception thrown to this thread if it's masked interruptibly (an unmasked thread gets them at once anyway)."""  #373 (line in Coconut source)
    me = _threading.get_ident()  #374 (line in Coconut source)
    with _mask_lock:  #375 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(_mask_states.get(me), MaskedInterruptible) else []  # NOQA (per-thread masking state)  #376 (line in Coconut source)
    if thrown:  #377 (line in Coconut source)
        raise thrown[0]  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible_point)  #372 (line in Coconut source)


def _wait_until(cond: _threading.Condition, ready: _coconut.typing.Callable[[], bool]) -> None:  #381 (line in Coconut source)
    """
    Waits on cond (which the caller holds) until ready(), as an
    interruptible operation: as in GHC, exceptions thrown to the thread
    arrive while it waits, even inside mask (but not uninterruptibleMask),
    so a thread blocked on an MVar or in atomically can be killed. It waits
    in short steps, since Python only delivers an asynchronous exception
    between bytecodes.
    """  #389 (line in Coconut source)
    while not ready():  #390 (line in Coconut source)
        _interruptible_point()  #391 (line in Coconut source)
        cond.wait(0.05)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_until)  #381 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def interruptible(action: IO[_coconut_typevar_A_17]) -> IO[_coconut_typevar_A_17]:  #395 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _with_mask(Unmasked(), action) if (isinstance)(_mask_states.get(_threading.get_ident()), MaskedInterruptible) else unIO(action))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #395 (line in Coconut source)


def _async_raise(thread_ident: int, exc: BaseException) -> None:  #407 (line in Coconut source)
    """Raises exc in another thread (CPython raises an instance of the class it's given, so the class makes exc itself)."""  #408 (line in Coconut source)
    def _coconut_lambda_0(cls, *args, **kwargs):  #409 (line in Coconut source)
        return exc  #409 (line in Coconut source)

    carrier = type(type(exc).__name__, (type(exc),), {"__new__": (_coconut_lambda_0)})  #409 (line in Coconut source)
    _ctypes.pythonapi.PyThreadState_SetAsyncExc(_ctypes.c_ulong(thread_ident), _ctypes.py_object(carrier))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_raise)  #407 (line in Coconut source)


def _throw_to(thread: _threading.Thread, exc: BaseException) -> None:  #413 (line in Coconut source)
    if thread is _threading.current_thread():  #414 (line in Coconut source)
        raise exc  #415 (line in Coconut source)
    with _mask_lock:  #416 (line in Coconut source)
        if thread in _finished or not thread.is_alive() or thread.ident is None:  #417 (line in Coconut source)
            pass  #418 (line in Coconut source)
        elif (isinstance)(_mask_states.get(thread.ident, Unmasked()), Unmasked):  #419 (line in Coconut source)
            _async_raise(thread.ident, exc)  #420 (line in Coconut source)
        else:  #421 (line in Coconut source)
            _pending.setdefault(thread.ident, []).append(exc)  # NOQA (exceptions waiting for a masked thread)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to)  #413 (line in Coconut source)


def _run_thread(state: MaskingState, action: T.Any) -> None:  #425 (line in Coconut source)
    """
    Runs a forked thread's action with the given masking state (ThreadKilled
    ends it quietly). When the action is done, the thread is marked finished
    without unmasking, so that an exception thrown to it while it was masked
    is dropped (as GHC drops one thrown to a finished thread) instead of
    escaping the thread; this also forgets the thread's masking state, since
    a later thread can get the same ident.
    """  #433 (line in Coconut source)
    me = _threading.get_ident()  #434 (line in Coconut source)
    with _mask_lock:  #435 (line in Coconut source)
        _mask_states[me] = state  # NOQA (per-thread masking state)  #436 (line in Coconut source)
    try:  #437 (line in Coconut source)
        unIO(action)  #438 (line in Coconut source)
    except ThreadKilled:  #439 (line in Coconut source)
        pass  #440 (line in Coconut source)
    finally:  #441 (line in Coconut source)
        with _mask_lock:  #442 (line in Coconut source)
            _finished.add(_threading.current_thread())  # NOQA (finished threads)  #443 (line in Coconut source)
            _mask_states.pop(me, None)  # NOQA (per-thread masking state)  #444 (line in Coconut source)
            _pending.pop(me, None)  # NOQA (exceptions waiting for a masked thread)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_thread)  #425 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO[Unit]:  #448 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _throw_to(thread.thread if (hasattr)(thread, "thread") else thread, exc) or ())  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #448 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #460 (line in Coconut source)

def assert_(cond: bool, x: _coconut_typevar_A_18) -> _coconut_typevar_A_18:  #460 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #463 (line in Coconut source)
    if not cond:  #464 (line in Coconut source)
        raise AssertionError("Assertion failed")  #465 (line in Coconut source)
    return x  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #460 (line in Coconut source)


__all__ = ["SomeException", "IOException", "ArithException", "ArrayException", "AssertionFailed", "StackOverflow", "HeapOverflow", "UserInterrupt", "AsyncException", "ThreadKilled", "displayException", "Handler", "catches", "ErrorCall", "NonTermination", "FixIOException", "Overflow", "Underflow", "LossOfPrecision", "DivideByZero", "Denormal", "RatioZeroDenominator", "IOError", "ioError", "userError", "throw", "throwIO", "evaluate", "catch", "handle", "catchJust", "handleJust", "try_", "tryJust", "bracket", "bracket_", "bracketOnError", "finally_", "onException", "MaskingState", "Unmasked", "MaskedInterruptible", "MaskedUninterruptible", "mask", "mask_", "uninterruptibleMask", "uninterruptibleMask_", "getMaskingState", "interruptible", "throwTo", "assert_"]  #469 (line in Coconut source)
