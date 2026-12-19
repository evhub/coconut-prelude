#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49c96457

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Control/Exception.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception: throwing and catching exceptions in IO.

Haskell picks which exceptions a handler catches from the handler's type;
here, the handler's first parameter's annotation (if any) does the same,
e.g. catch(action, def (e: ZeroDivisionError) => ...) only catches
ZeroDivisionErrors, and unannotated handlers catch any Exception.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
import inspect as _inspect  #11 (line in Coconut source)

from prelude.base.types import ErrorCall  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.types import Left  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.types import Right  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.types import Just  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.io import asIO  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.io import unIO  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.Data.Either import fromExpected  #16 (line in Coconut source)


SomeException = Exception  #19 (line in Coconut source)
IOException = OSError  #20 (line in Coconut source)
ArithException = ArithmeticError  #21 (line in Coconut source)
ArrayException = IndexError  #22 (line in Coconut source)
AssertionFailed = AssertionError  #23 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #26 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #27 (line in Coconut source)
    try:  #28 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #29 (line in Coconut source)
        hints = T.get_type_hints(handler)  #30 (line in Coconut source)
    except Exception:  #31 (line in Coconut source)
        return Exception  #32 (line in Coconut source)
    if not params or params[0] not in hints:  #33 (line in Coconut source)
        return Exception  #34 (line in Coconut source)
    ann = hints[params[0]]  #35 (line in Coconut source)
    args = T.get_args(ann)  #36 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #26 (line in Coconut source)


def throw(exc: BaseException) -> T.NoReturn:  #40 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #43 (line in Coconut source)
    raise exc  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #40 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def throwIO(exc: BaseException) -> IO:  #47 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #50 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: throw(exc))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def evaluate(x: T.Any) -> IO:  #54 (line in Coconut source)
    """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #59 (line in Coconut source)
    return _coconut_tail_call(IO, x if callable(x) else lambda: x)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #54 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def catch(action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #63 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #68 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: safe_call(unIO, action).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #63 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #72 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #75 (line in Coconut source)
    return _coconut_tail_call(catch, action, handler)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #79 (line in Coconut source)
    result = safe_call(unIO, action)  #80 (line in Coconut source)
    if result:  #81 (line in Coconut source)
        return result.result  #82 (line in Coconut source)
    _coconut_match_to_0 = pred(result.error)  #83 (line in Coconut source)
    _coconut_match_check_0 = False  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        b = _coconut_sentinel  #83 (line in Coconut source)
    _coconut_match_temp_0 = Just  #83 (line in Coconut source)
    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #83 (line in Coconut source)
    _coconut_match_check_0 = True  #83 (line in Coconut source)
    if _coconut_match_check_0:  #83 (line in Coconut source)
        _coconut_match_check_0 = False  #83 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #83 (line in Coconut source)
            if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Just)):  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_to_0  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #83 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_2) >= 1:  #83 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_2[0]  #83 (line in Coconut source)
                    _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #83 (line in Coconut source)
                    if _coconut_match_temp_3:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #83 (line in Coconut source)
                    b = _coconut_match_set_name_b  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_match_to_0, Just)):  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_self_match(Just, _coconut_match_to_0)  # type: _coconut.bool  #83 (line in Coconut source)
                _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_check_0 = False  #83 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #83 (line in Coconut source)
                    if _coconut_match_temp_4:  #83 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_to_0  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
                    if _coconut_match_check_0:  #83 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #83 (line in Coconut source)
                            b = _coconut_match_set_name_b  #83 (line in Coconut source)

                if not _coconut_match_check_0:  #83 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #83 (line in Coconut source)
                    if not _coconut_match_temp_4:  #83 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #83 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #83 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #83 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) < 1:  #83 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #83 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #83 (line in Coconut source)
                        if _coconut_match_temp_6 is not _coconut_sentinel:  #83 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_6  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    if _coconut_match_check_0:  #83 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #83 (line in Coconut source)
                            b = _coconut_match_set_name_b  #83 (line in Coconut source)




    if _coconut_match_check_0:  #83 (line in Coconut source)
        return _coconut_tail_call(unIO, handler(b))  #84 (line in Coconut source)
    return _coconut_tail_call(result.unwrap)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #79 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #88 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    """  #91 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _catch_just(pred, action, handler))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #95 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #98 (line in Coconut source)
    return _coconut_tail_call(catchJust, pred, action, handler)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def try_(action: T.Any, exc_type: T.Any=Exception) -> IO:  #102 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is Coconut's safe_call, with the Expected it returns as an Either
    """  #107 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (fromExpected)(safe_call(unIO, action).expect_error(exc_type)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #102 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #111 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #114 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _catch_just(lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #118 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode), hClose, hGetContents)
    """  #122 (line in Coconut source)

    def run() -> T.Any:  #124 (line in Coconut source)
        resource = unIO(acquire)  #125 (line in Coconut source)
        try:  #126 (line in Coconut source)
            return unIO(use(resource))  #127 (line in Coconut source)
        finally:  #128 (line in Coconut source)
            unIO(release(resource))  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #124 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #118 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, action: T.Any) -> IO:  #134 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #137 (line in Coconut source)
    return _coconut_tail_call(bracket, before, lambda _: after, lambda _: action)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #141 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #145 (line in Coconut source)

    def run() -> T.Any:  #147 (line in Coconut source)
        resource = unIO(acquire)  #148 (line in Coconut source)
        try:  #149 (line in Coconut source)
            return unIO(use(resource))  #150 (line in Coconut source)
        except BaseException:  #151 (line in Coconut source)
            unIO(release(resource))  #152 (line in Coconut source)
            raise  #153 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #147 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #141 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def finally_(action: T.Any, finalizer: T.Any) -> IO:  #158 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #161 (line in Coconut source)

    def run() -> T.Any:  #163 (line in Coconut source)
        try:  #164 (line in Coconut source)
            return unIO(action)  #165 (line in Coconut source)
        finally:  #166 (line in Coconut source)
            unIO(finalizer)  #167 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #163 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #158 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def onException(action: T.Any, handler: T.Any) -> IO:  #172 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #176 (line in Coconut source)

    def run() -> T.Any:  #178 (line in Coconut source)
        try:  #179 (line in Coconut source)
            return unIO(action)  #180 (line in Coconut source)
        except BaseException:  #181 (line in Coconut source)
            unIO(handler)  #182 (line in Coconut source)
            raise  #183 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #178 (line in Coconut source)


    return _coconut_tail_call(IO, run)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #172 (line in Coconut source)


def assert_(cond: bool, x: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #191 (line in Coconut source)
    if not cond:  #192 (line in Coconut source)
        raise AssertionError("Assertion failed")  #193 (line in Coconut source)
    return x  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #188 (line in Coconut source)


__all__ = ["SomeException", "IOException", "ArithException", "ArrayException", "AssertionFailed", "ErrorCall", "IOError", "ioError", "userError", "throw", "throwIO", "evaluate", "catch", "handle", "catchJust", "handleJust", "try_", "tryJust", "bracket", "bracket_", "bracketOnError", "finally_", "onException", "assert_"]  #197 (line in Coconut source)
