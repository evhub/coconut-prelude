#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c460b6c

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

from prelude.base.types import ErrorCall  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.base.types import Left  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.base.types import Right  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.base.types import Just  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import seqM  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.Data.Either import fromExpected  #28 (line in Coconut source)


SomeException = Exception  #31 (line in Coconut source)
IOException = OSError  #32 (line in Coconut source)
ArithException = ArithmeticError  #33 (line in Coconut source)
ArrayException = IndexError  #34 (line in Coconut source)
AssertionFailed = AssertionError  #35 (line in Coconut source)
StackOverflow = RecursionError  #36 (line in Coconut source)
HeapOverflow = MemoryError  #37 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #38 (line in Coconut source)


class AsyncException(BaseException):  #41 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #46 (line in Coconut source)


class ThreadKilled(AsyncException):  #49 (line in Coconut source)
    """The exception killThread throws to a thread."""  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #53 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #57 (line in Coconut source)
    if (hasattr)(exc, "__displayException__"):  # type: ignore  #58 (line in Coconut source)
        return _coconut_tail_call(exc.__displayException__)  # type: ignore  #58 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #53 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #61 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #62 (line in Coconut source)
    try:  #63 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #64 (line in Coconut source)
        hints = T.get_type_hints(handler)  #65 (line in Coconut source)
    except Exception:  #66 (line in Coconut source)
        return Exception  #67 (line in Coconut source)
    if not params or params[0] not in hints:  #68 (line in Coconut source)
        return Exception  #69 (line in Coconut source)
    ann = hints[params[0]]  #70 (line in Coconut source)
    args = T.get_args(ann)  #71 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #61 (line in Coconut source)


