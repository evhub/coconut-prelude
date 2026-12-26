#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7f8187c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Debug/Trace.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Debug.Trace: printing debugging messages to stderr from pure code.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
import logging as _logging  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)

from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)


def _emit(msg: str) -> None:  #15 (line in Coconut source)
    _sys.stderr.write(msg + "\n")  #16 (line in Coconut source)
    _sys.stderr.flush()  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emit)  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)

def trace(msg: str, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #20 (line in Coconut source)
    """
    trace :: String -> a -> a
    -- prints msg to stderr and returns x (Coconut's ident with a side effect)
    """  #24 (line in Coconut source)
    return ident(x, side_effect=lambda _: _emit(msg))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trace)  #20 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #28 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def traceShow(obj: T.Any, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #28 (line in Coconut source)
    """
    traceShow :: Show a => a -> b -> b
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(trace)(show(obj), x)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceShow)  #28 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def traceId(msg: str) -> str:  #35 (line in Coconut source)
    """
    traceId :: String -> String
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(trace)(msg, msg)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceId)  #35 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)

def traceShowId(x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #42 (line in Coconut source)
    """
    traceShowId :: Show a => a -> a
    """  #45 (line in Coconut source)
    return ident(x, side_effect=_coconut_base_compose(show, (_emit, 0, False)))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceShowId)  #42 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #49 (line in Coconut source)

def traceWith(func: _coconut.typing.Callable[[_coconut_typevar_A_3], str], x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #49 (line in Coconut source)
    """
    traceWith :: (a -> String) -> a -> a
    """  #52 (line in Coconut source)
    return ident(x, side_effect=_coconut_base_compose(func, (_emit, 0, False)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceWith)  #49 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #56 (line in Coconut source)

def traceShowWith(func: _coconut.typing.Callable[[_coconut_typevar_A_4], T.Any], x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #56 (line in Coconut source)
    """
    traceShowWith :: Show b => (a -> b) -> a -> a
    """  #59 (line in Coconut source)
    return ident(x, side_effect=_coconut_base_compose(func, (show, 0, False), (_emit, 0, False)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceShowWith)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def traceM(msg: str) -> T.Any:  #63 (line in Coconut source)
    """
    traceM :: Applicative f => String -> f ()
    -- prints msg when the action is created (as Haskell does when it's
    --  evaluated), and returns pure(())
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(trace)(msg, pure(()))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceM)  #63 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def traceShowM(obj: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    traceShowM :: (Show a, Applicative f) => a -> f ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(traceM)(show(obj))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceShowM)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def traceIO(msg: str) -> T.Any:  #79 (line in Coconut source)
    """
    traceIO :: String -> IO ()
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _emit(msg) or ())  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceIO)  #79 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #86 (line in Coconut source)

def traceStack(msg: str, x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #86 (line in Coconut source)
    """
    traceStack :: String -> a -> a
    -- trace, with the call stack (see GHC.Stack)
    """  #90 (line in Coconut source)
    from prelude.GHC.Stack import prettyCallStack  #91 (line in Coconut source)
    from prelude.GHC.Stack import _stack_from  #91 (line in Coconut source)
    _emit(msg + "\n" + prettyCallStack(_stack_from(_sys._getframe(1))))  #92 (line in Coconut source)
    return x  #93 (line in Coconut source)


#: Where events go: GHC's eventlog is here a logger from Python's logging
#:  module called "prelude.eventlog", which logs them as DEBUG messages.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceStack)  #86 (line in Coconut source)


_eventlog = _logging.getLogger("prelude.eventlog")  #98 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #101 (line in Coconut source)

def traceEvent(msg: str, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #101 (line in Coconut source)
    """
    traceEvent :: String -> a -> a
    -- logs msg to the "prelude.eventlog" logger, and returns x
    """  #105 (line in Coconut source)
    return ident(x, side_effect=lambda _: _eventlog.debug(msg))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceEvent)  #101 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #109 (line in Coconut source)

def traceEventWith(func: _coconut.typing.Callable[[_coconut_typevar_A_7], str], x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #109 (line in Coconut source)
    """
    traceEventWith :: (a -> String) -> a -> a
    """  #112 (line in Coconut source)
    return ident(x, side_effect=_coconut_base_compose(func, (_eventlog.debug, 0, False)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceEventWith)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def traceEventIO(msg: str) -> IO[Unit]:  #116 (line in Coconut source)
    """
    traceEventIO :: String -> IO ()
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _eventlog.debug(msg) or ())  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceEventIO)  #116 (line in Coconut source)


traceMarker = traceEvent  #123 (line in Coconut source)
traceMarkerIO = traceEventIO  #124 (line in Coconut source)

#: flushEventLog :: IO ()
flushEventLog: IO[Unit] = IO(  #127 (line in Coconut source)
    lambda: ident((), side_effect=lambda _: consume((h.flush() for h in _eventlog.handlers))))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


putTraceMsg = traceIO  #132 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "trace",  #136 (line in Coconut source)
    "traceShow",  #137 (line in Coconut source)
    "traceId",  #138 (line in Coconut source)
    "traceShowId",  #139 (line in Coconut source)
    "traceWith",  #140 (line in Coconut source)
    "traceShowWith",  #141 (line in Coconut source)
    "traceM",  #142 (line in Coconut source)
    "traceShowM",  #143 (line in Coconut source)
    "traceIO",  #144 (line in Coconut source)
    "traceStack",  #145 (line in Coconut source)
    "traceEvent",  #146 (line in Coconut source)
    "traceEventWith",  #147 (line in Coconut source)
    "traceEventIO",  #148 (line in Coconut source)
    "flushEventLog",  #149 (line in Coconut source)
    "traceMarker",  #150 (line in Coconut source)
    "traceMarkerIO",  #151 (line in Coconut source)
    "putTraceMsg"]  #152 (line in Coconut source)
