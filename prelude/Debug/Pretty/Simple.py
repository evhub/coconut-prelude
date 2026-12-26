#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23f66bc8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Debug/Pretty/Simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Debug.Pretty.Simple (from the pretty-simple package): Debug.Trace's functions,
whose messages are laid out as pPrint does it, in color if stderr is a
terminal.

    pTraceShow(settings, start(settings))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Debug.Trace import trace  #15 (line in Coconut source)
from prelude.Debug.Trace import traceEvent  #15 (line in Coconut source)
from prelude.Debug.Trace import traceEventIO  #15 (line in Coconut source)
from prelude.Debug.Trace import traceIO  #15 (line in Coconut source)
from prelude.Debug.Trace import traceMarker  #15 (line in Coconut source)
from prelude.Debug.Trace import traceMarkerIO  #15 (line in Coconut source)
from prelude.Debug.Trace import traceStack  #15 (line in Coconut source)
from prelude.System.IO import stderr  #24 (line in Coconut source)
from prelude.Text.Pretty.Simple import CheckColor  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import CheckColorTty  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import NoCheckColor  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import OutputOptions  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import defaultOutputOptionsDarkBg  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import defaultOutputOptionsNoColor  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import hCheckTTY  #25 (line in Coconut source)
from prelude.Text.Pretty.Simple import pStringOpt  #25 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _laid_out(check: CheckColorTty, opts: OutputOptions, msg: str) -> str:  #37 (line in Coconut source)
    return _coconut_tail_call_of(pStringOpt)(unIO(hCheckTTY(check, stderr, opts)), msg)  #38 (line in Coconut source)


