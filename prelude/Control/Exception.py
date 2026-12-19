#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6161c725

# Compiled with Coconut version 3.3.1-post_dev10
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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.util import unalias  #25 (line in Coconut source)
from prelude.base.types import ErrorCall  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.types import NonTermination  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.types import FixIOException  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.types import Left  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.types import Right  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.types import Just  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import bind  #28 (line in Coconut source)
from prelude.base.classes import seqM  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.Data.Either import fromExpected  #29 (line in Coconut source)


SomeException = Exception  #32 (line in Coconut source)
IOException = OSError  #33 (line in Coconut source)
ArithException = ArithmeticError  #34 (line in Coconut source)
Overflow = OverflowError  #35 (line in Coconut source)
DivideByZero = ZeroDivisionError  #36 (line in Coconut source)
ArrayException = IndexError  #37 (line in Coconut source)
AssertionFailed = AssertionError  #38 (line in Coconut source)
StackOverflow = RecursionError  #39 (line in Coconut source)
HeapOverflow = MemoryError  #40 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #41 (line in Coconut source)


class Underflow(ArithmeticError):  #44 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #48 (line in Coconut source)
    def __str__(self) -> str:  #49 (line in Coconut source)
        return "arithmetic underflow"  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #49 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #52 (line in Coconut source)
    """An ArithException: loss of precision."""  #53 (line in Coconut source)
    def __str__(self) -> str:  #54 (line in Coconut source)
        return "loss of precision"  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

class Denormal(ArithmeticError):  #57 (line in Coconut source)
    """An ArithException: a denormalized number."""  #58 (line in Coconut source)
    def __str__(self) -> str:  #59 (line in Coconut source)
        return "denormal"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #62 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #63 (line in Coconut source)
    def __str__(self) -> str:  #64 (line in Coconut source)
        return "Ratio has zero denominator"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

class AsyncException(BaseException):  #67 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #72 (line in Coconut source)


class ThreadKilled(AsyncException):  #75 (line in Coconut source)
    """The exception killThread throws to a thread."""  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #79 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #83 (line in Coconut source)
    if (hasattr)(exc, "__displayException__"):  # type: ignore  #84 (line in Coconut source)
        return _coconut_tail_call(exc.__displayException__)  # type: ignore  #84 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #79 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #87 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #88 (line in Coconut source)
    try:  #89 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #90 (line in Coconut source)
        hints = T.get_type_hints(handler)  #91 (line in Coconut source)
    except Exception:  #92 (line in Coconut source)
        return Exception  #93 (line in Coconut source)
    if not params or params[0] not in hints:  #94 (line in Coconut source)
        return Exception  #95 (line in Coconut source)
    ann = unalias(hints[params[0]])  #96 (line in Coconut source)
    args = T.get_args(ann)  #97 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #87 (line in Coconut source)


