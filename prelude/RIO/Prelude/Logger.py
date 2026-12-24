#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9a56d4

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/RIO/Prelude/Logger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
RIO.Prelude.Logger: logging, for programs whose environments have a LogFunc.

    @do
    async def copy(path: str) -> RIO[LogFunc, Unit]:
        await logSticky(f"copying {path}")
        await copyOne(path)
        return logStickyDone(f"copied {path}")

    @do
    async def main() -> IO[Unit]:
        options = await logOptionsHandle(stderr, True)    # verbose
        return withLogFunc(setLogUseTime(False, options), log => runRIO(log, copy("a.txt")))

    # [info] copied a.txt
    # @(app.coco:5)

A sticky message stays at the bottom of the terminal while others are logged
above it, until the next one replaces it.

Messages can be anything that display can show. GLogFunc is for messages of
your own type, such as a union of what can happen.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)
import re as _re  #26 (line in Coconut source)

from prelude.base.classes import liftIO  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #32 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #32 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #32 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #32 (line in Coconut source)
from prelude.Control.Exception import bracket  #33 (line in Coconut source)
from prelude.Control.Lens import Getter  #34 (line in Coconut source)
from prelude.Control.Lens import Lens  #34 (line in Coconut source)
from prelude.Control.Lens import set as _set  #34 (line in Coconut source)
from prelude.Control.Lens import to  #34 (line in Coconut source)
from prelude.Control.Monad import unless  #35 (line in Coconut source)
from prelude.Control.Monad import when  #35 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #36 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import unlifted  #36 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelDebug  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelInfo  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelOther  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelWarn  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogLevel  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogSource  # NOQA (re-exported)  #37 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #40 (line in Coconut source)
from prelude.Data.IORef import IORef  #41 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #41 (line in Coconut source)
from prelude.Data.IORef import newIORef  #41 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #42 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #42 (line in Coconut source)
from prelude.Data.Time.LocalTime import getZonedTime  #43 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #44 (line in Coconut source)
from prelude.GHC.Stack import _called_from  #44 (line in Coconut source)
from prelude.GHC.Stack import fromCallSiteList  #44 (line in Coconut source)
from prelude.GHC.Stack import getCallStack  #44 (line in Coconut source)
from prelude.RIO.Internal import has  #45 (line in Coconut source)
from prelude.RIO.Internal import view  #45 (line in Coconut source)
from prelude.RIO.Prelude.Display import Utf8Builder  #46 (line in Coconut source)
from prelude.RIO.Prelude.Display import display  #46 (line in Coconut source)
from prelude.System.IO import Handle  #47 (line in Coconut source)
from prelude.System.IO.Error import illegalOperationErrorType  #48 (line in Coconut source)
from prelude.System.IO.Error import ioError  #48 (line in Coconut source)
from prelude.System.IO.Error import mkIOError  #48 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    _Log = _coconut.TypeAliasType("_Log", '_coconut.typing.Callable[[CallStack, LogSource, LogLevel, Utf8Builder], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _Log = _coconut_type_alias('_Log', '_coconut.typing.Callable[[CallStack, LogSource, LogLevel, Utf8Builder], IO[Unit]]', _coconut.globals())  #50 (line in Coconut source)


#: what's at the bottom of the terminal, and how many characters it takes up there
if TYPE_CHECKING:  #53 (line in Coconut source)
    _Sticky = _coconut.TypeAliasType("_Sticky", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _Sticky = _coconut_type_alias('_Sticky', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #53 (line in Coconut source)


_nothing_stuck: _Sticky = ("", 0)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


# Options:


class LogColors(_coconut.typing.NamedTuple("LogColors", [("logColorLogLevels", '_coconut.typing.Callable[[LogLevel], Utf8Builder]'), ("logColorSecondary", 'Utf8Builder'), ("logColorAccents", '_coconut.typing.Callable[[int], Utf8Builder]')])):  #61 (line in Coconut source)
    """
    data LogColors
    -- the escape sequences for the colors of levels, of times and places, and
    --  of what's highlighted
    """  #70 (line in Coconut source)


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('logColorLogLevels', 'logColorSecondary', 'logColorAccents')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        logColorLogLevels: _coconut.typing.Callable[[LogLevel], Utf8Builder]  #61 (line in Coconut source)
        logColorSecondary: Utf8Builder  #61 (line in Coconut source)
        logColorAccents: _coconut.typing.Callable[[int], Utf8Builder]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logColorLogLevels, logColorSecondary, logColorAccents,) = _coconut.data_field_getters(3)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logColorLogLevels', 'logColorSecondary', 'logColorAccents'))  #61 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    def _level_color(level: LogLevel) -> Utf8Builder:  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(level, _coconut.unhandled_data_type(LevelDebug, 0)[0] or LevelDebug) or _coconut.isinstance(level, _coconut.unhandled_data_type(LevelInfo, 0)[0] or LevelInfo) or _coconut.isinstance(level, _coconut.unhandled_data_type(LevelWarn, 0)[0] or LevelWarn) or _coconut.isinstance(level, _coconut.unhandled_data_type(LevelError, 0)[0] or LevelError) or _coconut.isinstance(level, _coconut.unhandled_data_type(LevelOther, 1)[0] or LevelOther):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(level)  #73 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LevelDebug, 'LevelDebug', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LevelInfo, 'LevelInfo', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LevelWarn, 'LevelWarn', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, LevelError, 'LevelError', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LevelDebug, _coconut.typing.cast(LevelDebug, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_0):  #75 (line in Coconut source)
            return "\x1b[32m"  #75 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LevelInfo, _coconut.typing.cast(LevelInfo, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #76 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_1):  #76 (line in Coconut source)
            return "\x1b[34m"  #76 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(LevelWarn, _coconut.typing.cast(LevelWarn, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_2):  #77 (line in Coconut source)
            return "\x1b[33m"  #77 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LevelError, _coconut.typing.cast(LevelError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        if _coconut.is_instance(level, _coconut_case_instance_3):  #78 (line in Coconut source)
            return "\x1b[31m"  #78 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther):  #79 (line in Coconut source)
            return "\x1b[35m"  #79 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_match_params('1 level', {"level": 'LogLevel', "return": 'Utf8Builder'})  #73 (line in Coconut source)
    def _level_color(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LevelDebug):  #75 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, LevelDebug, 'LevelDebug', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)

                return "\x1b[32m"  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LevelInfo):  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LevelInfo, 'LevelInfo', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)

                return "\x1b[34m"  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, LevelWarn):  #77 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, LevelWarn, 'LevelWarn', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)

                return "\x1b[33m"  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LevelError):  #78 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, LevelError, 'LevelError', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)

                return "\x1b[31m"  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LevelOther):  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)

                return "\x1b[35m"  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_color:', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




_default_colors = LogColors(_level_color, "\x1b[90m", lambda _: "\x1b[92m")  #82 (line in Coconut source)

_reset = "\x1b[0m"  #84 (line in Coconut source)


