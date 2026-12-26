#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4cbc26b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/Environment/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Environment: the program's arguments and environment variables.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import os as _os  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)


#: getArgs :: IO [String]
getArgs: IO[_coconut.typing.Sequence[str]] = IO(lambda: _sys.argv[1:])  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)

#: getProgName :: IO String
getProgName: IO[str] = IO(lambda: _os.path.basename(_sys.argv[0]) if _sys.argv else "")  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)

#: getEnvironment :: IO [(String, String)]
getEnvironment: IO[T.List[(_coconut.typing.Tuple[str, str])]] = IO(lambda: list(_os.environ.items()))  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def lookupEnv(name: str) -> IO[Maybe[str]]:  #23 (line in Coconut source)
    """
    lookupEnv :: String -> IO (Maybe String)
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(_os.environ[name]) if name in _os.environ else nothing)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEnv)  #23 (line in Coconut source)


def _get_env(name: str) -> str:  #30 (line in Coconut source)
    if name not in _os.environ:  #31 (line in Coconut source)
        raise OSError(name + ": getEnv: does not exist (no environment variable)")  #32 (line in Coconut source)
    return _os.environ[name]  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_env)  #30 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def getEnv(name: str) -> IO[str]:  #36 (line in Coconut source)
    """
    getEnv :: String -> IO String
    -- raises an IOError if the variable isn't set
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_env(name))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getEnv)  #36 (line in Coconut source)


def _set_env(name: str, value: str) -> (_coconut.typing.Tuple[()]):  #44 (line in Coconut source)
    if value:  #45 (line in Coconut source)
        _os.environ[name] = value  # NOQA (setting the environment is the point)  #46 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _os.environ.pop(name, None)  # NOQA (unsetting the environment is the point)  #48 (line in Coconut source)
    return ()  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_env)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def setEnv(name: str, value: str) -> IO[Unit]:  #52 (line in Coconut source)
    """
    setEnv :: String -> String -> IO ()
    -- as in Haskell, setting a variable to "" unsets it
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_env(name, value))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnv)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def unsetEnv(name: str) -> IO[Unit]:  #60 (line in Coconut source)
    """
    unsetEnv :: String -> IO ()
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _set_env(name, ""))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsetEnv)  #60 (line in Coconut source)


def _with_args(args: T.List[str], action: T.Any) -> T.Any:  #67 (line in Coconut source)
    old_argv = _sys.argv  #68 (line in Coconut source)
    _sys.argv = [old_argv[0] if old_argv else "",] + list(args)  # NOQA (temporarily replacing argv)  #69 (line in Coconut source)
    try:  #70 (line in Coconut source)
        return unIO(action)  #71 (line in Coconut source)
    finally:  #72 (line in Coconut source)
        _sys.argv = old_argv  # NOQA (restoring argv)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_args)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def withArgs(args: T.List[str], action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #76 (line in Coconut source)
    """
    withArgs :: [String] -> IO a -> IO a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _with_args(args, action))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArgs)  #76 (line in Coconut source)


def _with_prog_name(name: str, action: T.Any) -> T.Any:  #83 (line in Coconut source)
    old_argv = _sys.argv  #84 (line in Coconut source)
    _sys.argv = [name,] + old_argv[1:]  # NOQA (temporarily replacing argv)  #85 (line in Coconut source)
    try:  #86 (line in Coconut source)
        return unIO(action)  #87 (line in Coconut source)
    finally:  #88 (line in Coconut source)
        _sys.argv = old_argv  # NOQA (restoring argv)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_prog_name)  #83 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def withProgName(name: str, action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #92 (line in Coconut source)
    """
    withProgName :: String -> IO a -> IO a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _with_prog_name(name, action))  #96 (line in Coconut source)


#: getExecutablePath :: IO FilePath
#: -- the Python interpreter
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProgName)  #92 (line in Coconut source)


getExecutablePath: IO[str] = IO(lambda: _sys.executable)  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: executablePath :: Maybe (IO (Maybe FilePath))
#: -- Just(an action that gives the path, or Nothing if Python doesn't know it)
executablePath: Maybe[IO[Maybe[str]]] = Just(  #105 (line in Coconut source)
    IO(lambda: Just(_sys.executable) if _sys.executable else nothing))  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


__all__ = [  #110 (line in Coconut source)
    "getArgs",  #111 (line in Coconut source)
    "getProgName",  #112 (line in Coconut source)
    "getEnvironment",  #113 (line in Coconut source)
    "lookupEnv",  #114 (line in Coconut source)
    "getEnv",  #115 (line in Coconut source)
    "setEnv",  #116 (line in Coconut source)
    "unsetEnv",  #117 (line in Coconut source)
    "withArgs",  #118 (line in Coconut source)
    "withProgName",  #119 (line in Coconut source)
    "executablePath",  #120 (line in Coconut source)
    "getExecutablePath"]  #121 (line in Coconut source)