def throw(exc: BaseException) -> T.NoReturn:  #101 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #104 (line in Coconut source)
    raise exc  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def throwIO(exc: BaseException) -> IO:  #108 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #111 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: throw(exc))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def evaluate(x: T.Any) -> IO:  #115 (line in Coconut source)
    """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #120 (line in Coconut source)
    return _coconut_tail_call(IO, x if callable(x) else lambda: x)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #115 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #124 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #130 (line in Coconut source)
    try:  #131 (line in Coconut source)
        return Expected(unIO(action))  #132 (line in Coconut source)
    except BaseException as err:  #133 (line in Coconut source)
        return _coconut_tail_call(Expected, error=err)  # type: ignore  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #124 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def catch(action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #137 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #142 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _attempt(action).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #137 (line in Coconut source)


class Handler(_coconut.typing.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #146 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #151 (line in Coconut source)


    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('handler',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def catches(action: T.Any, handlers: _coconut.typing.Iterable[Handler]) -> IO:  #154 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #158 (line in Coconut source)
    hs = tuple(handlers)  #159 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _attempt(action).handle(BaseException, lambda e: _first_handler(hs, e)).unwrap())  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #154 (line in Coconut source)


def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> T.Any:  #163 (line in Coconut source)
    for _coconut_match_to_0 in handlers:  #164 (line in Coconut source)
        _coconut_match_check_0 = False  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            h = _coconut_sentinel  #164 (line in Coconut source)
        _coconut_match_temp_0 = Handler  #164 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #164 (line in Coconut source)
        _coconut_match_check_0 = True  #164 (line in Coconut source)
        if _coconut_match_check_0:  #164 (line in Coconut source)
            _coconut_match_check_0 = False  #164 (line in Coconut source)
            if not _coconut_match_check_0:  #164 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #164 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Handler)):  #164 (line in Coconut source)
                    if TYPE_CHECKING:  #164 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_to_0  #164 (line in Coconut source)
                    else:  #164 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #164 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #164 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_2[0]  #164 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #164 (line in Coconut source)
                        if _coconut_match_temp_3:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_match_check_0:  #164 (line in Coconut source)
                    if _coconut_match_set_name_h is not _coconut_sentinel:  #164 (line in Coconut source)
                        h = _coconut_match_set_name_h  #164 (line in Coconut source)

            if not _coconut_match_check_0 and not TYPE_CHECKING:  #164 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Handler)):  #164 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(Handler, _coconut_match_to_0)  # type: _coconut.bool  #164 (line in Coconut source)
                    _coconut_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_match_check_0:  #164 (line in Coconut source)
                    _coconut_match_check_0 = False  #164 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #164 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #164 (line in Coconut source)
                        if _coconut_match_temp_4:  #164 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_to_0  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                        if _coconut_match_check_0:  #164 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #164 (line in Coconut source)
                                h = _coconut_match_set_name_h  #164 (line in Coconut source)

                    if not _coconut_match_check_0:  #164 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #164 (line in Coconut source)
                        if not _coconut_match_temp_4:  #164 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(Handler, '__match_args__', ())  # type: _coconut.typing.Any  #164 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #164 (line in Coconut source)
                                raise _coconut.TypeError("Handler.__match_args__ must be a tuple")  #164 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #164 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Handler' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #164 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #164 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #164 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_6  #164 (line in Coconut source)
                                _coconut_match_check_0 = True  #164 (line in Coconut source)
                        if _coconut_match_check_0:  #164 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #164 (line in Coconut source)
                                h = _coconut_match_set_name_h  #164 (line in Coconut source)





        if _coconut_match_check_0 is False:  #164 (line in Coconut source)
            raise _coconut_MatchError('for Handler(h) in handlers:', _coconut_match_to_0)  #164 (line in Coconut source)


        if (isinstance)(exc, _handled_type(h)):  #165 (line in Coconut source)
            return unIO(h(exc))  #166 (line in Coconut source)

    raise exc  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #170 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #173 (line in Coconut source)
    return _coconut_tail_call(catch, action, handler)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #177 (line in Coconut source)
    result = _attempt(action)  #178 (line in Coconut source)
    if result:  #179 (line in Coconut source)
        return result.result  #180 (line in Coconut source)
    _coconut_match_to_1 = pred(result.error)  #181 (line in Coconut source)
    _coconut_match_check_1 = False  #181 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        b = _coconut_sentinel  #181 (line in Coconut source)
    _coconut_match_temp_7 = Just  #181 (line in Coconut source)
    _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #181 (line in Coconut source)
    _coconut_match_check_1 = True  #181 (line in Coconut source)
    if _coconut_match_check_1:  #181 (line in Coconut source)
        _coconut_match_check_1 = False  #181 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #181 (line in Coconut source)
            if (_coconut_match_temp_8) and (_coconut.isinstance(_coconut_match_to_1, Just)):  #181 (line in Coconut source)
                if TYPE_CHECKING:  #181 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_to_1  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_to_1, _coconut_all_fields)  #181 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_9) >= 1:  #181 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_9[0]  #181 (line in Coconut source)
                    _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #181 (line in Coconut source)
                    if _coconut_match_temp_10:  #181 (line in Coconut source)
                        _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #181 (line in Coconut source)
                    b = _coconut_match_set_name_b  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            if (not _coconut_match_temp_8) and (_coconut.isinstance(_coconut_match_to_1, Just)):  #181 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_self_match(Just, _coconut_match_to_1)  # type: _coconut.bool  #181 (line in Coconut source)
                _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                _coconut_match_check_1 = False  #181 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #181 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #181 (line in Coconut source)
                    if _coconut_match_temp_11:  #181 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_to_1  #181 (line in Coconut source)
                        _coconut_match_check_1 = True  #181 (line in Coconut source)
                    if _coconut_match_check_1:  #181 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #181 (line in Coconut source)
                            b = _coconut_match_set_name_b  #181 (line in Coconut source)

                if not _coconut_match_check_1:  #181 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #181 (line in Coconut source)
                    if not _coconut_match_temp_11:  #181 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #181 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #181 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #181 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_12) < 1:  #181 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #181 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_12[0], _coconut_sentinel)  #181 (line in Coconut source)
                        if _coconut_match_temp_13 is not _coconut_sentinel:  #181 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_13  #181 (line in Coconut source)
                            _coconut_match_check_1 = True  #181 (line in Coconut source)
                    if _coconut_match_check_1:  #181 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #181 (line in Coconut source)
                            b = _coconut_match_set_name_b  #181 (line in Coconut source)




    if _coconut_match_check_1:  #181 (line in Coconut source)
        return _coconut_tail_call(unIO, handler(b))  #182 (line in Coconut source)
    return _coconut_tail_call(result.unwrap)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #186 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #191 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _catch_just(pred, action, handler))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #186 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #195 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #198 (line in Coconut source)
    return _coconut_tail_call(catchJust, pred, action, handler)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def try_(action: T.Any, exc_type: T.Any=Exception) -> IO:  #202 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #208 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (fromExpected)(_attempt(action).expect_error(exc_type)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #202 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #212 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #215 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _catch_just(lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #219 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #225 (line in Coconut source)
    return _coconut_tail_call(mask, lambda restore: ((bind)(acquire, (lambda resource: (bind)(onException(restore(use(resource)), release(resource)), (lambda result: (seqM)(release(resource), pure(result))))))))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #219 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, action: T.Any) -> IO:  #234 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #237 (line in Coconut source)
    return _coconut_tail_call(bracket, before, lambda _: after, lambda _: action)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #241 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #245 (line in Coconut source)
    return _coconut_tail_call(mask, lambda restore: (bind)(acquire, (lambda resource: onException(restore(use(resource)), release(resource)))))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def finally_(action: T.Any, finalizer: T.Any) -> IO:  #249 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #252 (line in Coconut source)
    return _coconut_tail_call(mask, lambda restore: (bind)(onException(restore(action), finalizer), (lambda result: (seqM)(finalizer, pure(result)))))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def onException(action: T.Any, handler: T.Any) -> IO:  #256 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #260 (line in Coconut source)

    def run() -> T.Any:  #262 (line in Coconut source)
        try:  #263 (line in Coconut source)
            return unIO(action)  #264 (line in Coconut source)
        except BaseException:  #265 (line in Coconut source)
            unIO(handler)  #266 (line in Coconut source)
            raise  #267 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #262 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #269 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #256 (line in Coconut source)


class _coconut_union_MaskingState(_coconut.union_base):  #275 (line in Coconut source)
    """
    data MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible
    """  #278 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        _coconut_union_variants = ('Unmasked', 'MaskedInterruptible', 'MaskedUninterruptible')  #275 (line in Coconut source)
_coconut_union_MaskingState.__name__ = _coconut_union_MaskingState.__qualname__ = _coconut_py_str('MaskingState')  #275 (line in Coconut source)
class Unmasked(_coconut_union_MaskingState, _coconut.collections.namedtuple("Unmasked", ()), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

class MaskedInterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedInterruptible", ()), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ()  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)

class MaskedUninterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedUninterruptible", ()), _coconut.union_variant):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ()  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)



if TYPE_CHECKING:  #275 (line in Coconut source)
    MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    MaskingState = _coconut_union_MaskingState  #275 (line in Coconut source)

_mask_lock = _threading.Lock()  #284 (line in Coconut source)
#: each thread's masking state, by thread ident (absent means Unmasked)
_mask_states: T.Dict[int, MaskingState] = {}  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)
#: the exceptions thrown to each masked thread, waiting for it to unmask
_pending: T.Dict[int, T.List[BaseException]] = {}  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)


def _swap_mask(state: MaskingState) -> MaskingState:  #291 (line in Coconut source)
    """Sets this thread's masking state and returns the old one; unmasking raises the first exception thrown to the thread while it was masked."""  #292 (line in Coconut source)
    me = _threading.get_ident()  #293 (line in Coconut source)
    with _mask_lock:  #294 (line in Coconut source)
        old = _mask_states.get(me, Unmasked())  #295 (line in Coconut source)
        _mask_states[me] = state  # NOQA (per-thread masking state)  #296 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(state, Unmasked) else []  # NOQA (per-thread masking state)  #297 (line in Coconut source)
    if thrown:  #298 (line in Coconut source)
        raise thrown[0]  #299 (line in Coconut source)
    return old  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap_mask)  #291 (line in Coconut source)


