#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x605c90c9

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Exception.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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


SomeException = Exception  #17 (line in Coconut source)
IOException = OSError  #18 (line in Coconut source)
ArithException = ArithmeticError  #19 (line in Coconut source)
ArrayException = IndexError  #20 (line in Coconut source)
AssertionFailed = AssertionError  #21 (line in Coconut source)


def _handled_type(handler: T.Callable[..., T.Any]) -> T.Any:  #24 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #25 (line in Coconut source)
    try:  #26 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #27 (line in Coconut source)
        hints = T.get_type_hints(handler)  #28 (line in Coconut source)
    except Exception:  #29 (line in Coconut source)
        return Exception  #30 (line in Coconut source)
    if not params or params[0] not in hints:  #31 (line in Coconut source)
        return Exception  #32 (line in Coconut source)
    ann = hints[params[0]]  #33 (line in Coconut source)
    args = T.get_args(ann)  #34 (line in Coconut source)
    return args if args and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args)) else ann  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #37 (line in Coconut source)

def throw(exc: BaseException) -> T.NoReturn:  #38 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #41 (line in Coconut source)
    raise exc  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #44 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def throwIO(exc: BaseException) -> IO:  #45 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #48 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: throw(exc))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #51 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def evaluate(x: T.Any) -> IO:  #52 (line in Coconut source)
    """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #57 (line in Coconut source)
    return _coconut_tail_call(IO, x if callable(x) else lambda: x)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #60 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def catch(action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #61 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    """  #64 (line in Coconut source)
    exc_type = _handled_type(handler)  #65 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def run() -> T.Any:  #67 (line in Coconut source)
        try:  #68 (line in Coconut source)
            return unIO(action)  #69 (line in Coconut source)
        except exc_type as err:  #70 (line in Coconut source)
            return _coconut_tail_call(unIO, handler(err))  #71 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #72 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #75 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #76 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #79 (line in Coconut source)
    return _coconut_tail_call(catch, action, handler)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #82 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #83 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    """  #86 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def run() -> T.Any:  #88 (line in Coconut source)
        try:  #89 (line in Coconut source)
            return unIO(action)  #90 (line in Coconut source)
        except Exception as err:  #91 (line in Coconut source)
            _coconut_match_to_0 = pred(err)  #92 (line in Coconut source)
            _coconut_match_check_0 = False  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                b = _coconut_sentinel  #92 (line in Coconut source)
            _coconut_match_temp_1 = Just  #92 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #92 (line in Coconut source)
            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_check_0 = False  #92 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #92 (line in Coconut source)
                    if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Just)) and (_coconut.len(_coconut_match_to_0) >= 1):  #92 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_to_0[0]  #92 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.len(_coconut_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 1  #92 (line in Coconut source)
                        if _coconut_match_temp_2:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                    if _coconut_match_check_0:  #92 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #92 (line in Coconut source)
                            b = _coconut_match_set_name_b  #92 (line in Coconut source)

                if not _coconut_match_check_0:  #92 (line in Coconut source)
                    if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Just)):  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
                    if _coconut_match_check_0:  #92 (line in Coconut source)
                        _coconut_match_check_0 = False  #92 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #92 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #92 (line in Coconut source)
                            if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #92 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_to_0  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                            if _coconut_match_check_0:  #92 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #92 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #92 (line in Coconut source)

                        if not _coconut_match_check_0:  #92 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #92 (line in Coconut source)
                            if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #92 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #92 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #92 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #92 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_3) < 1:  #92 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #92 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #92 (line in Coconut source)
                                if _coconut_match_temp_4 is not _coconut_sentinel:  #92 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_4  #92 (line in Coconut source)
                                    _coconut_match_check_0 = True  #92 (line in Coconut source)
                            if _coconut_match_check_0:  #92 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #92 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #92 (line in Coconut source)




            if _coconut_match_check_0:  #92 (line in Coconut source)
                return _coconut_tail_call(unIO, handler(b))  #93 (line in Coconut source)
            raise  #94 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #95 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #98 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #99 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #102 (line in Coconut source)
    return _coconut_tail_call(catchJust, pred, action, handler)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #105 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def try_(action: T.Any, exc_type: T.Any=Exception) -> IO:  #106 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception)
    """  #110 (line in Coconut source)

    @_coconut_tco  #112 (line in Coconut source)
    def run() -> T.Any:  #112 (line in Coconut source)
        try:  #113 (line in Coconut source)
            return Right(unIO(action))  #114 (line in Coconut source)
        except exc_type as err:  #115 (line in Coconut source)
            return _coconut_tail_call(Left, err)  #116 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #117 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #120 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> IO:  #121 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #124 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def run() -> T.Any:  #126 (line in Coconut source)
        try:  #127 (line in Coconut source)
            return Right(unIO(action))  #128 (line in Coconut source)
        except Exception as err:  #129 (line in Coconut source)
            _coconut_match_to_1 = pred(err)  #130 (line in Coconut source)
            _coconut_match_check_1 = False  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                b = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_temp_6 = Just  #130 (line in Coconut source)
            _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_6, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_6)  #130 (line in Coconut source)
            _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                _coconut_match_check_1 = False  #130 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #130 (line in Coconut source)
                    if (_coconut_match_temp_5) and (_coconut.isinstance(_coconut_match_to_1, Just)) and (_coconut.len(_coconut_match_to_1) >= 1):  #130 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_to_1[0]  #130 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.len(_coconut_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_to_1[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_to_1) == 1  #130 (line in Coconut source)
                        if _coconut_match_temp_7:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                    if _coconut_match_check_1:  #130 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #130 (line in Coconut source)
                            b = _coconut_match_set_name_b  #130 (line in Coconut source)

                if not _coconut_match_check_1:  #130 (line in Coconut source)
                    if (not _coconut_match_temp_5) and (_coconut.isinstance(_coconut_match_to_1, Just)):  #130 (line in Coconut source)
                        _coconut_match_check_1 = True  #130 (line in Coconut source)
                    if _coconut_match_check_1:  #130 (line in Coconut source)
                        _coconut_match_check_1 = False  #130 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #130 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #130 (line in Coconut source)
                            if _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #130 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_to_1  #130 (line in Coconut source)
                                _coconut_match_check_1 = True  #130 (line in Coconut source)
                            if _coconut_match_check_1:  #130 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #130 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #130 (line in Coconut source)

                        if not _coconut_match_check_1:  #130 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #130 (line in Coconut source)
                            if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #130 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #130 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #130 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #130 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_8) < 1:  #130 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #130 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_8[0], _coconut_sentinel)  #130 (line in Coconut source)
                                if _coconut_match_temp_9 is not _coconut_sentinel:  #130 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_9  #130 (line in Coconut source)
                                    _coconut_match_check_1 = True  #130 (line in Coconut source)
                            if _coconut_match_check_1:  #130 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #130 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #130 (line in Coconut source)




            if _coconut_match_check_1:  #130 (line in Coconut source)
                return _coconut_tail_call(Left, b)  #131 (line in Coconut source)
            raise  #132 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #133 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #136 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def bracket(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #137 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode), hClose, hGetContents)
    """  #141 (line in Coconut source)

    def run() -> T.Any:  #143 (line in Coconut source)
        resource = unIO(acquire)  #144 (line in Coconut source)
        try:  #145 (line in Coconut source)
            return unIO(use(resource))  #146 (line in Coconut source)
        finally:  #147 (line in Coconut source)
            unIO(release(resource))  #148 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #149 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #152 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, action: T.Any) -> IO:  #153 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #156 (line in Coconut source)
    return _coconut_tail_call(bracket, before, lambda _: after, lambda _: action)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #159 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def bracketOnError(acquire: T.Any, release: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #160 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #164 (line in Coconut source)

    def run() -> T.Any:  #166 (line in Coconut source)
        resource = unIO(acquire)  #167 (line in Coconut source)
        try:  #168 (line in Coconut source)
            return unIO(use(resource))  #169 (line in Coconut source)
        except BaseException:  #170 (line in Coconut source)
            unIO(release(resource))  #171 (line in Coconut source)
            raise  #172 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #173 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #176 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def finally_(action: T.Any, finalizer: T.Any) -> IO:  #177 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #180 (line in Coconut source)

    def run() -> T.Any:  #182 (line in Coconut source)
        try:  #183 (line in Coconut source)
            return unIO(action)  #184 (line in Coconut source)
        finally:  #185 (line in Coconut source)
            unIO(finalizer)  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #187 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #190 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def onException(action: T.Any, handler: T.Any) -> IO:  #191 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #195 (line in Coconut source)

    def run() -> T.Any:  #197 (line in Coconut source)
        try:  #198 (line in Coconut source)
            return unIO(action)  #199 (line in Coconut source)
        except BaseException:  #200 (line in Coconut source)
            unIO(handler)  #201 (line in Coconut source)
            raise  #202 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"T": lambda: T})  #203 (line in Coconut source)

    return _coconut_tail_call(IO, run)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #206 (line in Coconut source)

def assert_(cond: bool, x: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #210 (line in Coconut source)
    if not cond:  #211 (line in Coconut source)
        raise AssertionError("Assertion failed")  #212 (line in Coconut source)
    return x  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #215 (line in Coconut source)

__all__ = ["SomeException", "IOException", "ArithException", "ArrayException", "AssertionFailed", "ErrorCall", "IOError", "ioError", "userError", "throw", "throwIO", "evaluate", "catch", "handle", "catchJust", "handleJust", "try_", "tryJust", "bracket", "bracket_", "bracketOnError", "finally_", "onException", "assert_"]  #216 (line in Coconut source)