def throw(exc: BaseException) -> T.NoReturn:  #75 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #78 (line in Coconut source)
    raise exc  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def throwIO(exc: BaseException) -> IO:  #82 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #85 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: throw(exc))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def evaluate(x: T.Any) -> IO:  #89 (line in Coconut source)
    """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #94 (line in Coconut source)
    return _coconut_tail_call(IO, x if callable(x) else lambda: x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #89 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #98 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #104 (line in Coconut source)
    try:  #105 (line in Coconut source)
        return Expected(unIO(action))  #106 (line in Coconut source)
    except BaseException as err:  #107 (line in Coconut source)
        return _coconut_tail_call(Expected, error=err)  # type: ignore  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #98 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def catch(action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #111 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #116 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _attempt(action).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #111 (line in Coconut source)


class Handler(_coconut.typing.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #120 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #125 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('handler',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def catches(action: T.Any, handlers: _coconut.typing.Iterable[Handler]) -> IO:  #128 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #132 (line in Coconut source)
    hs = tuple(handlers)  #133 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _attempt(action).handle(BaseException, lambda e: _first_handler(hs, e)).unwrap())  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #128 (line in Coconut source)


def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> T.Any:  #137 (line in Coconut source)
    for _coconut_match_to_0 in handlers:  #138 (line in Coconut source)
        _coconut_match_check_0 = False  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            h = _coconut_sentinel  #138 (line in Coconut source)
        _coconut_match_temp_0 = Handler  #138 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #138 (line in Coconut source)
        _coconut_match_check_0 = True  #138 (line in Coconut source)
        if _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_check_0 = False  #138 (line in Coconut source)
            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #138 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Handler)):  #138 (line in Coconut source)
                    if TYPE_CHECKING:  #138 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_to_0  #138 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #138 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #138 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_2[0]  #138 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #138 (line in Coconut source)
                        if _coconut_match_temp_3:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    if _coconut_match_set_name_h is not _coconut_sentinel:  #138 (line in Coconut source)
                        h = _coconut_match_set_name_h  #138 (line in Coconut source)

            if not _coconut_match_check_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Handler)):  #138 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(Handler, _coconut_match_to_0)  # type: _coconut.bool  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    _coconut_match_check_0 = False  #138 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #138 (line in Coconut source)
                        if _coconut_match_temp_4:  #138 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_to_0  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                        if _coconut_match_check_0:  #138 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #138 (line in Coconut source)
                                h = _coconut_match_set_name_h  #138 (line in Coconut source)

                    if not _coconut_match_check_0:  #138 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #138 (line in Coconut source)
                        if not _coconut_match_temp_4:  #138 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(Handler, '__match_args__', ())  # type: _coconut.typing.Any  #138 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #138 (line in Coconut source)
                                raise _coconut.TypeError("Handler.__match_args__ must be a tuple")  #138 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #138 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Handler' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #138 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #138 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #138 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_6  #138 (line in Coconut source)
                                _coconut_match_check_0 = True  #138 (line in Coconut source)
                        if _coconut_match_check_0:  #138 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #138 (line in Coconut source)
                                h = _coconut_match_set_name_h  #138 (line in Coconut source)





        if _coconut_match_check_0 is False:  #138 (line in Coconut source)
            raise _coconut_MatchError('for Handler(h) in handlers:', _coconut_match_to_0)  #138 (line in Coconut source)


        if (isinstance)(exc, _handled_type(h)):  #139 (line in Coconut source)
            return unIO(h(exc))  #140 (line in Coconut source)

    raise exc  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #144 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #147 (line in Coconut source)
    return _coconut_tail_call(catch, action, handler)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #151 (line in Coconut source)
    result = _attempt(action)  #152 (line in Coconut source)
    if result:  #153 (line in Coconut source)
        return result.result  #154 (line in Coconut source)
    _coconut_match_to_1 = pred(result.error)  #155 (line in Coconut source)
    _coconut_match_check_1 = False  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        b = _coconut_sentinel  #155 (line in Coconut source)
    _coconut_match_temp_7 = Just  #155 (line in Coconut source)
    _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #155 (line in Coconut source)
    _coconut_match_check_1 = True  #155 (line in Coconut source)
    if _coconut_match_check_1:  #155 (line in Coconut source)
        _coconut_match_check_1 = False  #155 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #155 (line in Coconut source)
            if (_coconut_match_temp_8) and (_coconut.isinstance(_coconut_match_to_1, Just)):  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_to_1  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_to_1, _coconut_all_fields)  #155 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_9) >= 1:  #155 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_9[0]  #155 (line in Coconut source)
                    _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #155 (line in Coconut source)
                    if _coconut_match_temp_10:  #155 (line in Coconut source)
                        _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #155 (line in Coconut source)
                    b = _coconut_match_set_name_b  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            if (not _coconut_match_temp_8) and (_coconut.isinstance(_coconut_match_to_1, Just)):  #155 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_self_match(Just, _coconut_match_to_1)  # type: _coconut.bool  #155 (line in Coconut source)
                _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                _coconut_match_check_1 = False  #155 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #155 (line in Coconut source)
                    if _coconut_match_temp_11:  #155 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_to_1  #155 (line in Coconut source)
                        _coconut_match_check_1 = True  #155 (line in Coconut source)
                    if _coconut_match_check_1:  #155 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #155 (line in Coconut source)
                            b = _coconut_match_set_name_b  #155 (line in Coconut source)

                if not _coconut_match_check_1:  #155 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #155 (line in Coconut source)
                    if not _coconut_match_temp_11:  #155 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #155 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #155 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_12) < 1:  #155 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #155 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_12[0], _coconut_sentinel)  #155 (line in Coconut source)
                        if _coconut_match_temp_13 is not _coconut_sentinel:  #155 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_13  #155 (line in Coconut source)
                            _coconut_match_check_1 = True  #155 (line in Coconut source)
                    if _coconut_match_check_1:  #155 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #155 (line in Coconut source)
                            b = _coconut_match_set_name_b  #155 (line in Coconut source)




    if _coconut_match_check_1:  #155 (line in Coconut source)
        return _coconut_tail_call(unIO, handler(b))  #156 (line in Coconut source)
    return _coconut_tail_call(result.unwrap)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #151 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #160 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #165 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _catch_just(pred, action, handler))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #160 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #169 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #172 (line in Coconut source)
    return _coconut_tail_call(catchJust, pred, action, handler)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def try_(action: T.Any, exc_type: T.Any=Exception) -> IO:  #176 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #182 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (fromExpected)(_attempt(action).expect_error(exc_type)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #176 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #186 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #189 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _catch_just(lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #193 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #199 (line in Coconut source)
    return _coconut_tail_call(mask, lambda restore: ((bind)(acquire, (lambda resource: (bind)(onException(restore(use(resource)), release(resource)), (lambda result: (seqM)(release(resource), pure(result))))))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #193 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, action: T.Any) -> IO:  #208 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #211 (line in Coconut source)
    return _coconut_tail_call(bracket, before, lambda _: after, lambda _: action)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #215 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #219 (line in Coconut source)
    return _coconut_tail_call(mask, lambda restore: (bind)(acquire, (lambda resource: onException(restore(use(resource)), release(resource)))))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def finally_(action: T.Any, finalizer: T.Any) -> IO:  #223 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #226 (line in Coconut source)
    return _coconut_tail_call(mask, lambda restore: (bind)(onException(restore(action), finalizer), (lambda result: (seqM)(finalizer, pure(result)))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def onException(action: T.Any, handler: T.Any) -> IO:  #230 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #234 (line in Coconut source)

    def run() -> T.Any:  #236 (line in Coconut source)
        try:  #237 (line in Coconut source)
            return unIO(action)  #238 (line in Coconut source)
        except BaseException:  #239 (line in Coconut source)
            unIO(handler)  #240 (line in Coconut source)
            raise  #241 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #236 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #243 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #230 (line in Coconut source)


class _coconut_union_MaskingState(_coconut.union_base):  #249 (line in Coconut source)
    """
    data MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible
    """  #252 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut_union_variants = ('Unmasked', 'MaskedInterruptible', 'MaskedUninterruptible')  #249 (line in Coconut source)
_coconut_union_MaskingState.__name__ = _coconut_union_MaskingState.__qualname__ = _coconut_py_str('MaskingState')  #249 (line in Coconut source)
class Unmasked(_coconut_union_MaskingState, _coconut.collections.namedtuple("Unmasked", ()), _coconut.union_variant):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ()  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

class MaskedInterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedInterruptible", ()), _coconut.union_variant):  #254 (line in Coconut source)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ()  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)

class MaskedUninterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedUninterruptible", ()), _coconut.union_variant):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ()  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)



if TYPE_CHECKING:  #249 (line in Coconut source)
    MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    MaskingState = _coconut_union_MaskingState  #249 (line in Coconut source)

_mask_lock = _threading.Lock()  #258 (line in Coconut source)
#: each thread's masking state, by thread ident (absent means Unmasked)
_mask_states: T.Dict[int, MaskingState] = {}  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)
#: the exceptions thrown to each masked thread, waiting for it to unmask
_pending: T.Dict[int, T.List[BaseException]] = {}  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


def _swap_mask(state: MaskingState) -> MaskingState:  #265 (line in Coconut source)
    """Sets this thread's masking state and returns the old one; unmasking raises the first exception thrown to the thread while it was masked."""  #266 (line in Coconut source)
    me = _threading.get_ident()  #267 (line in Coconut source)
    with _mask_lock:  #268 (line in Coconut source)
        old = _mask_states.get(me, Unmasked())  #269 (line in Coconut source)
        _mask_states[me] = state  # NOQA (per-thread masking state)  #270 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(state, Unmasked) else []  # NOQA (per-thread masking state)  #271 (line in Coconut source)
    if thrown:  #272 (line in Coconut source)
        raise thrown[0]  #273 (line in Coconut source)
    return old  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap_mask)  #265 (line in Coconut source)