class LogOptions(_coconut.typing.NamedTuple("LogOptions", [("logMinLevel", 'IO[LogLevel]'), ("logVerboseFormat", 'IO[bool]'), ("logTerminal", 'bool'), ("logUseTime", 'bool'), ("logUseColor", 'bool'), ("logColors", 'LogColors'), ("logUseLoc", 'bool'), ("logFormat", '_coconut.typing.Callable[[Utf8Builder], Utf8Builder]'), ("logSend", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #87 (line in Coconut source)
    """
    data LogOptions
    -- how to log: the least level that's logged, what's said about each
    --  message, and what to do with the text
    """  #102 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('logMinLevel', 'logVerboseFormat', 'logTerminal', 'logUseTime', 'logUseColor', 'logColors', 'logUseLoc', 'logFormat', 'logSend')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        logMinLevel: IO[LogLevel]  #87 (line in Coconut source)
        logVerboseFormat: IO[bool]  #87 (line in Coconut source)
        logTerminal: bool  #87 (line in Coconut source)
        logUseTime: bool  #87 (line in Coconut source)
        logUseColor: bool  #87 (line in Coconut source)
        logColors: LogColors  #87 (line in Coconut source)
        logUseLoc: bool  #87 (line in Coconut source)
        logFormat: _coconut.typing.Callable[[Utf8Builder], Utf8Builder]  #87 (line in Coconut source)
        logSend: _coconut.typing.Callable[[str], IO[Unit]]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logMinLevel, logVerboseFormat, logTerminal, logUseTime, logUseColor, logColors, logUseLoc, logFormat, logSend,) = _coconut.data_field_getters(9)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __repr__(self) -> str:  #103 (line in Coconut source)
        return "<LogOptions>"  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logMinLevel', 'logVerboseFormat', 'logTerminal', 'logUseTime', 'logUseColor', 'logColors', 'logUseLoc', 'logFormat', 'logSend'))  #103 (line in Coconut source)

def _memory_options(ref: IORef[str]) -> LogOptions:  #106 (line in Coconut source)
    return LogOptions(  #107 (line in Coconut source)
        logMinLevel=IO.__pure__(LevelInfo()),  #108 (line in Coconut source)
        logVerboseFormat=IO.__pure__(False),  #109 (line in Coconut source)
        logTerminal=True,  #110 (line in Coconut source)
        logUseTime=False,  #111 (line in Coconut source)
        logUseColor=False,  #112 (line in Coconut source)
        logColors=_default_colors,  #113 (line in Coconut source)
        logUseLoc=False,  #114 (line in Coconut source)
        logFormat=ident,  #115 (line in Coconut source)
        logSend=lambda new: atomicModifyIORef(ref, lambda old: (old + new, ())))  #116 (line in Coconut source)


#: logOptionsMemory :: MonadIO m => m (IORef Builder, LogOptions)
#: -- for logging to a str in memory, as for testing
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_memory_options)  #106 (line in Coconut source)


logOptionsMemory: T.Any = liftIO(newIORef("").__fmap__(lambda ref: (ref, _memory_options(ref))))  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


def _can_encode(h: Handle, text: str) -> bool:  #125 (line in Coconut source)
    try:  #126 (line in Coconut source)
        text.encode(getattr(h, "encoding", None) or "utf-8")  #127 (line in Coconut source)
    except UnicodeEncodeError:  #128 (line in Coconut source)
        return False  #129 (line in Coconut source)
    return True  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_encode)  #125 (line in Coconut source)


def _write(h: Handle, text: str) -> (_coconut.typing.Tuple[()]):  #133 (line in Coconut source)
    h.write(text)  #134 (line in Coconut source)
    h.flush()  #135 (line in Coconut source)
    return ()  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #133 (line in Coconut source)


_plain_quotes = str.maketrans("‘’", "`'")  #139 (line in Coconut source)


def _handle_options(h: Handle, verbose: bool) -> LogOptions:  #142 (line in Coconut source)
    terminal = h.isatty()  #143 (line in Coconut source)
    unicode = _can_encode(h, "‘’")  #144 (line in Coconut source)
    return LogOptions(  #145 (line in Coconut source)
        logMinLevel=IO.__pure__(LevelDebug() if verbose else LevelInfo()),  #146 (line in Coconut source)
        logVerboseFormat=IO.__pure__(verbose),  #147 (line in Coconut source)
        logTerminal=terminal,  #148 (line in Coconut source)
        logUseTime=verbose,  #149 (line in Coconut source)
        logUseColor=verbose and terminal,  #150 (line in Coconut source)
        logColors=_default_colors,  #151 (line in Coconut source)
        logUseLoc=verbose,  #152 (line in Coconut source)
        logFormat=ident,  #153 (line in Coconut source)
        logSend=lambda text: IO(lambda: _write(h, text if unicode else text.translate(_plain_quotes))))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_options)  #142 (line in Coconut source)


@lifted  #158 (line in Coconut source)
@_coconut_tco  #159 (line in Coconut source)
def logOptionsHandle(h: Handle, verbose: bool) -> IO[LogOptions]:  #159 (line in Coconut source)
    """
    logOptionsHandle :: MonadIO m => Handle -> Bool -> m LogOptions
    -- options for logging to a handle. If it's verbose, debugging messages
    --  are logged, with times, levels, places, and (in a terminal) colors
    """  #164 (line in Coconut source)
    if not h.closed and h.writable():  #167 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: _handle_options(h, verbose))  #166 (line in Coconut source)
    return _coconut_tail_call_of(ioError)(mkIOError(illegalOperationErrorType, "logOptionsHandle", Just(h), nothing))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOptionsHandle)  #158 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def setLogMinLevel(level: LogLevel, options: LogOptions) -> LogOptions:  #172 (line in Coconut source)
    """
    setLogMinLevel :: LogLevel -> LogOptions -> LogOptions
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(setLogMinLevelIO)(IO.__pure__(level), options)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogMinLevel)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def setLogMinLevelIO(get_level: IO[LogLevel], options: LogOptions) -> LogOptions:  #179 (line in Coconut source)
    """
    setLogMinLevelIO :: IO LogLevel -> LogOptions -> LogOptions
    -- for a level that can change
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logMinLevel=get_level)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogMinLevelIO)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def setLogVerboseFormat(verbose: bool, options: LogOptions) -> LogOptions:  #187 (line in Coconut source)
    """
    setLogVerboseFormat :: Bool -> LogOptions -> LogOptions
    -- whether to say the level of each message, and the time
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(setLogVerboseFormatIO)(IO.__pure__(verbose), options)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogVerboseFormat)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def setLogVerboseFormatIO(get_verbose: IO[bool], options: LogOptions) -> LogOptions:  #195 (line in Coconut source)
    """
    setLogVerboseFormatIO :: IO Bool -> LogOptions -> LogOptions
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logVerboseFormat=get_verbose)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogVerboseFormatIO)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def setLogTerminal(terminal: bool, options: LogOptions) -> LogOptions:  #202 (line in Coconut source)
    """
    setLogTerminal :: Bool -> LogOptions -> LogOptions
    -- whether it's a terminal, where sticky messages can be erased
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logTerminal=terminal)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogTerminal)  #202 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def setLogUseTime(use_time: bool, options: LogOptions) -> LogOptions:  #210 (line in Coconut source)
    """
    setLogUseTime :: Bool -> LogOptions -> LogOptions
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logUseTime=use_time)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogUseTime)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def setLogUseColor(use_color: bool, options: LogOptions) -> LogOptions:  #217 (line in Coconut source)
    """
    setLogUseColor :: Bool -> LogOptions -> LogOptions
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logUseColor=use_color)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogUseColor)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def setLogUseLoc(use_loc: bool, options: LogOptions) -> LogOptions:  #224 (line in Coconut source)
    """
    setLogUseLoc :: Bool -> LogOptions -> LogOptions
    -- whether to say where in the program each message is from
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logUseLoc=use_loc)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogUseLoc)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def setLogFormat(func: _coconut.typing.Callable[[Utf8Builder], Utf8Builder], options: LogOptions) -> LogOptions:  #232 (line in Coconut source)
    """
    setLogFormat :: (Utf8Builder -> Utf8Builder) -> LogOptions -> LogOptions
    -- applied to each message
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logFormat=func)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogFormat)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def setLogLevelColors(func: _coconut.typing.Callable[[LogLevel], Utf8Builder], options: LogOptions) -> LogOptions:  #240 (line in Coconut source)
    """
    setLogLevelColors :: (LogLevel -> Utf8Builder) -> LogOptions -> LogOptions
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logColors=options.logColors._replace(logColorLogLevels=func))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogLevelColors)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def setLogSecondaryColor(color: Utf8Builder, options: LogOptions) -> LogOptions:  #247 (line in Coconut source)
    """
    setLogSecondaryColor :: Utf8Builder -> LogOptions -> LogOptions
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logColors=options.logColors._replace(logColorSecondary=color))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogSecondaryColor)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def setLogAccentColors(func: _coconut.typing.Callable[[int], Utf8Builder], options: LogOptions) -> LogOptions:  #254 (line in Coconut source)
    """
    setLogAccentColors :: (Int -> Utf8Builder) -> LogOptions -> LogOptions
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logColors=options.logColors._replace(logColorAccents=func))  #258 (line in Coconut source)


