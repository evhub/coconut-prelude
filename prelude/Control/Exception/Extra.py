#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2c1fa3a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Exception/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception.Extra (the extra package): retrying and ignoring, along with
everything in Control.Exception.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import void  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import errorWithoutStackTrace  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Exception")  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import *  # NOQA (re-exported)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #13 (line in Coconut source)
import prelude.Control.Exception as _Exception  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)

@_coconut_tco  #21 (line in Coconut source)
def retry(n: int, action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #17 (line in Coconut source)
    """
    retry :: Int -> IO a -> IO a
    -- runs action until it doesn't raise, at most n times
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(retryBool)(const(True), n, action)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retry)  #17 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def retryBool(pred: _coconut.typing.Callable[[T.Any], bool], n: int, action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #25 (line in Coconut source)
    """
    retryBool :: Exception e => (e -> Bool) -> Int -> IO a -> IO a
    -- retry, but only for the exceptions that satisfy pred
    """  #29 (line in Coconut source)
    if n <= 0:  #30 (line in Coconut source)
        return _coconut_tail_call_of(error)("Control.Exception.Extra.retry: count must be 1 or more")  #31 (line in Coconut source)
    if n == 1:  #34 (line in Coconut source)
        return action  #34 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #36 (line in Coconut source)
        tryBool(pred, action),  #35 (line in Coconut source)
        _coconut_lambda_partial(either, lambda _: retryBool(pred, n - 1, action), pure))  #36 (line in Coconut source)


# (In the prelude, these catch every exception anyway. In Haskell, they're
#  the versions for SomeException.)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryBool)  #25 (line in Coconut source)


catch_ = catch  #42 (line in Coconut source)
handle_ = handle  #43 (line in Coconut source)
catchJust_ = catchJust  #44 (line in Coconut source)
handleJust_ = handleJust  #45 (line in Coconut source)
tryJust_ = tryJust  #46 (line in Coconut source)


_end: T.Any = sentinel("_end")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def errorIO(msg: str) -> IO[T.Any]:  #52 (line in Coconut source)
    """
    errorIO :: String -> IO a
    -- calls error when it's run
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: error(msg))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIO)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def assertIO(cond: bool) -> IO[Unit]:  #60 (line in Coconut source)
    """
    assertIO :: Bool -> IO ()
    """  #63 (line in Coconut source)
    if cond:  #64 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #64 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(AssertionFailed("Assertion failed"))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertIO)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def ignore(action: IO[T.Any]) -> IO[Unit]:  #67 (line in Coconut source)
    """
    ignore :: IO () -> IO ()
    -- ignores any exception that action raises
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of((catch))(void(action), (lambda _: pure(())))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignore)  #67 (line in Coconut source)


_joined: T.Any = "".join  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def stringException(s: _coconut.typing.Iterable[T.Any]) -> IO[str]:  #78 (line in Coconut source)
    """
    stringException :: String -> IO String
    -- joins some characters (or strings), ending with "<Exception>" if
    --  getting one of them raises
    """  #83 (line in Coconut source)
    def _coconut_where_following_0(step):  #85 (line in Coconut source)
        if step is None or step.error:  #86 (line in Coconut source)
            return None if step is None else ("<Exception>", None)  #87 (line in Coconut source)
        char = safe_call(next, step.result, _end)  #88 (line in Coconut source)
        return (  #89 (line in Coconut source)
            ("<Exception>", None) if char.error  #90 (line in Coconut source)
            else None if char.result is _end  #91 (line in Coconut source)
            else (char.result, step))  #92 (line in Coconut source)



    return _coconut_tail_call_of(IO)(lambda: (_joined)(unfold(_coconut_where_following_0, safe_call(iter, s))))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringException)  #78 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def showException(exc: BaseException) -> IO[str]:  #96 (line in Coconut source)
    """
    showException :: Show e => e -> IO String
    -- shows exc, or gives "<Exception>" if that raises
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of((catch))(IO(lambda: show(exc)), (lambda _: pure("<Exception>")))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showException)  #96 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def tryBool(pred: _coconut.typing.Callable[[T.Any], bool], action: IO[_coconut_typevar_A_2]) -> IO[Either[T.Any, _coconut_typevar_A_2]]:  #104 (line in Coconut source)
    """
    tryBool :: Exception e => (e -> Bool) -> IO a -> IO (Either e a)
    -- try, but only for the exceptions that satisfy pred
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(tryJust)(lambda exc: Just(exc) if pred(exc) else nothing, action)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryBool)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def catchBool(  #112 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #113 (line in Coconut source)
    action: IO[T.Any],  #114 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #115 (line in Coconut source)
    ) -> IO[T.Any]:  #116 (line in Coconut source)
    """
    catchBool :: Exception e => (e -> Bool) -> IO a -> (e -> IO a) -> IO a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(lambda exc: Just(exc) if pred(exc) else nothing, action, handler)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchBool)  #112 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def handleBool(  #123 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #124 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #125 (line in Coconut source)
    action: IO[T.Any]  #126 (line in Coconut source)
    ) -> IO[T.Any]:  #127 (line in Coconut source)
    """
    handleBool :: Exception e => (e -> Bool) -> (e -> IO a) -> IO a -> IO a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(catchBool)(pred, action, handler)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleBool)  #123 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "errorWithoutStackTrace",  #135 (line in Coconut source)
    "retry",  #136 (line in Coconut source)
    "retryBool",  #137 (line in Coconut source)
    "catch_",  #138 (line in Coconut source)
    "handle_",  #139 (line in Coconut source)
    "catchJust_",  #140 (line in Coconut source)
    "handleJust_",  #141 (line in Coconut source)
    "tryJust_",  #142 (line in Coconut source)
    "errorIO",  #143 (line in Coconut source)
    "assertIO",  #144 (line in Coconut source)
    "ignore",  #145 (line in Coconut source)
    "stringException",  #146 (line in Coconut source)
    "showException",  #147 (line in Coconut source)
    "tryBool",  #148 (line in Coconut source)
    "catchBool",  #149 (line in Coconut source)
    "handleBool"]  #150 (line in Coconut source)
__all__.extend(_Exception.__all__)  # NOQA (re-exported; pyright reads this form)  #152 (line in Coconut source)