def _with_mask(state: MaskingState, action: T.Any) -> T.Any:  #303 (line in Coconut source)
    old = _swap_mask(state)  #304 (line in Coconut source)
    try:  #305 (line in Coconut source)
        return unIO(action)  #306 (line in Coconut source)
    finally:  #307 (line in Coconut source)
        _swap_mask(old)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mask)  #303 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    def _stronger(old: MaskingState, state: MaskingState) -> MaskingState:  #311 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #311 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_mark_as_match  #311 (line in Coconut source)
    def _stronger(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #311 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #311 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #311 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_2:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #314 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_sentinel  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                old = _coconut_sentinel  #314 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("old" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("old")  #314 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_14  #314 (line in Coconut source)
                _coconut_match_temp_15 = MaskedUninterruptible  #314 (line in Coconut source)
                _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_2 = True  #314 (line in Coconut source)
            if _coconut_match_check_2:  #314 (line in Coconut source)
                _coconut_match_check_2 = False  #314 (line in Coconut source)
                if not _coconut_match_check_2:  #314 (line in Coconut source)
                    if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_temp_14, MaskedUninterruptible)):  #314 (line in Coconut source)
                        _coconut_match_temp_17 = (_coconut_tuple_len(_coconut_match_temp_14) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_14, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_14) <= _coconut.len(_coconut.getattr(_coconut_match_temp_14, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_14, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_14, i) == _coconut.getattr(_coconut_match_temp_14, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_14, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_14, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_14) == 0  #314 (line in Coconut source)
                        if _coconut_match_temp_17:  #314 (line in Coconut source)
                            _coconut_match_check_2 = True  #314 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #314 (line in Coconut source)
                    if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_temp_14, MaskedUninterruptible)):  #314 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_self_match(MaskedUninterruptible, _coconut_match_temp_14)  # type: _coconut.bool  #314 (line in Coconut source)
                        _coconut_match_check_2 = True  #314 (line in Coconut source)
                    if _coconut_match_check_2:  #314 (line in Coconut source)
                        _coconut_match_check_2 = False  #314 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #314 (line in Coconut source)
                            if _coconut_match_temp_18:  #314 (line in Coconut source)
                                _coconut_match_check_2 = True  #314 (line in Coconut source)

                        if not _coconut_match_check_2:  #314 (line in Coconut source)
                            if not _coconut_match_temp_18:  #314 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(MaskedUninterruptible, '__match_args__', ())  # type: _coconut.typing.Any  #314 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #314 (line in Coconut source)
                                    raise _coconut.TypeError("MaskedUninterruptible.__match_args__ must be a tuple")  #314 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 0:  #314 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'MaskedUninterruptible' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #314 (line in Coconut source)
                                _coconut_match_check_2 = True  #314 (line in Coconut source)




            if _coconut_match_check_2:  #314 (line in Coconut source)
                if _coconut_match_set_name_old is not _coconut_sentinel:  #314 (line in Coconut source)
                    old = _coconut_match_set_name_old  #314 (line in Coconut source)

            if _coconut_match_check_2:  #314 (line in Coconut source)

                    return old  #314 (line in Coconut source)

        if not _coconut_match_check_2:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #315 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                state = _coconut_sentinel  #315 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("state" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("state")  #315 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_20  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                if _coconut_match_set_name_state is not _coconut_sentinel:  #315 (line in Coconut source)
                    state = _coconut_match_set_name_state  #315 (line in Coconut source)

            if _coconut_match_check_2:  #315 (line in Coconut source)

                    return state  #315 (line in Coconut source)



        if _coconut_match_check_2 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stronger:', _coconut_match_args)  #311 (line in Coconut source)