# LogFuncs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogAccentColors)  #254 (line in Coconut source)


class LogFunc(_coconut.typing.NamedTuple("LogFunc", [("unLogFunc", '_Log'), ("lfOptions", '_coconut.typing.Optional[LogOptions]')])):  #264 (line in Coconut source)
    """
    data LogFunc
    -- what to do with a message, given where it's from, its source, and its
    --  level. A Monoid: log <> other logs to both, and mempty doesn't log
    """  #269 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('unLogFunc', 'lfOptions')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        unLogFunc: _Log  #264 (line in Coconut source)
        lfOptions: _coconut.typing.Optional[LogOptions]  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLogFunc, lfOptions,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    def __new__(cls, unLogFunc: _Log, lfOptions: _coconut.typing.Optional[LogOptions]=None):  #264 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unLogFunc, lfOptions))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #264 (line in Coconut source)
        _field_defaults = {"lfOptions": __new__.__defaults__[0]}  #264 (line in Coconut source)

    @staticmethod  #270 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def __mempty__() -> LogFunc:  #271 (line in Coconut source)
        return _coconut_tail_call_of(mkLogFunc)(lambda *_: IO.__pure__(()))  #271 (line in Coconut source)


    def __mappend__(self, other: LogFunc) -> LogFunc:  #273 (line in Coconut source)
        return LogFunc(  #273 (line in Coconut source)
            lambda stack, src, level, msg: (  #274 (line in Coconut source)
                self.unLogFunc(stack, src, level, msg).__bind__(lambda _: other.unLogFunc(stack, src, level, msg))),  #275 (line in Coconut source)
            self.lfOptions if self.lfOptions is not None else other.lfOptions)  #277 (line in Coconut source)


    def __repr__(self) -> str:  #280 (line in Coconut source)
        return "<LogFunc>"  #280 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLogFunc', 'lfOptions'))  #280 (line in Coconut source)

def mkLogFunc(func: _Log) -> LogFunc:  #283 (line in Coconut source)
    """
    mkLogFunc :: (CallStack -> LogSource -> LogLevel -> Utf8Builder -> IO ()) -> LogFunc
    """  #286 (line in Coconut source)
    return LogFunc(func)  #287 (line in Coconut source)


#: class HasLogFunc env where
#:     logFuncL :: Lens' env LogFunc
#: -- an environment that has a LogFunc in it (see RIO.has), or that's one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLogFunc)  #283 (line in Coconut source)


logFuncL: Lens = has(LogFunc, "HasLogFunc", "__logFuncL__")  #293 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #293 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _level_name(level: LogLevel) -> str:  #296 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther):  #298 (line in Coconut source)
            name = _coconut.fields_of(LevelOther)(level)[0]  #298 (line in Coconut source)
            return name  #298 (line in Coconut source)
        return type(level).__name__[len("Level"):].lower()  #299 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'str'})  #297 (line in Coconut source)
    def _level_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_1:  #298 (line in Coconut source)
            if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, LevelOther):  #298 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_1 = True  #298 (line in Coconut source)
            if _coconut_match_check_1:  #298 (line in Coconut source)
                name = _coconut_match_set_name_name  #298 (line in Coconut source)

                return name  #298 (line in Coconut source)

        if not _coconut_match_check_1:  #299 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #299 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_12  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_1 = True  #299 (line in Coconut source)
            if _coconut_match_check_1:  #299 (line in Coconut source)
                level = _coconut_match_set_name_level  #299 (line in Coconut source)

                return _coconut_tail_call_of(type(level).__name__[len("Level"):].lower)()  #299 (line in Coconut source)



        if _coconut_match_check_1 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_name:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




def displayCallStack(stack: CallStack) -> Utf8Builder:  #302 (line in Coconut source)
    """
    displayCallStack :: CallStack -> Utf8Builder
    -- the file and line of the outermost call
    """  #306 (line in Coconut source)
    _coconut_where_calls_0 = getCallStack(stack)  #308 (line in Coconut source)


#: how long a time is, in the format below but with six digits after the point
    return f"{_coconut_where_calls_0[-1][1].srcLocFile}:{_coconut_where_calls_0[-1][1].srcLocStartLine}" if _coconut_where_calls_0 else "<no call stack found>"  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayCallStack)  #302 (line in Coconut source)


_time_length = len("2000-01-01 00:00:00.000000")  #312 (line in Coconut source)

_timestamp: IO[str] = getZonedTime.__fmap__(  #314 (line in Coconut source)
    lambda now: formatTime(defaultTimeLocale, "%F %T.%q", now)[:_time_length] + ": ")  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)