def _with_mask(state: MaskingState, action: T.Any) -> T.Any:  #277 (line in Coconut source)
    old = _swap_mask(state)  #278 (line in Coconut source)
    try:  #279 (line in Coconut source)
        return unIO(action)  #280 (line in Coconut source)
    finally:  #281 (line in Coconut source)
        _swap_mask(old)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mask)  #277 (line in Coconut source)


if TYPE_CHECKING:  #285 (line in Coconut source)
    def _stronger(old: MaskingState, state: MaskingState) -> MaskingState:  #285 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #285 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    @_coconut_mark_as_match  #285 (line in Coconut source)
    def _stronger(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #285 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #285 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #285 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #285 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #285 (line in Coconut source)
        if not _coconut_match_check_2:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #288 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_sentinel  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                old = _coconut_sentinel  #288 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("old" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("old")  #288 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_14  #288 (line in Coconut source)
                _coconut_match_temp_15 = MaskedUninterruptible  #288 (line in Coconut source)
                _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_2 = True  #288 (line in Coconut source)
            if _coconut_match_check_2:  #288 (line in Coconut source)
                _coconut_match_check_2 = False  #288 (line in Coconut source)
                if not _coconut_match_check_2:  #288 (line in Coconut source)
                    if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_temp_14, MaskedUninterruptible)):  #288 (line in Coconut source)
                        _coconut_match_temp_17 = (_coconut_tuple_len(_coconut_match_temp_14) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_14, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_14) <= _coconut.len(_coconut.getattr(_coconut_match_temp_14, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_14, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_14, i) == _coconut.getattr(_coconut_match_temp_14, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_14, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_14, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_14) == 0  #288 (line in Coconut source)
                        if _coconut_match_temp_17:  #288 (line in Coconut source)
                            _coconut_match_check_2 = True  #288 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #288 (line in Coconut source)
                    if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_match_temp_14, MaskedUninterruptible)):  #288 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_self_match(MaskedUninterruptible, _coconut_match_temp_14)  # type: _coconut.bool  #288 (line in Coconut source)
                        _coconut_match_check_2 = True  #288 (line in Coconut source)
                    if _coconut_match_check_2:  #288 (line in Coconut source)
                        _coconut_match_check_2 = False  #288 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #288 (line in Coconut source)
                            if _coconut_match_temp_18:  #288 (line in Coconut source)
                                _coconut_match_check_2 = True  #288 (line in Coconut source)

                        if not _coconut_match_check_2:  #288 (line in Coconut source)
                            if not _coconut_match_temp_18:  #288 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(MaskedUninterruptible, '__match_args__', ())  # type: _coconut.typing.Any  #288 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #288 (line in Coconut source)
                                    raise _coconut.TypeError("MaskedUninterruptible.__match_args__ must be a tuple")  #288 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 0:  #288 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'MaskedUninterruptible' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #288 (line in Coconut source)
                                _coconut_match_check_2 = True  #288 (line in Coconut source)




            if _coconut_match_check_2:  #288 (line in Coconut source)
                if _coconut_match_set_name_old is not _coconut_sentinel:  #288 (line in Coconut source)
                    old = _coconut_match_set_name_old  #288 (line in Coconut source)

            if _coconut_match_check_2:  #288 (line in Coconut source)

                    return old  #288 (line in Coconut source)

        if not _coconut_match_check_2:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #289 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                state = _coconut_sentinel  #289 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("state" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("state")  #289 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_20  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_2 = True  #289 (line in Coconut source)
            if _coconut_match_check_2:  #289 (line in Coconut source)
                if _coconut_match_set_name_state is not _coconut_sentinel:  #289 (line in Coconut source)
                    state = _coconut_match_set_name_state  #289 (line in Coconut source)

            if _coconut_match_check_2:  #289 (line in Coconut source)

                    return state  #289 (line in Coconut source)



        if _coconut_match_check_2 is False:  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stronger:', _coconut_match_args)  #285 (line in Coconut source)