@_coconut_tco  #318 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #318 (line in Coconut source)
    def run() -> T.Any:  #319 (line in Coconut source)
        old = _swap_mask(_stronger(_mask_states.get(_threading.get_ident(), Unmasked()), state))  #320 (line in Coconut source)
        try:  #321 (line in Coconut source)
            return unIO(body(lambda action: IO(lambda: _with_mask(old, action))))  #322 (line in Coconut source)
        finally:  #323 (line in Coconut source)
            _swap_mask(old)  #324 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #319 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #318 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #329 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #334 (line in Coconut source)
    return _coconut_tail_call(_masking, MaskedInterruptible(), body)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #329 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def mask_(action: T.Any) -> IO:  #338 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #341 (line in Coconut source)
    return _coconut_tail_call(mask, lambda _: action)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #345 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- the same as mask here, since no operation is interruptible, except
    --  that getMaskingState reports it
    """  #350 (line in Coconut source)
    return _coconut_tail_call(_masking, MaskedUninterruptible(), body)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #345 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def uninterruptibleMask_(action: T.Any) -> IO:  #354 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #357 (line in Coconut source)
    return _coconut_tail_call(uninterruptibleMask, lambda _: action)  #358 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #354 (line in Coconut source)


getMaskingState: IO = IO(lambda: _mask_states.get(_threading.get_ident(), Unmasked()))  #362 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #362 (line in Coconut source)


def _interruptible_point() -> None:  #365 (line in Coconut source)
    """Raises the first exception thrown to this thread if it's masked interruptibly (an unmasked thread gets them at once anyway)."""  #366 (line in Coconut source)
    me = _threading.get_ident()  #367 (line in Coconut source)
    with _mask_lock:  #368 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(_mask_states.get(me), MaskedInterruptible) else []  # NOQA (per-thread masking state)  #369 (line in Coconut source)
    if thrown:  #370 (line in Coconut source)
        raise thrown[0]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible_point)  #365 (line in Coconut source)