def _line(  #319 (line in Coconut source)
    options: LogOptions, time: str, verbose: bool, stack: CallStack, src: LogSource, level: LogLevel, msg: str  #320 (line in Coconut source)
    ) -> str:  #321 (line in Coconut source)
    def _coconut_where_color_0(escape: str) -> str:  #322 (line in Coconut source)
        return escape if options.logUseColor else ""  #332 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_color_0, None, lambda: {"str": lambda: str})  #332 (line in Coconut source)


    return "".join([  #322 (line in Coconut source)
        _coconut_where_color_0(options.logColors.logColorSecondary) + time if time else "",  #323 (line in Coconut source)
        _coconut_where_color_0(options.logColors.logColorLogLevels(level)) + f"[{_level_name(level)}] " if verbose else "",  #324 (line in Coconut source)
        _coconut_where_color_0(_reset),  #325 (line in Coconut source)
        f"({src}) " if src else "",  #326 (line in Coconut source)
        options.logFormat(msg),  #327 (line in Coconut source)
        _coconut_where_color_0(options.logColors.logColorSecondary) + f"\n@({displayCallStack(stack)})" if options.logUseLoc else "",  #328 (line in Coconut source)
        _coconut_where_color_0(_reset),  #329 (line in Coconut source)
        "\n"])  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #319 (line in Coconut source)


def _log_simply(options: LogOptions) -> _Log:  #335 (line in Coconut source)
    return lambda stack, src, level, msg: options.logMinLevel.__bind__(lambda least: when(  #336 (line in Coconut source)
        level >= least,  #337 (line in Coconut source)
        options.logVerboseFormat.__bind__(lambda verbose: (  #338 (line in Coconut source)
            _timestamp if verbose and options.logUseTime else IO.__pure__("")  #339 (line in Coconut source)
        ).__bind__(lambda time: options.logSend(_line(options, time, verbose, stack, src, level, msg))))))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_simply)  #335 (line in Coconut source)


_escape_sequence = _re.compile("\x1b(\\[[ -?]*.?)?", _re.DOTALL)  #344 (line in Coconut source)


def _shown_length(text: str) -> int:  #347 (line in Coconut source)
    """How many characters of text a terminal shows."""  #348 (line in Coconut source)
    return len(_escape_sequence.sub("", text))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_length)  #347 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _erase(options: LogOptions, n: int) -> IO[Unit]:  #352 (line in Coconut source)
    return _coconut_tail_call_of(options.logSend)("\b" * n + " " * n + "\b" * n)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_erase)  #352 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def _log_above(options: LogOptions, stack: CallStack, src: LogSource, level: LogLevel, msg: str, stuck: _Sticky) -> IO[_Sticky]:  #355 (line in Coconut source)
        """Logs a message, given what's stuck at the bottom, for what's stuck there then."""  #355 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #355 (line in Coconut source)
            if _coconut.isinstance(level, _coconut.unhandled_data_type(LevelOther, 1)[0] or LevelOther):  #355 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(LevelOther)(level)[0]  #355 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 == "sticky-done":  #355 (line in Coconut source)
                    if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #355 (line in Coconut source)
                        pass  #355 (line in Coconut source)
                    else:  #355 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #355 (line in Coconut source)
                elif _coconut_exhaustiveness_field_0 == "sticky":  #355 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #355 (line in Coconut source)
                    if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #355 (line in Coconut source)
                        pass  #355 (line in Coconut source)
                    else:  #355 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #355 (line in Coconut source)
                else:  #355 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #355 (line in Coconut source)
                    if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #355 (line in Coconut source)
                        pass  #355 (line in Coconut source)
                    else:  #355 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #355 (line in Coconut source)
            else:  #355 (line in Coconut source)
                _coconut.match_unhandled(level)  #355 (line in Coconut source)
                if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #355 (line in Coconut source)
                    pass  #355 (line in Coconut source)
                else:  #355 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #355 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #364 (line in Coconut source)
        _coconut_case_item_0 = stuck  #360 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther) and _coconut.bool():  #360 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(LevelOther)(level)[0]  #360 (line in Coconut source)
            assert _coconut_case_item_1 == "sticky-done"  #360 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #360 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #360 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #360 (line in Coconut source)
            return _erase(options, _coconut_case_n_0).__bind__(  #361 (line in Coconut source)
                lambda _: _log_simply(options)(stack, src, LevelInfo(), msg)  #362 (line in Coconut source)
                ).__fmap__(lambda _: ("", 0))  #363 (line in Coconut source)
        _coconut_case_item_2 = stuck  #364 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther) and _coconut.bool():  #364 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(LevelOther)(level)[0]  #364 (line in Coconut source)
            assert _coconut_case_item_3 == "sticky"  #364 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #364 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #364 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #364 (line in Coconut source)
            return _erase(options, _coconut_case_n_1).__bind__(  #365 (line in Coconut source)
                lambda _: options.logSend(msg)  #366 (line in Coconut source)
                ).__fmap__(lambda _: (msg, _shown_length(msg)))  #367 (line in Coconut source)
        if _coconut.isinstance(stuck, _coconut.abc.Sequence) and not _coconut.isinstance(stuck, (_coconut.str, _coconut.bytes)) and _coconut.len(stuck) == 2:  #368 (line in Coconut source)
            _coconut_case_level_0 = _coconut_sentinel  #368 (line in Coconut source)
            sticky = stuck[0]  # pyright: ignore[reportGeneralTypeIssues]  #368 (line in Coconut source)
            _coconut_case_n_2 = stuck[1]  # pyright: ignore[reportGeneralTypeIssues]  #368 (line in Coconut source)
            _coconut_case_stuck_0 = stuck  #368 (line in Coconut source)
            return options.logMinLevel.__bind__(lambda least: (  #369 (line in Coconut source)
                _erase(options, _coconut_case_n_2)  #370 (line in Coconut source)
                .__bind__(lambda _: _log_simply(options)(stack, src, _coconut_case_level_0, msg))  #371 (line in Coconut source)
                .__bind__(lambda _: unless(not sticky, options.logSend(sticky)))  #372 (line in Coconut source)
                .__fmap__(lambda _: _coconut_case_stuck_0) if  #373 (line in Coconut source)
                _coconut_case_level_0 >= least  #374 (line in Coconut source)
                else IO.__pure__(_coconut_case_stuck_0)))  #375 (line in Coconut source)


        raise _coconut.NotImplementedError  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    @_coconut_match_params('0 options, stack, src, level, msg, stuck', {"options": 'LogOptions', "stack": 'CallStack', "src": 'LogSource', "level": 'LogLevel', "msg": 'str', "stuck": '_Sticky', "return": 'IO[_Sticky]'})  #356 (line in Coconut source)
    def _log_above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
        """Logs a message, given what's stuck at the bottom, for what's stuck there then."""  #355 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        if not _coconut_match_check_2:  #360 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("options" not in _coconut_match_kwargs) and ("stack" not in _coconut_match_kwargs) and ("src" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #360 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #360 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #360 (line in Coconut source)
                _coconut_match_set_name_src = _coconut_match_args[2]  #360 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3]  #360 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[4]  #360 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[5]  #360 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, LevelOther)) and ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #360 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_14[1]  #360 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[0] == "sticky-done"):  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_2 = True  #360 (line in Coconut source)
            if _coconut_match_check_2:  #360 (line in Coconut source)
                options = _coconut_match_set_name_options  #360 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #360 (line in Coconut source)
                src = _coconut_match_set_name_src  #360 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #360 (line in Coconut source)
                n = _coconut_match_set_name_n  #360 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #360 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _log_above:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)

                return _coconut_tail_call_of(_erase(options, n).__bind__(  #361 (line in Coconut source)
                    lambda _: _log_simply(options)(stack, src, LevelInfo(), msg)  #362 (line in Coconut source)
                    ).__fmap__)(lambda _: ("", 0))  #363 (line in Coconut source)

        if not _coconut_match_check_2:  #364 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("options" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #364 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #364 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3]  #364 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[4]  #364 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[5]  #364 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, LevelOther)) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #364 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #364 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_17[1]  #364 (line in Coconut source)
                    if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[0] == "sticky"):  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_2 = True  #364 (line in Coconut source)
            if _coconut_match_check_2:  #364 (line in Coconut source)
                options = _coconut_match_set_name_options  #364 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #364 (line in Coconut source)
                n = _coconut_match_set_name_n  #364 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #364 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _log_above:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)

                return _coconut_tail_call_of(_erase(options, n).__bind__(  #365 (line in Coconut source)
                    lambda _: options.logSend(msg)  #366 (line in Coconut source)
                    ).__fmap__)(lambda _: (msg, _shown_length(msg)))  #367 (line in Coconut source)

        if not _coconut_match_check_2:  #368 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stack" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("src" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("stuck" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #368 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stack")  #368 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("src")  #368 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("level")  #368 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("msg")  #368 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("stuck")  #368 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #368 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_19  #368 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_20  #368 (line in Coconut source)
                    _coconut_match_set_name_src = _coconut_match_temp_21  #368 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_22  #368 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_23  #368 (line in Coconut source)
                    _coconut_match_set_name_stuck = _coconut_match_temp_24  #368 (line in Coconut source)
                    _coconut_match_set_name_sticky = _coconut_match_temp_24[0]  #368 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_24[1]  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                        _coconut_match_check_2 = True  #368 (line in Coconut source)
            if _coconut_match_check_2:  #368 (line in Coconut source)
                options = _coconut_match_set_name_options  #368 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #368 (line in Coconut source)
                src = _coconut_match_set_name_src  #368 (line in Coconut source)
                level = _coconut_match_set_name_level  #368 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #368 (line in Coconut source)
                stuck = _coconut_match_set_name_stuck  #368 (line in Coconut source)
                sticky = _coconut_match_set_name_sticky  #368 (line in Coconut source)
                n = _coconut_match_set_name_n  #368 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #368 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _log_above:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #368 (line in Coconut source)

                return _coconut_tail_call_of(options.logMinLevel.__bind__)(lambda least: (  #369 (line in Coconut source)
                    _erase(options, n)  #370 (line in Coconut source)
                    .__bind__(lambda _: _log_simply(options)(stack, src, level, msg))  #371 (line in Coconut source)
                    .__bind__(lambda _: unless(not sticky, options.logSend(sticky)))  #372 (line in Coconut source)
                    .__fmap__(lambda _: stuck)  #373 (line in Coconut source)
                    if level >= least  #374 (line in Coconut source)
                    else IO.__pure__(stuck)))  #375 (line in Coconut source)



        if _coconut_match_check_2 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_above:', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def _not_sticky(level: LogLevel) -> LogLevel:  #379 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther) and _coconut.bool():  #381 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(LevelOther)(level)[0]  #381 (line in Coconut source)
            assert (_coconut_case_item_4 == "sticky" or _coconut_case_item_4 == "sticky-done")  #381 (line in Coconut source)
            return LevelInfo()  #381 (line in Coconut source)
        return level  #382 (line in Coconut source)