# With options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_laid_out)  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def pTraceOpt(check: CheckColorTty, opts: OutputOptions, msg: str, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #44 (line in Coconut source)
    """
    pTraceOpt :: CheckColorTty -> OutputOptions -> String -> a -> a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(trace)(_laid_out(check, opts, msg), x)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceOpt)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def pTraceIdOpt(check: CheckColorTty, opts: OutputOptions, msg: str) -> str:  #51 (line in Coconut source)
    """
    pTraceIdOpt :: CheckColorTty -> OutputOptions -> String -> String
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(pTraceOpt)(check, opts, msg, msg)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceIdOpt)  #51 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def pTraceShowOpt(check: CheckColorTty, opts: OutputOptions, obj: T.Any, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #58 (line in Coconut source)
    """
    pTraceShowOpt :: Show a => CheckColorTty -> OutputOptions -> a -> b -> b
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(pTraceOpt)(check, opts, show(obj), x)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceShowOpt)  #58 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def pTraceShowIdOpt(check: CheckColorTty, opts: OutputOptions, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #65 (line in Coconut source)
    """
    pTraceShowIdOpt :: Show a => CheckColorTty -> OutputOptions -> a -> a
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(pTraceShowOpt)(check, opts, x, x)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceShowIdOpt)  #65 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def pTraceWithOpt(  #72 (line in Coconut source)
    check: CheckColorTty,  #73 (line in Coconut source)
    opts: OutputOptions,  #74 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_3], str],  #75 (line in Coconut source)
    x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #76 (line in Coconut source)
    """
    pTraceWithOpt :: CheckColorTty -> OutputOptions -> (a -> String) -> a -> a
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(pTraceOpt)(check, opts, func(x), x)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceWithOpt)  #72 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def pTraceShowWithOpt(  #84 (line in Coconut source)
    check: CheckColorTty,  #85 (line in Coconut source)
    opts: OutputOptions,  #86 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any],  #87 (line in Coconut source)
    x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #88 (line in Coconut source)
    """
    pTraceShowWithOpt :: Show b => CheckColorTty -> OutputOptions -> (a -> b) -> a -> a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(pTraceShowOpt)(check, opts, func(x), x)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceShowWithOpt)  #84 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def pTraceOptM(check: CheckColorTty, opts: OutputOptions, msg: str) -> T.Any:  #96 (line in Coconut source)
    """
    pTraceOptM :: Applicative f => CheckColorTty -> OutputOptions -> String -> f ()
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(pTraceOpt)(check, opts, msg, pure(()))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceOptM)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def pTraceShowOptM(check: CheckColorTty, opts: OutputOptions, obj: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    pTraceShowOptM :: (Show a, Applicative f) => CheckColorTty -> OutputOptions -> a -> f ()
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(pTraceOptM)(check, opts, show(obj))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceShowOptM)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def pTraceStackOpt(check: CheckColorTty, opts: OutputOptions, msg: str, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #110 (line in Coconut source)
    """
    pTraceStackOpt :: CheckColorTty -> OutputOptions -> String -> a -> a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(traceStack)(_laid_out(check, opts, msg), x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceStackOpt)  #110 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def pTraceEventOpt(check: CheckColorTty, opts: OutputOptions, msg: str, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #117 (line in Coconut source)
    """
    pTraceEventOpt :: CheckColorTty -> OutputOptions -> String -> a -> a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(traceEvent)(_laid_out(check, opts, msg), x)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceEventOpt)  #117 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def pTraceMarkerOpt(check: CheckColorTty, opts: OutputOptions, msg: str, x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #124 (line in Coconut source)
    """
    pTraceMarkerOpt :: CheckColorTty -> OutputOptions -> String -> a -> a
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(traceMarker)(_laid_out(check, opts, msg), x)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceMarkerOpt)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def pTraceOptIO(check: CheckColorTty, opts: OutputOptions, msg: str) -> IO[Unit]:  #131 (line in Coconut source)
    """
    pTraceOptIO :: CheckColorTty -> OutputOptions -> String -> IO ()
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _laid_out(check, opts, msg)).__bind__)(traceIO)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceOptIO)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def pTraceEventOptIO(check: CheckColorTty, opts: OutputOptions, msg: str) -> IO[Unit]:  #138 (line in Coconut source)
    """
    pTraceEventOptIO :: CheckColorTty -> OutputOptions -> String -> IO ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _laid_out(check, opts, msg)).__bind__)(traceEventIO)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceEventOptIO)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def pTraceMarkerOptIO(check: CheckColorTty, opts: OutputOptions, msg: str) -> IO[Unit]:  #145 (line in Coconut source)
    """
    pTraceMarkerOptIO :: CheckColorTty -> OutputOptions -> String -> IO ()
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _laid_out(check, opts, msg)).__bind__)(traceMarkerIO)  #149 (line in Coconut source)


# Colors on a dark background, on a terminal:

#: pTrace :: String -> a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTraceMarkerOptIO)  #145 (line in Coconut source)


pTrace = _coconut_partial(pTraceOpt, CheckColor(), defaultOutputOptionsDarkBg)  #155 (line in Coconut source)

#: pTraceId :: String -> String
pTraceId = _coconut_partial(pTraceIdOpt, CheckColor(), defaultOutputOptionsDarkBg)  #158 (line in Coconut source)

#: pTraceShow :: Show a => a -> b -> b
pTraceShow = _coconut_partial(pTraceShowOpt, CheckColor(), defaultOutputOptionsDarkBg)  #161 (line in Coconut source)

#: pTraceShowId :: Show a => a -> a
pTraceShowId = _coconut_partial(pTraceShowIdOpt, CheckColor(), defaultOutputOptionsDarkBg)  #164 (line in Coconut source)

#: pTraceWith :: (a -> String) -> a -> a
pTraceWith = _coconut_partial(pTraceWithOpt, CheckColor(), defaultOutputOptionsDarkBg)  #167 (line in Coconut source)

#: pTraceShowWith :: Show b => (a -> b) -> a -> a
pTraceShowWith = _coconut_partial(pTraceShowWithOpt, CheckColor(), defaultOutputOptionsDarkBg)  #170 (line in Coconut source)

#: pTraceM :: Applicative f => String -> f ()
pTraceM = _coconut_partial(pTraceOptM, CheckColor(), defaultOutputOptionsDarkBg)  #173 (line in Coconut source)

#: pTraceShowM :: (Show a, Applicative f) => a -> f ()
pTraceShowM = _coconut_partial(pTraceShowOptM, CheckColor(), defaultOutputOptionsDarkBg)  #176 (line in Coconut source)

#: pTraceStack :: String -> a -> a
pTraceStack = _coconut_partial(pTraceStackOpt, CheckColor(), defaultOutputOptionsDarkBg)  #179 (line in Coconut source)

#: pTraceEvent :: String -> a -> a
pTraceEvent = _coconut_partial(pTraceEventOpt, CheckColor(), defaultOutputOptionsDarkBg)  #182 (line in Coconut source)

#: pTraceMarker :: String -> a -> a
pTraceMarker = _coconut_partial(pTraceMarkerOpt, CheckColor(), defaultOutputOptionsDarkBg)  #185 (line in Coconut source)

#: pTraceIO :: String -> IO ()
pTraceIO = _coconut_partial(pTraceOptIO, CheckColor(), defaultOutputOptionsDarkBg)  #188 (line in Coconut source)

#: pTraceEventIO :: String -> IO ()
pTraceEventIO = _coconut_partial(pTraceEventOptIO, CheckColor(), defaultOutputOptionsDarkBg)  #191 (line in Coconut source)

#: pTraceMarkerIO :: String -> IO ()
pTraceMarkerIO = _coconut_partial(pTraceMarkerOptIO, CheckColor(), defaultOutputOptionsDarkBg)  #194 (line in Coconut source)


# Colors, even if stderr isn't a terminal:

#: pTraceForceColor :: String -> a -> a
pTraceForceColor = _coconut_partial(pTraceOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #200 (line in Coconut source)

#: pTraceIdForceColor :: String -> String
pTraceIdForceColor = _coconut_partial(pTraceIdOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #203 (line in Coconut source)

#: pTraceShowForceColor :: Show a => a -> b -> b
pTraceShowForceColor = _coconut_partial(pTraceShowOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #206 (line in Coconut source)

#: pTraceShowIdForceColor :: Show a => a -> a
pTraceShowIdForceColor = _coconut_partial(pTraceShowIdOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #209 (line in Coconut source)

#: pTraceWithForceColor :: (a -> String) -> a -> a
pTraceWithForceColor = _coconut_partial(pTraceWithOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #212 (line in Coconut source)

#: pTraceShowWithForceColor :: Show b => (a -> b) -> a -> a
pTraceShowWithForceColor = _coconut_partial(pTraceShowWithOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #215 (line in Coconut source)

#: pTraceMForceColor :: Applicative f => String -> f ()
pTraceMForceColor = _coconut_partial(pTraceOptM, NoCheckColor(), defaultOutputOptionsDarkBg)  #218 (line in Coconut source)

#: pTraceShowMForceColor :: (Show a, Applicative f) => a -> f ()
pTraceShowMForceColor = _coconut_partial(pTraceShowOptM, NoCheckColor(), defaultOutputOptionsDarkBg)  #221 (line in Coconut source)

#: pTraceStackForceColor :: String -> a -> a
pTraceStackForceColor = _coconut_partial(pTraceStackOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #224 (line in Coconut source)

#: pTraceEventForceColor :: String -> a -> a
pTraceEventForceColor = _coconut_partial(pTraceEventOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #227 (line in Coconut source)

#: pTraceMarkerForceColor :: String -> a -> a
pTraceMarkerForceColor = _coconut_partial(pTraceMarkerOpt, NoCheckColor(), defaultOutputOptionsDarkBg)  #230 (line in Coconut source)

#: pTraceIOForceColor :: String -> IO ()
pTraceIOForceColor = _coconut_partial(pTraceOptIO, NoCheckColor(), defaultOutputOptionsDarkBg)  #233 (line in Coconut source)

#: pTraceEventIOForceColor :: String -> IO ()
pTraceEventIOForceColor = _coconut_partial(pTraceEventOptIO, NoCheckColor(), defaultOutputOptionsDarkBg)  #236 (line in Coconut source)

#: pTraceMarkerIOForceColor :: String -> IO ()
pTraceMarkerIOForceColor = _coconut_partial(pTraceMarkerOptIO, NoCheckColor(), defaultOutputOptionsDarkBg)  #239 (line in Coconut source)


# No colors:

#: pTraceNoColor :: String -> a -> a
pTraceNoColor = _coconut_partial(pTraceOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #245 (line in Coconut source)

#: pTraceIdNoColor :: String -> String
pTraceIdNoColor = _coconut_partial(pTraceIdOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #248 (line in Coconut source)

#: pTraceShowNoColor :: Show a => a -> b -> b
pTraceShowNoColor = _coconut_partial(pTraceShowOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #251 (line in Coconut source)

#: pTraceShowIdNoColor :: Show a => a -> a
pTraceShowIdNoColor = _coconut_partial(pTraceShowIdOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #254 (line in Coconut source)

#: pTraceWithNoColor :: (a -> String) -> a -> a
pTraceWithNoColor = _coconut_partial(pTraceWithOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #257 (line in Coconut source)

#: pTraceShowWithNoColor :: Show b => (a -> b) -> a -> a
pTraceShowWithNoColor = _coconut_partial(pTraceShowWithOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #260 (line in Coconut source)

#: pTraceMNoColor :: Applicative f => String -> f ()
pTraceMNoColor = _coconut_partial(pTraceOptM, NoCheckColor(), defaultOutputOptionsNoColor)  #263 (line in Coconut source)

#: pTraceShowMNoColor :: (Show a, Applicative f) => a -> f ()
pTraceShowMNoColor = _coconut_partial(pTraceShowOptM, NoCheckColor(), defaultOutputOptionsNoColor)  #266 (line in Coconut source)

#: pTraceStackNoColor :: String -> a -> a
pTraceStackNoColor = _coconut_partial(pTraceStackOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #269 (line in Coconut source)

#: pTraceEventNoColor :: String -> a -> a
pTraceEventNoColor = _coconut_partial(pTraceEventOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #272 (line in Coconut source)

#: pTraceMarkerNoColor :: String -> a -> a
pTraceMarkerNoColor = _coconut_partial(pTraceMarkerOpt, NoCheckColor(), defaultOutputOptionsNoColor)  #275 (line in Coconut source)

#: pTraceIONoColor :: String -> IO ()
pTraceIONoColor = _coconut_partial(pTraceOptIO, NoCheckColor(), defaultOutputOptionsNoColor)  #278 (line in Coconut source)

#: pTraceEventIONoColor :: String -> IO ()
pTraceEventIONoColor = _coconut_partial(pTraceEventOptIO, NoCheckColor(), defaultOutputOptionsNoColor)  #281 (line in Coconut source)

#: pTraceMarkerIONoColor :: String -> IO ()
pTraceMarkerIONoColor = _coconut_partial(pTraceMarkerOptIO, NoCheckColor(), defaultOutputOptionsNoColor)  #284 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "pTraceOpt",  #288 (line in Coconut source)
    "pTraceIdOpt",  #289 (line in Coconut source)
    "pTraceShowOpt",  #290 (line in Coconut source)
    "pTraceShowIdOpt",  #291 (line in Coconut source)
    "pTraceWithOpt",  #292 (line in Coconut source)
    "pTraceShowWithOpt",  #293 (line in Coconut source)
    "pTraceOptM",  #294 (line in Coconut source)
    "pTraceShowOptM",  #295 (line in Coconut source)
    "pTraceStackOpt",  #296 (line in Coconut source)
    "pTraceEventOpt",  #297 (line in Coconut source)
    "pTraceMarkerOpt",  #298 (line in Coconut source)
    "pTraceOptIO",  #299 (line in Coconut source)
    "pTraceEventOptIO",  #300 (line in Coconut source)
    "pTraceMarkerOptIO",  #301 (line in Coconut source)
    "pTrace",  #302 (line in Coconut source)
    "pTraceId",  #303 (line in Coconut source)
    "pTraceShow",  #304 (line in Coconut source)
    "pTraceShowId",  #305 (line in Coconut source)
    "pTraceWith",  #306 (line in Coconut source)
    "pTraceShowWith",  #307 (line in Coconut source)
    "pTraceM",  #308 (line in Coconut source)
    "pTraceShowM",  #309 (line in Coconut source)
    "pTraceStack",  #310 (line in Coconut source)
    "pTraceEvent",  #311 (line in Coconut source)
    "pTraceMarker",  #312 (line in Coconut source)
    "pTraceIO",  #313 (line in Coconut source)
    "pTraceEventIO",  #314 (line in Coconut source)
    "pTraceMarkerIO",  #315 (line in Coconut source)
    "pTraceForceColor",  #316 (line in Coconut source)
    "pTraceIdForceColor",  #317 (line in Coconut source)
    "pTraceShowForceColor",  #318 (line in Coconut source)
    "pTraceShowIdForceColor",  #319 (line in Coconut source)
    "pTraceWithForceColor",  #320 (line in Coconut source)
    "pTraceShowWithForceColor",  #321 (line in Coconut source)
    "pTraceMForceColor",  #322 (line in Coconut source)
    "pTraceShowMForceColor",  #323 (line in Coconut source)
    "pTraceStackForceColor",  #324 (line in Coconut source)
    "pTraceEventForceColor",  #325 (line in Coconut source)
    "pTraceMarkerForceColor",  #326 (line in Coconut source)
    "pTraceIOForceColor",  #327 (line in Coconut source)
    "pTraceEventIOForceColor",  #328 (line in Coconut source)
    "pTraceMarkerIOForceColor",  #329 (line in Coconut source)
    "pTraceNoColor",  #330 (line in Coconut source)
    "pTraceIdNoColor",  #331 (line in Coconut source)
    "pTraceShowNoColor",  #332 (line in Coconut source)
    "pTraceShowIdNoColor",  #333 (line in Coconut source)
    "pTraceWithNoColor",  #334 (line in Coconut source)
    "pTraceShowWithNoColor",  #335 (line in Coconut source)
    "pTraceMNoColor",  #336 (line in Coconut source)
    "pTraceShowMNoColor",  #337 (line in Coconut source)
    "pTraceStackNoColor",  #338 (line in Coconut source)
    "pTraceEventNoColor",  #339 (line in Coconut source)
    "pTraceMarkerNoColor",  #340 (line in Coconut source)
    "pTraceIONoColor",  #341 (line in Coconut source)
    "pTraceEventIONoColor",  #342 (line in Coconut source)
    "pTraceMarkerIONoColor"]  #343 (line in Coconut source)