def _wait_until(cond: _threading.Condition, ready: _coconut.typing.Callable[[], bool]) -> None:  #374 (line in Coconut source)
    """
    Waits on cond (which the caller holds) until ready(), as an
    interruptible operation: as in GHC, exceptions thrown to the thread
    arrive while it waits, even inside mask (but not uninterruptibleMask),
    so a thread blocked on an MVar or in atomically can be killed. It waits
    in short steps, since Python only delivers an asynchronous exception
    between bytecodes.
    """  #382 (line in Coconut source)
    while not ready():  #383 (line in Coconut source)
        _interruptible_point()  #384 (line in Coconut source)
        cond.wait(0.05)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_until)  #374 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def interruptible(action: T.Any) -> IO:  #388 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #392 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _with_mask(Unmasked(), action) if (isinstance)(_mask_states.get(_threading.get_ident()), MaskedInterruptible) else unIO(action))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #388 (line in Coconut source)


def _async_raise(thread_ident: int, exc: BaseException) -> None:  #400 (line in Coconut source)
    """Raises exc in another thread (CPython raises an instance of the class it's given, so the class makes exc itself)."""  #401 (line in Coconut source)
    def _coconut_lambda_0(cls, *args, **kwargs):  #402 (line in Coconut source)
        return exc  #402 (line in Coconut source)

    carrier = type(type(exc).__name__, (type(exc),), {"__new__": (_coconut_lambda_0)})  #402 (line in Coconut source)
    _ctypes.pythonapi.PyThreadState_SetAsyncExc(_ctypes.c_ulong(thread_ident), _ctypes.py_object(carrier))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_raise)  #400 (line in Coconut source)


def _throw_to(thread_ident: int, exc: BaseException) -> None:  #406 (line in Coconut source)
    if thread_ident == _threading.get_ident():  #407 (line in Coconut source)
        raise exc  #408 (line in Coconut source)
    with _mask_lock:  #409 (line in Coconut source)
        if (isinstance)(_mask_states.get(thread_ident, Unmasked()), Unmasked):  #410 (line in Coconut source)
            _async_raise(thread_ident, exc)  #411 (line in Coconut source)
        else:  #412 (line in Coconut source)
            _pending.setdefault(thread_ident, []).append(exc)  # NOQA (exceptions waiting for a masked thread)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to)  #406 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO:  #416 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #424 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _throw_to((thread.thread if (hasattr)(thread, "thread") else thread).ident, exc) or ())  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #416 (line in Coconut source)


def assert_(cond: bool, x: T.Any) -> T.Any:  #428 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #431 (line in Coconut source)
    if not cond:  #432 (line in Coconut source)
        raise AssertionError("Assertion failed")  #433 (line in Coconut source)
    return x  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #428 (line in Coconut source)


__all__ = ["SomeException", "IOException", "ArithException", "ArrayException", "AssertionFailed", "StackOverflow", "HeapOverflow", "UserInterrupt", "AsyncException", "ThreadKilled", "displayException", "Handler", "catches", "ErrorCall", "NonTermination", "FixIOException", "Overflow", "Underflow", "LossOfPrecision", "DivideByZero", "Denormal", "RatioZeroDenominator", "IOError", "ioError", "userError", "throw", "throwIO", "evaluate", "catch", "handle", "catchJust", "handleJust", "try_", "tryJust", "bracket", "bracket_", "bracketOnError", "finally_", "onException", "MaskingState", "Unmasked", "MaskedInterruptible", "MaskedUninterruptible", "mask", "mask_", "uninterruptibleMask", "uninterruptibleMask_", "getMaskingState", "interruptible", "throwTo", "assert_"]  #437 (line in Coconut source)