else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'LogLevel'})  #380 (line in Coconut source)
    def _not_sticky(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if not _coconut_match_check_3:  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, LevelOther):  #381 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #381 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_3 = True  #381 (line in Coconut source)
            if _coconut_match_check_3:  #381 (line in Coconut source)
                _coconut_match_check_3 = False  #381 (line in Coconut source)
                if not _coconut_match_check_3:  #381 (line in Coconut source)
                    if _coconut_match_temp_27 == "sticky":  #381 (line in Coconut source)
                        _coconut_match_check_3 = True  #381 (line in Coconut source)

                if not _coconut_match_check_3:  #381 (line in Coconut source)
                    if _coconut_match_temp_27 == "sticky-done":  #381 (line in Coconut source)
                        _coconut_match_check_3 = True  #381 (line in Coconut source)


            if _coconut_match_check_3:  #381 (line in Coconut source)

                return _coconut_tail_call_of(LevelInfo)()  #381 (line in Coconut source)

        if not _coconut_match_check_3:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #382 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_28  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_3 = True  #382 (line in Coconut source)
            if _coconut_match_check_3:  #382 (line in Coconut source)
                level = _coconut_match_set_name_level  #382 (line in Coconut source)

                return level  #382 (line in Coconut source)



        if _coconut_match_check_3 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not_sticky:', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




def _sticky_log_func(options: LogOptions, var: MVar[_Sticky]) -> LogFunc:  #385 (line in Coconut source)
    return LogFunc(  #385 (line in Coconut source)
        lambda stack, src, level, msg: modifyMVar_(var, lambda stuck: _log_above(options, stack, src, level, msg, stuck)),  #386 (line in Coconut source)
        options)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sticky_log_func)  #385 (line in Coconut source)