@_coconut_tco  #292 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #292 (line in Coconut source)
    def run() -> T.Any:  #293 (line in Coconut source)
        old = _swap_mask(_stronger(_mask_states.get(_threading.get_ident(), Unmasked()), state))  #294 (line in Coconut source)
        try:  #295 (line in Coconut source)
            return unIO(body(lambda action: IO(lambda: _with_mask(old, action))))  #296 (line in Coconut source)
        finally:  #297 (line in Coconut source)
            _swap_mask(old)  #298 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #293 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #292 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #303 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #308 (line in Coconut source)
    return _coconut_tail_call(_masking, MaskedInterruptible(), body)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #303 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def mask_(action: T.Any) -> IO:  #312 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #315 (line in Coconut source)
    return _coconut_tail_call(mask, lambda _: action)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], T.Any]) -> IO:  #319 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- the same as mask here, since no operation is interruptible, except
    --  that getMaskingState reports it
    """  #324 (line in Coconut source)
    return _coconut_tail_call(_masking, MaskedUninterruptible(), body)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #319 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def uninterruptibleMask_(action: T.Any) -> IO:  #328 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #331 (line in Coconut source)
    return _coconut_tail_call(uninterruptibleMask, lambda _: action)  #332 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #328 (line in Coconut source)


getMaskingState: IO = IO(lambda: _mask_states.get(_threading.get_ident(), Unmasked()))  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)


def _interruptible_point() -> None:  #339 (line in Coconut source)
    """Raises the first exception thrown to this thread if it's masked interruptibly (an unmasked thread gets them at once anyway)."""  #340 (line in Coconut source)
    me = _threading.get_ident()  #341 (line in Coconut source)
    with _mask_lock:  #342 (line in Coconut source)
        thrown = _pending.pop(me, []) if (isinstance)(_mask_states.get(me), MaskedInterruptible) else []  # NOQA (per-thread masking state)  #343 (line in Coconut source)
    if thrown:  #344 (line in Coconut source)
        raise thrown[0]  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible_point)  #339 (line in Coconut source)