@lifted  #391 (line in Coconut source)
@_coconut_tco  #392 (line in Coconut source)
def newLogFunc(options: LogOptions) -> IO[(_coconut.typing.Tuple[LogFunc, IO[Unit]])]:  #392 (line in Coconut source)
    """
    newLogFunc :: (MonadIO n, MonadIO m) => LogOptions -> n (LogFunc, m ())
    -- a LogFunc, and what to do when it's done with. Better to use
    --  withLogFunc, unless its form doesn't fit
    """  #397 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            var = _coconut.typing.cast(_coconut.typing.Any, None)  #398 (line in Coconut source)
        else:  #398 (line in Coconut source)
            try: var = _coconut_lambda_locals_0['var'] if 'var' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #398 (line in Coconut source)
            except _coconut.NameError: pass  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(when(bool(sticky), options.logSend("\n"))) for [sticky, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #401 (line in Coconut source)
        else:  #398 (line in Coconut source)
            @_coconut_tco  #398 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #398 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)
                _coconut_match_check_4 = False  #398 (line in Coconut source)
                if TYPE_CHECKING:  #398 (line in Coconut source)
                    _coconut_match_set_name_sticky = _coconut_sentinel  #398 (line in Coconut source)
                    sticky = _coconut_sentinel  #398 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
                if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #398 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #398 (line in Coconut source)
                        _coconut_match_set_name_sticky = _coconut_match_temp_29[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_4 = True  #398 (line in Coconut source)
                if _coconut_match_check_4:  #398 (line in Coconut source)
                    sticky = _coconut_match_set_name_sticky  #398 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #398 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'takeMVar(var).__bind__((def ((sticky, _)) => when(bool(sticky), options.logSend("\\n")))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #398 (line in Coconut source)
                if _coconut_match_check_4 is False:  #398 (line in Coconut source)
                    raise _coconut_FunctionMatchError('takeMVar(var).__bind__((def ((sticky, _)) => when(bool(sticky), options.logSend("\\n")))),', _coconut_match_args, _coconut_match_kwargs)  #398 (line in Coconut source)
                return _coconut_tail_call_of(when)(bool(sticky), options.logSend("\n"))  #401 (line in Coconut source)

        return _coconut_lambda_0  #398 (line in Coconut source)
    if options.logTerminal:  #403 (line in Coconut source)
        return _coconut_tail_call_of(newMVar(_nothing_stuck).__fmap__)(lambda var: (  #399 (line in Coconut source)
                _sticky_log_func(options, var),  #400 (line in Coconut source)
                takeMVar(var).__bind__((((lambda _coconut_lambda_arg_0: ([(when(bool(sticky), options.logSend("\n"))) for [sticky, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: var, ))))))))  #401 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((  #404 (line in Coconut source)
            LogFunc(  #405 (line in Coconut source)
                lambda stack, src, level, msg: _log_simply(options)(stack, src, _not_sticky(level), msg),  #406 (line in Coconut source)
                options),  #407 (line in Coconut source)
            IO.__pure__(())))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLogFunc)  #391 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _with_log_func(options: LogOptions, inner: _coconut.typing.Callable[[LogFunc], IO[T.Any]]) -> IO[T.Any]:  #414 (line in Coconut source)
    if TYPE_CHECKING:  #415 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(inner(log)) for [log, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #415 (line in Coconut source)
    else:  #415 (line in Coconut source)
        @_coconut_tco  #415 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #415 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)
            _coconut_match_check_5 = False  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_match_set_name_log = _coconut_sentinel  #415 (line in Coconut source)
                log = _coconut_sentinel  #415 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #415 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2):  #415 (line in Coconut source)
                    _coconut_match_set_name_log = _coconut_match_temp_30[0]  #415 (line in Coconut source)
                    if not _coconut_match_kwargs:  #415 (line in Coconut source)
                        _coconut_match_check_5 = True  #415 (line in Coconut source)
            if _coconut_match_check_5:  #415 (line in Coconut source)
                log = _coconut_match_set_name_log  #415 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #415 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'bracket(newLogFunc(options), .[1], (def ((log, _)) => inner(log)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #415 (line in Coconut source)
            if _coconut_match_check_5 is False:  #415 (line in Coconut source)
                raise _coconut_FunctionMatchError('bracket(newLogFunc(options), .[1], (def ((log, _)) => inner(log)))', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)
            return _coconut_tail_call_of(inner)(log)  #415 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(newLogFunc(options), _coconut.operator.itemgetter((1)), (((lambda _coconut_lambda_arg_0: ([(inner(log)) for [log, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_log_func)  #414 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def withLogFunc(options: LogOptions, inner: _coconut.typing.Callable[[LogFunc], T.Any]) -> T.Any:  #418 (line in Coconut source)
    """
    withLogFunc :: MonadUnliftIO m => LogOptions -> (LogFunc -> m a) -> m a
    -- does something that can log
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(unlifted(_with_log_func, 1))(options, inner)  #423 (line in Coconut source)


# Logging:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLogFunc)  #418 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _here(name: str) -> CallStack:  #429 (line in Coconut source)
    """The stack of a call to a function of ours, which is where it was called from."""  #430 (line in Coconut source)
    return _coconut_tail_call_of(fromCallSiteList)(((name, loc) for loc in _maybe_list(_called_from("prelude.RIO"))))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_here)  #429 (line in Coconut source)


def _maybe_list(m: Maybe[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #434 (line in Coconut source)
    return [m.x,] if (isinstance)(m, Just) else []  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_list)  #434 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _log(name: str, src: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #437 (line in Coconut source)
    stack = _here(name)  #438 (line in Coconut source)
    return _coconut_tail_call_of(view(logFuncL).__bind__)(lambda log: liftIO(log.unLogFunc(stack, src, level, display(msg))))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #437 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def logGeneric(src: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #442 (line in Coconut source)
    """
    logGeneric :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> LogLevel -> Utf8Builder -> m ()
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logGeneric", src, level, msg)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logGeneric)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def logDebug(msg: T.Any) -> T.Any:  #449 (line in Coconut source)
    """
    logDebug :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logDebug", "", LevelDebug(), msg)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebug)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def logInfo(msg: T.Any) -> T.Any:  #456 (line in Coconut source)
    """
    logInfo :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logInfo", "", LevelInfo(), msg)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfo)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def logWarn(msg: T.Any) -> T.Any:  #463 (line in Coconut source)
    """
    logWarn :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logWarn", "", LevelWarn(), msg)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarn)  #463 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def logError(msg: T.Any) -> T.Any:  #470 (line in Coconut source)
    """
    logError :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logError", "", LevelError(), msg)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logError)  #470 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def logOther(level: str, msg: T.Any) -> T.Any:  #477 (line in Coconut source)
    """
    logOther :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Text -> Utf8Builder -> m ()
    -- with a level that isn't one of the usual ones
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logOther", "", LevelOther(level), msg)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOther)  #477 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def logDebugS(src: LogSource, msg: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    logDebugS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    -- with a source, such as the name of a part of the program
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logDebugS", src, LevelDebug(), msg)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugS)  #485 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def logInfoS(src: LogSource, msg: T.Any) -> T.Any:  #493 (line in Coconut source)
    """
    logInfoS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logInfoS", src, LevelInfo(), msg)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoS)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def logWarnS(src: LogSource, msg: T.Any) -> T.Any:  #500 (line in Coconut source)
    """
    logWarnS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logWarnS", src, LevelWarn(), msg)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnS)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def logErrorS(src: LogSource, msg: T.Any) -> T.Any:  #507 (line in Coconut source)
    """
    logErrorS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logErrorS", src, LevelError(), msg)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorS)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def logOtherS(level: str, src: LogSource, msg: T.Any) -> T.Any:  #514 (line in Coconut source)
    """
    logOtherS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Text -> LogSource -> Utf8Builder -> m ()
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logOtherS", src, LevelOther(level), msg)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherS)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def logSticky(msg: T.Any) -> T.Any:  #521 (line in Coconut source)
    """
    logSticky :: (MonadIO m, HasCallStack, MonadReader env m, HasLogFunc env) => Utf8Builder -> m ()
    -- a message that stays at the bottom, in place of the last one
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logSticky", "", LevelOther("sticky"), msg)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logSticky)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def logStickyDone(msg: T.Any) -> T.Any:  #529 (line in Coconut source)
    """
    logStickyDone :: (MonadIO m, HasCallStack, MonadReader env m, HasLogFunc env) => Utf8Builder -> m ()
    -- a message that replaces the one that's stuck at the bottom, for good
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logStickyDone", "", LevelOther("sticky-done"), msg)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logStickyDone)  #529 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def noLogging(m: T.Any) -> T.Any:  #537 (line in Coconut source)
    """
    noLogging :: (HasLogFunc env, MonadReader env m) => m a -> m a
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(_set, logFuncL, LogFunc.__mempty__()), m)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLogging)  #537 (line in Coconut source)


def _of_options(func: _coconut.typing.Callable[[LogOptions], T.Any], default: T.Any) -> Getter:  #544 (line in Coconut source)
    return _coconut_forward_compose(to(lambda log: func(log.lfOptions) if log.lfOptions is not None else default), logFuncL)  #545 (line in Coconut source)


#: logFuncUseColorL :: HasLogFunc env => SimpleGetter env Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_options)  #544 (line in Coconut source)


logFuncUseColorL: Getter = _of_options(((lambda _coconut_obj: _coconut_obj.logUseColor) if TYPE_CHECKING else _coconut.operator.attrgetter("logUseColor")), False)  #549 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #549 (line in Coconut source)

#: logFuncLogLevelColorsL :: HasLogFunc env => SimpleGetter env (LogLevel -> Utf8Builder)
logFuncLogLevelColorsL: Getter = _of_options(((lambda _coconut_obj: _coconut_obj.logColors.logColorLogLevels) if TYPE_CHECKING else _coconut.operator.attrgetter("logColors.logColorLogLevels")), _default_colors.logColorLogLevels)  #552 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #552 (line in Coconut source)

#: logFuncSecondaryColorL :: HasLogFunc env => SimpleGetter env Utf8Builder
logFuncSecondaryColorL: Getter = _of_options(((lambda _coconut_obj: _coconut_obj.logColors.logColorSecondary) if TYPE_CHECKING else _coconut.operator.attrgetter("logColors.logColorSecondary")), _default_colors.logColorSecondary)  #555 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #555 (line in Coconut source)

#: logFuncAccentColorsL :: HasLogFunc env => SimpleGetter env (Int -> Utf8Builder)
logFuncAccentColorsL: Getter = _of_options(((lambda _coconut_obj: _coconut_obj.logColors.logColorAccents) if TYPE_CHECKING else _coconut.operator.attrgetter("logColors.logColorAccents")), _default_colors.logColorAccents)  #558 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #558 (line in Coconut source)


# Messages of any type:


_coconut_typevar_Msg_0 = _coconut.typing.TypeVar("_coconut_typevar_Msg_0", infer_variance=True)  #564 (line in Coconut source)
if TYPE_CHECKING:  #564 (line in Coconut source)
    class _coconut_data_fields_GLogFunc(_coconut.typing.Tuple['_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Msg_0]):  #564 (line in Coconut source)
        __match_args__ = ('log',)  #564 (line in Coconut source)
        def __new__(cls, log: '_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]'):  #564 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #564 (line in Coconut source)
        @_coconut.property  #564 (line in Coconut source)
        def log(self) -> '_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]':  #564 (line in Coconut source)
            raise _coconut.NotImplementedError()  #564 (line in Coconut source)
else:  #564 (line in Coconut source)
    class _coconut_data_fields_GLogFunc(_coconut.typing.NamedTuple("GLogFunc", [("log", '_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_Msg_0]):  #564 (line in Coconut source)
        __slots__ = ()  #564 (line in Coconut source)
class GLogFunc(_coconut_data_fields_GLogFunc[_coconut_typevar_Msg_0], _coconut.typing.Generic[_coconut_typevar_Msg_0]):  #564 (line in Coconut source)
    """
    newtype GLogFunc msg = GLogFunc (CallStack -> msg -> IO ())
    -- what to do with messages of a type of your own. A Monoid and a
    --  Contravariant
    """  #569 (line in Coconut source)
    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ('log',)  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        log: _coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log,) = _coconut.data_field_getters(1)  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)

    @staticmethod  #570 (line in Coconut source)
    def __mempty__() -> GLogFunc[T.Any]:  #571 (line in Coconut source)
        return GLogFunc(lambda *_: IO.__pure__(()))  #571 (line in Coconut source)


    def __mappend__(self, other: GLogFunc[_coconut_typevar_Msg_0]) -> GLogFunc[_coconut_typevar_Msg_0]:  #573 (line in Coconut source)
        return GLogFunc(  #573 (line in Coconut source)
            lambda stack, msg: self.log(stack, msg).__bind__(lambda _: other.log(stack, msg)))  #574 (line in Coconut source)


    @_coconut_tco  #577 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_Msg_0]) -> GLogFunc[T.Any]:  #577 (line in Coconut source)
        return _coconut_tail_call_of(contramapGLogFunc)(func, self)  #577 (line in Coconut source)


    def __repr__(self) -> str:  #579 (line in Coconut source)
        return "<GLogFunc>"  #579 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log',))  #579 (line in Coconut source)

_coconut_typevar_Msg_1 = _coconut.typing.TypeVar("_coconut_typevar_Msg_1", infer_variance=True)  #582 (line in Coconut source)

def mkGLogFunc(func: _coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_1], IO[Unit]]) -> GLogFunc[_coconut_typevar_Msg_1]:  #582 (line in Coconut source)
    """
    mkGLogFunc :: (CallStack -> msg -> IO ()) -> GLogFunc msg
    """  #585 (line in Coconut source)
    return GLogFunc(func)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGLogFunc)  #582 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #589 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #589 (line in Coconut source)

def contramapGLogFunc(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], log: GLogFunc[_coconut_typevar_B_0]) -> GLogFunc[_coconut_typevar_A_0]:  #589 (line in Coconut source)
    """
    contramapGLogFunc :: (a -> b) -> GLogFunc b -> GLogFunc a
    """  #592 (line in Coconut source)
    return GLogFunc(lambda stack, msg: log.log(stack, func(msg)))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapGLogFunc)  #589 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #596 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #596 (line in Coconut source)

def contramapMaybeGLogFunc(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Maybe[_coconut_typevar_B_1]], log: GLogFunc[_coconut_typevar_B_1]) -> GLogFunc[_coconut_typevar_A_1]:  #596 (line in Coconut source)
    """
    contramapMaybeGLogFunc :: (a -> Maybe b) -> GLogFunc b -> GLogFunc a
    -- only logs the messages for which func gives something
    """  #600 (line in Coconut source)
    return GLogFunc(lambda stack, msg: _log_maybe(log, stack, func(msg)))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapMaybeGLogFunc)  #596 (line in Coconut source)


if TYPE_CHECKING:  #604 (line in Coconut source)
    @_coconut_tco  #604 (line in Coconut source)
    def _log_maybe(log: GLogFunc[T.Any], stack: CallStack, msg: Maybe[T.Any]) -> IO[Unit]:  #604 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #606 (line in Coconut source)
        if _coconut.isinstance(msg, Just):  #606 (line in Coconut source)
            _coconut_case_msg_0 = _coconut.fields_of(Just)(msg)[0]  #606 (line in Coconut source)
            return log.log(stack, _coconut_case_msg_0)  #606 (line in Coconut source)
        return IO.__pure__(())  #607 (line in Coconut source)