def _wait_until(cond: _threading.Condition, ready: _coconut.typing.Callable[[], bool]) -> None:  #348 (line in Coconut source)
    """
    Waits on cond (which the caller holds) until ready(), as an
    interruptible operation: as in GHC, exceptions thrown to the thread
    arrive while it waits, even inside mask (but not uninterruptibleMask),
    so a thread blocked on an MVar or in atomically can be killed. It waits
    in short steps, since Python only delivers an asynchronous exception
    between bytecodes.
    """  #356 (line in Coconut source)
    while not ready():  #357 (line in Coconut source)
        _interruptible_point()  #358 (line in Coconut source)
        cond.wait(0.05)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_until)  #348 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def interruptible(action: T.Any) -> IO:  #362 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #366 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _with_mask(Unmasked(), action) if (isinstance)(_mask_states.get(_threading.get_ident()), MaskedInterruptible) else unIO(action))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #362 (line in Coconut source)


def _async_raise(thread_ident: int, exc: BaseException) -> None:  #374 (line in Coconut source)
    """Raises exc in another thread (CPython raises an instance of the class it's given, so the class makes exc itself)."""  #375 (line in Coconut source)
    def _coconut_lambda_0(cls, *args, **kwargs):  #376 (line in Coconut source)
        return exc  #376 (line in Coconut source)

    carrier = type(type(exc).__name__, (type(exc),), {"__new__": (_coconut_lambda_0)})  #376 (line in Coconut source)
    _ctypes.pythonapi.PyThreadState_SetAsyncExc(_ctypes.c_ulong(thread_ident), _ctypes.py_object(carrier))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_raise)  #374 (line in Coconut source)


def _throw_to(thread_ident: int, exc: BaseException) -> None:  #380 (line in Coconut source)
    if thread_ident == _threading.get_ident():  #381 (line in Coconut source)
        raise exc  #382 (line in Coconut source)
    with _mask_lock:  #383 (line in Coconut source)
        if (isinstance)(_mask_states.get(thread_ident, Unmasked()), Unmasked):  #384 (line in Coconut source)
            _async_raise(thread_ident, exc)  #385 (line in Coconut source)
        else:  #386 (line in Coconut source)
            _pending.setdefault(thread_ident, []).append(exc)  # NOQA (exceptions waiting for a masked thread)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to)  #380 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO:  #390 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #398 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _throw_to((thread.thread if (hasattr)(thread, "thread") else thread).ident, exc) or ())  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #390 (line in Coconut source)


def assert_(cond: bool, x: T.Any) -> T.Any:  #402 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #405 (line in Coconut source)
    if not cond:  #406 (line in Coconut source)
        raise AssertionError("Assertion failed")  #407 (line in Coconut source)
    return x  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #402 (line in Coconut source)


__all__ = ["SomeException", "IOException", "ArithException", "ArrayException", "AssertionFailed", "StackOverflow", "HeapOverflow", "UserInterrupt", "AsyncException", "ThreadKilled", "displayException", "Handler", "catches", "ErrorCall", "IOError", "ioError", "userError", "throw", "throwIO", "evaluate", "catch", "handle", "catchJust", "handleJust", "try_", "tryJust", "bracket", "bracket_", "bracketOnError", "finally_", "onException", "MaskingState", "Unmasked", "MaskedInterruptible", "MaskedUninterruptible", "mask", "mask_", "uninterruptibleMask", "uninterruptibleMask_", "getMaskingState", "interruptible", "throwTo", "assert_"]  #411 (line in Coconut source)