#: class HasGLogFunc env where
#:     type GMsg env
#:     gLogFuncL :: Lens' env (GLogFunc (GMsg env))
else:  #604 (line in Coconut source)
    @_coconut_tco  #604 (line in Coconut source)
    @_coconut_match_params('3 log, stack, msg', {"log": 'GLogFunc[T.Any]', "stack": 'CallStack', "msg": 'Maybe[T.Any]', "return": 'IO[Unit]'})  #605 (line in Coconut source)
    def _log_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #604 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #604 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #604 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #604 (line in Coconut source)
        if not _coconut_match_check_6:  #606 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("log" not in _coconut_match_kwargs) and ("stack" not in _coconut_match_kwargs):  #606 (line in Coconut source)
                _coconut_match_set_name_log = _coconut_match_args[0]  #606 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #606 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #606 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just):  #606 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #606 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #606 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_32[0]  #606 (line in Coconut source)
                        if not _coconut_match_kwargs:  #606 (line in Coconut source)
                            _coconut_match_check_6 = True  #606 (line in Coconut source)
            if _coconut_match_check_6:  #606 (line in Coconut source)
                log = _coconut_match_set_name_log  #606 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #606 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #606 (line in Coconut source)

                return _coconut_tail_call_of(log.log)(stack, msg)  #606 (line in Coconut source)

        if not _coconut_match_check_6:  #607 (line in Coconut source)
            if _coconut_match_args_len == 3:  #607 (line in Coconut source)
                if not _coconut_match_kwargs:  #607 (line in Coconut source)
                    _coconut_match_check_6 = True  #607 (line in Coconut source)
            if _coconut_match_check_6:  #607 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #607 (line in Coconut source)






        if _coconut_match_check_6 is False:  #604 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_maybe:', _coconut_match_args, _coconut_match_kwargs)  #604 (line in Coconut source)




gLogFuncL: Lens = has(GLogFunc, "HasGLogFunc", "__gLogFuncL__")  #613 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #613 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def glog(msg: T.Any) -> T.Any:  #616 (line in Coconut source)
    """
    glog :: (MonadIO m, HasCallStack, HasGLogFunc env, MonadReader env m) => GMsg env -> m ()
    """  #619 (line in Coconut source)
    stack = _here("glog")  #620 (line in Coconut source)
    return _coconut_tail_call_of(view(gLogFuncL).__bind__)(lambda log: liftIO(log.log(stack, msg)))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glog)  #616 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def getLogLevel(msg: T.Any) -> LogLevel:  #624 (line in Coconut source)
    """
    class HasLogLevel msg where
        getLogLevel :: msg -> LogLevel
    -- the __getLogLevel__ method
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(method(msg, "__getLogLevel__"))()  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLogLevel)  #624 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def getLogSource(msg: T.Any) -> LogSource:  #633 (line in Coconut source)
    """
    class HasLogSource msg where
        getLogSource :: msg -> LogSource
    -- the __getLogSource__ method (or "", for messages without one)
    """  #638 (line in Coconut source)
    if (defines)(msg, "__getLogSource__"):  #639 (line in Coconut source)
        return _coconut_tail_call_of(method(msg, "__getLogSource__"))()  #639 (line in Coconut source)
    return ""  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLogSource)  #633 (line in Coconut source)


def gLogFuncClassic(log: LogFunc) -> GLogFunc[T.Any]:  #642 (line in Coconut source)
    """
    gLogFuncClassic :: (HasLogLevel msg, HasLogSource msg, Display msg) => LogFunc -> GLogFunc msg
    -- logs messages that know their level, and can be displayed, as text
    """  #646 (line in Coconut source)
    return GLogFunc(lambda stack, msg: log.unLogFunc(stack, getLogSource(msg), getLogLevel(msg), display(msg)))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gLogFuncClassic)  #642 (line in Coconut source)


__all__ = [  #650 (line in Coconut source)
    "LevelDebug",  #651 (line in Coconut source)
    "LevelError",  #652 (line in Coconut source)
    "LevelInfo",  #653 (line in Coconut source)
    "LevelOther",  #654 (line in Coconut source)
    "LevelWarn",  #655 (line in Coconut source)
    "LogLevel",  #656 (line in Coconut source)
    "LogSource",  #657 (line in Coconut source)
    "CallStack",  #658 (line in Coconut source)
    "LogColors",  #659 (line in Coconut source)
    "LogOptions",  #660 (line in Coconut source)
    "logOptionsMemory",  #661 (line in Coconut source)
    "logOptionsHandle",  #662 (line in Coconut source)
    "setLogMinLevel",  #663 (line in Coconut source)
    "setLogMinLevelIO",  #664 (line in Coconut source)
    "setLogVerboseFormat",  #665 (line in Coconut source)
    "setLogVerboseFormatIO",  #666 (line in Coconut source)
    "setLogTerminal",  #667 (line in Coconut source)
    "setLogUseTime",  #668 (line in Coconut source)
    "setLogUseColor",  #669 (line in Coconut source)
    "setLogUseLoc",  #670 (line in Coconut source)
    "setLogFormat",  #671 (line in Coconut source)
    "setLogLevelColors",  #672 (line in Coconut source)
    "setLogSecondaryColor",  #673 (line in Coconut source)
    "setLogAccentColors",  #674 (line in Coconut source)
    "LogFunc",  #675 (line in Coconut source)
    "mkLogFunc",  #676 (line in Coconut source)
    "logFuncL",  #677 (line in Coconut source)
    "displayCallStack",  #678 (line in Coconut source)
    "newLogFunc",  #679 (line in Coconut source)
    "withLogFunc",  #680 (line in Coconut source)
    "logGeneric",  #681 (line in Coconut source)
    "logDebug",  #682 (line in Coconut source)
    "logInfo",  #683 (line in Coconut source)
    "logWarn",  #684 (line in Coconut source)
    "logError",  #685 (line in Coconut source)
    "logOther",  #686 (line in Coconut source)
    "logDebugS",  #687 (line in Coconut source)
    "logInfoS",  #688 (line in Coconut source)
    "logWarnS",  #689 (line in Coconut source)
    "logErrorS",  #690 (line in Coconut source)
    "logOtherS",  #691 (line in Coconut source)
    "logSticky",  #692 (line in Coconut source)
    "logStickyDone",  #693 (line in Coconut source)
    "noLogging",  #694 (line in Coconut source)
    "logFuncUseColorL",  #695 (line in Coconut source)
    "logFuncLogLevelColorsL",  #696 (line in Coconut source)
    "logFuncSecondaryColorL",  #697 (line in Coconut source)
    "logFuncAccentColorsL",  #698 (line in Coconut source)
    "GLogFunc",  #699 (line in Coconut source)
    "mkGLogFunc",  #700 (line in Coconut source)
    "contramapGLogFunc",  #701 (line in Coconut source)
    "contramapMaybeGLogFunc",  #702 (line in Coconut source)
    "gLogFuncL",  #703 (line in Coconut source)
    "glog",  #704 (line in Coconut source)
    "getLogLevel",  #705 (line in Coconut source)
    "getLogSource",  #706 (line in Coconut source)
    "gLogFuncClassic"]  #707 (line in Coconut source)
