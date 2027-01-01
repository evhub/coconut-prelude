#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x466aff4a

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)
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
from prelude.Control.Monad.Logger import LevelDebug  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelInfo  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelOther  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelWarn  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogLevel  #37 (line in Coconut source)
from prelude.Control.Monad.Logger import LogSource  #37 (line in Coconut source)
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


class LogColors(_coconut.NamedTuple("LogColors", [("logColorLogLevels", '_coconut.typing.Callable[[LogLevel], Utf8Builder]'), ("logColorSecondary", 'Utf8Builder'), ("logColorAccents", '_coconut.typing.Callable[[int], Utf8Builder]')])):  #61 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_0, LevelDebug if TYPE_CHECKING or _coconut_type(LevelDebug) is _coconut_type else _coconut_checkable(LevelDebug)):  #75 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, LevelDebug, 'LevelDebug', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, LevelDebug, 'LevelDebug', 0, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)

                return "\x1b[32m"  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LevelInfo if TYPE_CHECKING or _coconut_type(LevelInfo) is _coconut_type else _coconut_checkable(LevelInfo)):  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LevelInfo, 'LevelInfo', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, LevelInfo, 'LevelInfo', 0, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)

                return "\x1b[34m"  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, LevelWarn if TYPE_CHECKING or _coconut_type(LevelWarn) is _coconut_type else _coconut_checkable(LevelWarn)):  #77 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, LevelWarn, 'LevelWarn', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #77 (line in Coconut source)
                        _coconut_match_check_0 = None  #77 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, LevelWarn, 'LevelWarn', 0, ())  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)

                return "\x1b[33m"  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LevelError if TYPE_CHECKING or _coconut_type(LevelError) is _coconut_type else _coconut_checkable(LevelError)):  #78 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, LevelError, 'LevelError', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #78 (line in Coconut source)
                        _coconut_match_check_0 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, LevelError, 'LevelError', 0, ())  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)

                return "\x1b[31m"  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LevelOther if TYPE_CHECKING or _coconut_type(LevelOther) is _coconut_type else _coconut_checkable(LevelOther)):  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, LevelOther, 'LevelOther', 1, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)

                return "\x1b[35m"  #79 (line in Coconut source)



        if not _coconut_match_check_0:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_color', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #73 (line in Coconut source)




_default_colors = LogColors(_level_color, "\x1b[90m", lambda _: "\x1b[92m")  #82 (line in Coconut source)

_reset = "\x1b[0m"  #84 (line in Coconut source)


class LogOptions(_coconut.NamedTuple("LogOptions", [("logMinLevel", 'IO[LogLevel]'), ("logVerboseFormat", 'IO[bool]'), ("logTerminal", 'bool'), ("logUseTime", 'bool'), ("logUseColor", 'bool'), ("logColors", 'LogColors'), ("logUseLoc", 'bool'), ("logFormat", '_coconut.typing.Callable[[Utf8Builder], Utf8Builder]'), ("logSend", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #87 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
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


logOptionsMemory: T.Any = liftIO(  #122 (line in Coconut source)
    newIORef("").__fmap__(lambda ref: (ref, _memory_options(ref))))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


def _can_encode(h: Handle, text: str) -> bool:  #127 (line in Coconut source)
    try:  #128 (line in Coconut source)
        text.encode(getattr(h, "encoding", None) or "utf-8")  #129 (line in Coconut source)
    except UnicodeEncodeError:  #130 (line in Coconut source)
        return False  #131 (line in Coconut source)
    return True  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_encode)  #127 (line in Coconut source)


def _write(h: Handle, text: str) -> (_coconut.typing.Tuple[()]):  #135 (line in Coconut source)
    h.write(text)  #136 (line in Coconut source)
    h.flush()  #137 (line in Coconut source)
    return ()  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #135 (line in Coconut source)


_plain_quotes = str.maketrans("‘’", "`'")  #141 (line in Coconut source)


def _handle_options(h: Handle, verbose: bool) -> LogOptions:  #144 (line in Coconut source)
    terminal = h.isatty()  #145 (line in Coconut source)
    unicode = _can_encode(h, "‘’")  #146 (line in Coconut source)
    return LogOptions(  #147 (line in Coconut source)
        logMinLevel=IO.__pure__(LevelDebug() if verbose else LevelInfo()),  #148 (line in Coconut source)
        logVerboseFormat=IO.__pure__(verbose),  #149 (line in Coconut source)
        logTerminal=terminal,  #150 (line in Coconut source)
        logUseTime=verbose,  #151 (line in Coconut source)
        logUseColor=verbose and terminal,  #152 (line in Coconut source)
        logColors=_default_colors,  #153 (line in Coconut source)
        logUseLoc=verbose,  #154 (line in Coconut source)
        logFormat=ident,  #155 (line in Coconut source)
        logSend=lambda text: IO(  #156 (line in Coconut source)
            lambda: _write(h, text if unicode else text.translate(_plain_quotes))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_options)  #144 (line in Coconut source)


@lifted  #162 (line in Coconut source)
@_coconut_tco  #163 (line in Coconut source)
@_coconut_lazy_annotated  #163 (line in Coconut source)
def logOptionsHandle(h: Handle, verbose: bool) -> IO[LogOptions]:  #163 (line in Coconut source)
    """
    logOptionsHandle :: MonadIO m => Handle -> Bool -> m LogOptions
    -- options for logging to a handle. If it's verbose, debugging messages
    --  are logged, with times, levels, places, and (in a terminal) colors
    """  #168 (line in Coconut source)
    if not h.closed and h.writable():  #171 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: _handle_options(h, verbose))  #170 (line in Coconut source)
    return _coconut_tail_call_of(ioError)(  #172 (line in Coconut source)
            mkIOError(illegalOperationErrorType, "logOptionsHandle", Just(h), nothing))  #173 (line in Coconut source)



@_coconut_tco  #178 (line in Coconut source)
def setLogMinLevel(level: LogLevel, options: LogOptions) -> LogOptions:  #178 (line in Coconut source)
    """
    setLogMinLevel :: LogLevel -> LogOptions -> LogOptions
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(setLogMinLevelIO)(IO.__pure__(level), options)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogMinLevel)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def setLogMinLevelIO(get_level: IO[LogLevel], options: LogOptions) -> LogOptions:  #185 (line in Coconut source)
    """
    setLogMinLevelIO :: IO LogLevel -> LogOptions -> LogOptions
    -- for a level that can change
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logMinLevel=get_level)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogMinLevelIO)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def setLogVerboseFormat(verbose: bool, options: LogOptions) -> LogOptions:  #193 (line in Coconut source)
    """
    setLogVerboseFormat :: Bool -> LogOptions -> LogOptions
    -- whether to say the level of each message, and the time
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(setLogVerboseFormatIO)(IO.__pure__(verbose), options)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogVerboseFormat)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def setLogVerboseFormatIO(get_verbose: IO[bool], options: LogOptions) -> LogOptions:  #201 (line in Coconut source)
    """
    setLogVerboseFormatIO :: IO Bool -> LogOptions -> LogOptions
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logVerboseFormat=get_verbose)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogVerboseFormatIO)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def setLogTerminal(terminal: bool, options: LogOptions) -> LogOptions:  #208 (line in Coconut source)
    """
    setLogTerminal :: Bool -> LogOptions -> LogOptions
    -- whether it's a terminal, where sticky messages can be erased
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logTerminal=terminal)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogTerminal)  #208 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def setLogUseTime(use_time: bool, options: LogOptions) -> LogOptions:  #216 (line in Coconut source)
    """
    setLogUseTime :: Bool -> LogOptions -> LogOptions
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logUseTime=use_time)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogUseTime)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def setLogUseColor(use_color: bool, options: LogOptions) -> LogOptions:  #223 (line in Coconut source)
    """
    setLogUseColor :: Bool -> LogOptions -> LogOptions
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logUseColor=use_color)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogUseColor)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def setLogUseLoc(use_loc: bool, options: LogOptions) -> LogOptions:  #230 (line in Coconut source)
    """
    setLogUseLoc :: Bool -> LogOptions -> LogOptions
    -- whether to say where in the program each message is from
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logUseLoc=use_loc)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogUseLoc)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def setLogFormat(func: _coconut.typing.Callable[[Utf8Builder], Utf8Builder], options: LogOptions) -> LogOptions:  #238 (line in Coconut source)
    """
    setLogFormat :: (Utf8Builder -> Utf8Builder) -> LogOptions -> LogOptions
    -- applied to each message
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logFormat=func)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogFormat)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def setLogLevelColors(func: _coconut.typing.Callable[[LogLevel], Utf8Builder], options: LogOptions) -> LogOptions:  #246 (line in Coconut source)
    """
    setLogLevelColors :: (LogLevel -> Utf8Builder) -> LogOptions -> LogOptions
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logColors=options.logColors._replace(logColorLogLevels=func))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogLevelColors)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def setLogSecondaryColor(color: Utf8Builder, options: LogOptions) -> LogOptions:  #253 (line in Coconut source)
    """
    setLogSecondaryColor :: Utf8Builder -> LogOptions -> LogOptions
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logColors=options.logColors._replace(logColorSecondary=color))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogSecondaryColor)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def setLogAccentColors(func: _coconut.typing.Callable[[int], Utf8Builder], options: LogOptions) -> LogOptions:  #260 (line in Coconut source)
    """
    setLogAccentColors :: (Int -> Utf8Builder) -> LogOptions -> LogOptions
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(logColors=options.logColors._replace(logColorAccents=func))  #264 (line in Coconut source)


# LogFuncs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogAccentColors)  #260 (line in Coconut source)


class LogFunc(_coconut.NamedTuple("LogFunc", [("unLogFunc", '_Log'), ("lfOptions", '_coconut.typing.Optional[LogOptions]')])):  #270 (line in Coconut source)
    """
    data LogFunc
    -- what to do with a message, given where it's from, its source, and its
    --  level. A Monoid: log <> other logs to both, and mempty doesn't log
    """  #275 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('unLogFunc', 'lfOptions')  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        unLogFunc: _Log  #270 (line in Coconut source)
        lfOptions: _coconut.typing.Optional[LogOptions]  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLogFunc, lfOptions,) = _coconut.data_field_getters(2)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    def __new__(cls, unLogFunc: _Log, lfOptions: _coconut.typing.Optional[LogOptions]=None):  #270 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unLogFunc, lfOptions))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #270 (line in Coconut source)
        _field_defaults = {"lfOptions": __new__.__defaults__[0]}  #270 (line in Coconut source)

    @staticmethod  #276 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def __mempty__() -> LogFunc:  #277 (line in Coconut source)
        return _coconut_tail_call_of(mkLogFunc)(lambda *_: IO.__pure__(()))  #277 (line in Coconut source)


    def __mappend__(self, other: LogFunc) -> LogFunc:  #279 (line in Coconut source)
        return LogFunc(  #279 (line in Coconut source)
            lambda stack, src, level, msg: (  #280 (line in Coconut source)
                self.unLogFunc(stack, src, level, msg).__bind__(  #281 (line in Coconut source)
                    lambda _: other.unLogFunc(stack, src, level, msg))),  #282 (line in Coconut source)
            self.lfOptions if self.lfOptions is not None else other.lfOptions)  #285 (line in Coconut source)


    def __repr__(self) -> str:  #288 (line in Coconut source)
        return "<LogFunc>"  #288 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLogFunc', 'lfOptions'))  #288 (line in Coconut source)

def mkLogFunc(func: _Log) -> LogFunc:  #291 (line in Coconut source)
    """
    mkLogFunc :: (CallStack -> LogSource -> LogLevel -> Utf8Builder -> IO ()) -> LogFunc
    """  #294 (line in Coconut source)
    return LogFunc(func)  #295 (line in Coconut source)


#: class HasLogFunc env where
#:     logFuncL :: Lens' env LogFunc
#: -- an environment that has a LogFunc in it (see RIO.has), or that's one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLogFunc)  #291 (line in Coconut source)


logFuncL: Lens = has(LogFunc, "HasLogFunc", "__logFuncL__")  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def _level_name(level: LogLevel) -> str:  #304 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther):  #306 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(LevelOther)(level))[0]  #306 (line in Coconut source)
            return name  #306 (line in Coconut source)
        return type(level).__name__[len("Level"):].lower()  #307 (line in Coconut source)


else:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'str'})  #304 (line in Coconut source)
    def _level_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        if not _coconut_match_check_1:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, LevelOther if TYPE_CHECKING or _coconut_type(LevelOther) is _coconut_type else _coconut_checkable(LevelOther)):  #306 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #306 (line in Coconut source)
                        _coconut_match_check_1 = None  #306 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, LevelOther, 'LevelOther', 1, ())  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                name = _coconut_match_set_name_name  #306 (line in Coconut source)

                return name  #306 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #307 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_12  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)
                level = _coconut_match_set_name_level  #307 (line in Coconut source)

                return _coconut_tail_call_of(type(level).__name__[len("Level"):].lower)()  #307 (line in Coconut source)



        if not _coconut_match_check_1:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #304 (line in Coconut source)




def displayCallStack(stack: CallStack) -> Utf8Builder:  #310 (line in Coconut source)
    """
    displayCallStack :: CallStack -> Utf8Builder
    -- the file and line of the outermost call
    """  #314 (line in Coconut source)
    _coconut_where_calls_0 = getCallStack(stack)  #320 (line in Coconut source)


    #: how long a time is, in the format below but with six digits after the point
    return (  #315 (line in Coconut source)
        f"{_coconut_where_calls_0[-1][1].srcLocFile}:{_coconut_where_calls_0[-1][1].srcLocStartLine}"  #316 (line in Coconut source)
        if  #317 (line in Coconut source)
        _coconut_where_calls_0 else "<no call stack found>")  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayCallStack)  #310 (line in Coconut source)


_time_length = len("2000-01-01 00:00:00.000000")  #324 (line in Coconut source)

_timestamp: IO[str] = getZonedTime.__fmap__(  #326 (line in Coconut source)
    lambda now: formatTime(defaultTimeLocale, "%F %T.%q", now)[:_time_length] + ": ")  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)


def _line(  #331 (line in Coconut source)
    options: LogOptions,  #332 (line in Coconut source)
    time: str,  #333 (line in Coconut source)
    verbose: bool,  #334 (line in Coconut source)
    stack: CallStack,  #335 (line in Coconut source)
    src: LogSource,  #336 (line in Coconut source)
    level: LogLevel,  #337 (line in Coconut source)
    msg: str  #338 (line in Coconut source)
    ) -> str:  #339 (line in Coconut source)
    def _coconut_where_color_0(escape: str) -> str:  #340 (line in Coconut source)
        return escape if options.logUseColor else ""  #354 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_color_0, None, lambda: {"str": lambda: str})  #354 (line in Coconut source)


    return "".join([  #340 (line in Coconut source)
        _coconut_where_color_0(options.logColors.logColorSecondary) + time if time else "",  #341 (line in Coconut source)
        _coconut_where_color_0(  #342 (line in Coconut source)
            options.logColors.logColorLogLevels(level)  #343 (line in Coconut source)
        ) + f"[{_level_name(level)}] " if verbose else "",  #344 (line in Coconut source)
        _coconut_where_color_0(_reset),  #345 (line in Coconut source)
        f"({src}) " if src else "",  #346 (line in Coconut source)
        options.logFormat(msg),  #347 (line in Coconut source)
        _coconut_where_color_0(  #348 (line in Coconut source)
            options.logColors.logColorSecondary  #349 (line in Coconut source)
        ) + f"\n@({displayCallStack(stack)})" if options.logUseLoc else "",  #350 (line in Coconut source)
        _coconut_where_color_0(_reset),  #351 (line in Coconut source)
        "\n"])  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #331 (line in Coconut source)


def _log_simply(options: LogOptions) -> _Log:  #357 (line in Coconut source)
    return lambda stack, src, level, msg: options.logMinLevel.__bind__(lambda least: when(  #358 (line in Coconut source)
        level >= least,  #359 (line in Coconut source)
        options.logVerboseFormat.__bind__(lambda verbose: (  #360 (line in Coconut source)
            _timestamp if verbose and options.logUseTime else IO.__pure__("")  #361 (line in Coconut source)
        ).__bind__(lambda time: options.logSend(_line(options, time, verbose, stack, src, level, msg))))))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_simply)  #357 (line in Coconut source)


_escape_sequence = _re.compile("\x1b(\\[[ -?]*.?)?", _re.DOTALL)  #366 (line in Coconut source)


def _shown_length(text: str) -> int:  #369 (line in Coconut source)
    """How many characters of text a terminal shows."""  #370 (line in Coconut source)
    return len(_escape_sequence.sub("", text))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_length)  #369 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _erase(options: LogOptions, n: int) -> IO[Unit]:  #374 (line in Coconut source)
    return _coconut_tail_call_of(options.logSend)(  #374 (line in Coconut source)
        "\b" * n + " " * n + "\b" * n)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_erase)  #374 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def _log_above(options: LogOptions, stack: CallStack, src: LogSource, level: LogLevel, msg: str, stuck: _Sticky) -> IO[_Sticky]:  #379 (line in Coconut source)
        """Logs a message, given what's stuck at the bottom, for what's stuck there then."""  #379 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #379 (line in Coconut source)
            if _coconut.isinstance(level, _coconut.unhandled_data_type(LevelOther, 1)[0] or LevelOther):  #379 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(LevelOther)(level))[0]  #379 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 == "sticky-done":  #379 (line in Coconut source)
                    if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #379 (line in Coconut source)
                        pass  #379 (line in Coconut source)
                    else:  #379 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #379 (line in Coconut source)
                elif _coconut_exhaustiveness_field_0 == "sticky":  #379 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #379 (line in Coconut source)
                    if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #379 (line in Coconut source)
                        pass  #379 (line in Coconut source)
                    else:  #379 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #379 (line in Coconut source)
                else:  #379 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #379 (line in Coconut source)
                    if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #379 (line in Coconut source)
                        pass  #379 (line in Coconut source)
                    else:  #379 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                _coconut.match_unhandled(level)  #379 (line in Coconut source)
                if _coconut.isinstance(stuck, _coconut.tuple) and _coconut.len(stuck) == 2:  #379 (line in Coconut source)
                    pass  #379 (line in Coconut source)
                else:  #379 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stuck, stuck if not _coconut.isinstance(stuck, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #379 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stuck,)))  #391 (line in Coconut source)
        _coconut_case_item_0 = stuck  #391 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther) and _coconut.bool():  #391 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(LevelOther)(level))[0]  #391 (line in Coconut source)
            assert _coconut_case_item_1 == "sticky-done"  #391 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #391 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #391 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #391 (line in Coconut source)
            return _erase(options, _coconut_case_n_0).__bind__(  #392 (line in Coconut source)
                lambda _: _log_simply(options)(stack, src, LevelInfo(), msg)  #393 (line in Coconut source)
                ).__fmap__(lambda _: ("", 0))  #394 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stuck,)))  #395 (line in Coconut source)
        _coconut_case_item_2 = stuck  #395 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther) and _coconut.bool():  #395 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(LevelOther)(level))[0]  #395 (line in Coconut source)
            assert _coconut_case_item_3 == "sticky"  #395 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #395 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #395 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #395 (line in Coconut source)
            return _erase(options, _coconut_case_n_1).__bind__(  #396 (line in Coconut source)
                lambda _: options.logSend(msg)  #397 (line in Coconut source)
                ).__fmap__(lambda _: (msg, _shown_length(msg)))  #398 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stuck,)))  #399 (line in Coconut source)
        if _coconut.isinstance(stuck, _coconut.abc.Sequence) and not _coconut.isinstance(stuck, (_coconut.str, _coconut.bytes)) and _coconut.len(stuck) == 2:  #399 (line in Coconut source)
            sticky = stuck[0]  # pyright: ignore[reportGeneralTypeIssues]  #399 (line in Coconut source)
            _coconut_case_n_2 = stuck[1]  # pyright: ignore[reportGeneralTypeIssues]  #399 (line in Coconut source)
            _coconut_case_stuck_0 = stuck  #399 (line in Coconut source)
            return options.logMinLevel.__bind__(lambda least: (  #400 (line in Coconut source)
                _erase(options, _coconut_case_n_2)  #401 (line in Coconut source)
                .__bind__(lambda _: _log_simply(options)(stack, src, level, msg))  #402 (line in Coconut source)
                .__bind__(lambda _: unless(not sticky, options.logSend(sticky)))  #403 (line in Coconut source)
                .__fmap__(lambda _: _coconut_case_stuck_0)  #404 (line in Coconut source)
                if level >= least  #405 (line in Coconut source)
                else IO.__pure__(_coconut_case_stuck_0)))  #406 (line in Coconut source)


        raise _coconut.NotImplementedError  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('0 options, stack, src, level, msg, stuck', {"options": 'LogOptions', "stack": 'CallStack', "src": 'LogSource', "level": 'LogLevel', "msg": 'str', "stuck": '_Sticky', "return": 'IO[_Sticky]'})  #379 (line in Coconut source)
    def _log_above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """Logs a message, given what's stuck at the bottom, for what's stuck there then."""  #379 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if not TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_sentinel  #379 (line in Coconut source)
        if not _coconut_match_check_2:  #391 (line in Coconut source)
            if not TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], LevelOther if TYPE_CHECKING or _coconut_type(LevelOther) is _coconut_type else _coconut_checkable(LevelOther))) if _coconut_match_args_len == 6 else False  #391 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[5]) if (_coconut.isinstance(_coconut_match_args[5], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[5], _coconut.list) or _coconut.isinstance(_coconut_match_args[5], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[5], "ndim", 1) != 0)) else -1) if _coconut_case_fact_0 else -1  #391 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #391 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("options" not in _coconut_match_kwargs) and ("stack" not in _coconut_match_kwargs) and ("src" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #391 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_args[1]  #391 (line in Coconut source)
                    _coconut_match_set_name_src = _coconut_match_args[2]  #391 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #391 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[4]  #391 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[5]  #391 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, LevelOther if TYPE_CHECKING or _coconut_type(LevelOther) is _coconut_type else _coconut_checkable(LevelOther)))) and ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #391 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_14, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_15[1]  #391 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == "sticky-done"):  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_2 = True  #391 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #391 (line in Coconut source)
                            _coconut_match_check_2 = None  #391 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_14, LevelOther, 'LevelOther', 1, ())  #391 (line in Coconut source)
                if _coconut_match_check_2:  #391 (line in Coconut source)
                    options = _coconut_match_set_name_options  #391 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #391 (line in Coconut source)
                    src = _coconut_match_set_name_src  #391 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #391 (line in Coconut source)
                    n = _coconut_match_set_name_n  #391 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #391 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(options, stack, src, LevelOther("sticky-done"), msg, (_, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)

                    return _coconut_tail_call_of(_erase(options, n).__bind__(  #392 (line in Coconut source)
                        lambda _: _log_simply(options)(stack, src, LevelInfo(), msg)  #393 (line in Coconut source)
                        ).__fmap__)(lambda _: ("", 0))  #394 (line in Coconut source)

        if not _coconut_match_check_2:  #395 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #395 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("options" not in _coconut_match_kwargs) and ("msg" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #395 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3]  #395 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_args[4]  #395 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[5]  #395 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, LevelOther if TYPE_CHECKING or _coconut_type(LevelOther) is _coconut_type else _coconut_checkable(LevelOther)))) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #395 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, LevelOther, 'LevelOther', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #395 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17[1]  #395 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[0] == "sticky"):  #395 (line in Coconut source)
                            if not _coconut_match_kwargs:  #395 (line in Coconut source)
                                _coconut_match_check_2 = True  #395 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #395 (line in Coconut source)
                            _coconut_match_check_2 = None  #395 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_16, LevelOther, 'LevelOther', 1, ())  #395 (line in Coconut source)
                if _coconut_match_check_2:  #395 (line in Coconut source)
                    options = _coconut_match_set_name_options  #395 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #395 (line in Coconut source)
                    n = _coconut_match_set_name_n  #395 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #395 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(options, _, _, LevelOther("sticky"), msg, (_, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #395 (line in Coconut source)

                    return _coconut_tail_call_of(_erase(options, n).__bind__(  #396 (line in Coconut source)
                        lambda _: options.logSend(msg)  #397 (line in Coconut source)
                        ).__fmap__)(lambda _: (msg, _shown_length(msg)))  #398 (line in Coconut source)

        if not _coconut_match_check_2:  #399 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stack" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("src" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("msg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("stuck" in _coconut_match_kwargs)):  #399 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #399 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stack")  #399 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("src")  #399 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("level")  #399 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("msg")  #399 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("stuck")  #399 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #399 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_19  #399 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_20  #399 (line in Coconut source)
                    _coconut_match_set_name_src = _coconut_match_temp_21  #399 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_22  #399 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_23  #399 (line in Coconut source)
                    _coconut_match_set_name_stuck = _coconut_match_temp_24  #399 (line in Coconut source)
                    _coconut_match_set_name_sticky = _coconut_match_temp_24[0]  #399 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_24[1]  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_2 = True  #399 (line in Coconut source)
            if _coconut_match_check_2:  #399 (line in Coconut source)
                options = _coconut_match_set_name_options  #399 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #399 (line in Coconut source)
                src = _coconut_match_set_name_src  #399 (line in Coconut source)
                level = _coconut_match_set_name_level  #399 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #399 (line in Coconut source)
                stuck = _coconut_match_set_name_stuck  #399 (line in Coconut source)
                sticky = _coconut_match_set_name_sticky  #399 (line in Coconut source)
                n = _coconut_match_set_name_n  #399 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #399 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(options, stack, src, level, msg, (sticky, n) as stuck)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)

                return _coconut_tail_call_of(options.logMinLevel.__bind__)(lambda least: (  #400 (line in Coconut source)
                    _erase(options, n)  #401 (line in Coconut source)
                    .__bind__(lambda _: _log_simply(options)(stack, src, level, msg))  #402 (line in Coconut source)
                    .__bind__(lambda _: unless(not sticky, options.logSend(sticky)))  #403 (line in Coconut source)
                    .__fmap__(lambda _: stuck)  #404 (line in Coconut source)
                    if level >= least  #405 (line in Coconut source)
                    else IO.__pure__(stuck)))  #406 (line in Coconut source)



        if not _coconut_match_check_2:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_above', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #379 (line in Coconut source)




if TYPE_CHECKING:  #410 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    def _not_sticky(level: LogLevel) -> LogLevel:  #410 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
        if _coconut.isinstance(level, LevelOther) and _coconut.bool():  #412 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(LevelOther)(level))[0]  #412 (line in Coconut source)
            assert (_coconut_case_item_4 == "sticky" or _coconut_case_item_4 == "sticky-done")  #412 (line in Coconut source)
            return LevelInfo()  #412 (line in Coconut source)
        return level  #413 (line in Coconut source)


else:  #410 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'LogLevel'})  #410 (line in Coconut source)
    def _not_sticky(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #410 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
        if not _coconut_match_check_3:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, LevelOther if TYPE_CHECKING or _coconut_type(LevelOther) is _coconut_type else _coconut_checkable(LevelOther)):  #412 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, LevelOther, 'LevelOther', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #412 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_3 = True  #412 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #412 (line in Coconut source)
                        _coconut_match_check_3 = None  #412 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_25, LevelOther, 'LevelOther', 1, ())  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                _coconut_match_check_3 = False  #412 (line in Coconut source)
                if not _coconut_match_check_3:  #412 (line in Coconut source)
                    if _coconut_match_temp_27 == "sticky":  #412 (line in Coconut source)
                        _coconut_match_check_3 = True  #412 (line in Coconut source)

                if not _coconut_match_check_3:  #412 (line in Coconut source)
                    if _coconut_match_temp_27 == "sticky-done":  #412 (line in Coconut source)
                        _coconut_match_check_3 = True  #412 (line in Coconut source)

            if _coconut_match_check_3:  #412 (line in Coconut source)

                return _coconut_tail_call_of(LevelInfo)()  #412 (line in Coconut source)

        if not _coconut_match_check_3:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #413 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_28  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_3 = True  #413 (line in Coconut source)
            if _coconut_match_check_3:  #413 (line in Coconut source)
                level = _coconut_match_set_name_level  #413 (line in Coconut source)

                return level  #413 (line in Coconut source)



        if not _coconut_match_check_3:  #410 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not_sticky', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #410 (line in Coconut source)




def _sticky_log_func(options: LogOptions, var: MVar[_Sticky]) -> LogFunc:  #416 (line in Coconut source)
    return LogFunc(  #416 (line in Coconut source)
        lambda stack, src, level, msg: modifyMVar_(  #417 (line in Coconut source)
            var, lambda stuck: _log_above(options, stack, src, level, msg, stuck)),  #418 (line in Coconut source)
        options)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sticky_log_func)  #416 (line in Coconut source)


@lifted  #424 (line in Coconut source)
@_coconut_tco  #425 (line in Coconut source)
@_coconut_lazy_annotated  #425 (line in Coconut source)
def newLogFunc(options: LogOptions) -> IO[(_coconut.typing.Tuple[LogFunc, IO[Unit]])]:  #425 (line in Coconut source)
    """
    newLogFunc :: (MonadIO n, MonadIO m) => LogOptions -> n (LogFunc, m ())
    -- a LogFunc, and what to do when it's done with. Better to use
    --  withLogFunc, unless its form doesn't fit
    """  #430 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            var = _coconut.typing.cast(_coconut.typing.Any, None)  #431 (line in Coconut source)
        else:  #431 (line in Coconut source)
            try: var = _coconut_lambda_locals_0['var'] if 'var' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #431 (line in Coconut source)
            except _coconut.NameError: pass  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(when(bool(sticky), options.logSend("\n"))) for [sticky, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #435 (line in Coconut source)
        else:  #431 (line in Coconut source)
            @_coconut_tco  #431 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #431 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)
                if TYPE_CHECKING:  #431 (line in Coconut source)
                    _coconut_match_set_name_sticky = _coconut.unmatched  #431 (line in Coconut source)
                    sticky = _coconut.unmatched  #435 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #431 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((sticky, _))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #431 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 2)):  #431 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((sticky, _))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
                _coconut_match_set_name_sticky = _coconut_match_temp_29[0]  #431 (line in Coconut source)
                if _coconut_match_kwargs:  #431 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((sticky, _))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
                sticky = _coconut_match_set_name_sticky  #431 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #431 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sticky, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #431 (line in Coconut source)
                return _coconut_tail_call_of(when)(bool(sticky), options.logSend("\n"))  #435 (line in Coconut source)

        return _coconut_lambda_0  #431 (line in Coconut source)
    if options.logTerminal:  #438 (line in Coconut source)
        return _coconut_tail_call_of(newMVar(_nothing_stuck).__fmap__)(lambda var: (  #432 (line in Coconut source)
                _sticky_log_func(options, var),  #433 (line in Coconut source)
                takeMVar(var).__bind__(  #434 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(when(bool(sticky), options.logSend("\n"))) for [sticky, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: var, ))))))))  #435 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((  #439 (line in Coconut source)
            LogFunc(  #440 (line in Coconut source)
                lambda stack, src, level, msg: _log_simply(options)(  #441 (line in Coconut source)
                    stack, src, _not_sticky(level), msg),  #442 (line in Coconut source)
                options),  #444 (line in Coconut source)
            IO.__pure__(())))  #446 (line in Coconut source)



@_coconut_tco  #451 (line in Coconut source)
def _with_log_func(options: LogOptions, inner: _coconut.typing.Callable[[LogFunc], IO[T.Any]]) -> IO[T.Any]:  #451 (line in Coconut source)
    if TYPE_CHECKING:  #452 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(inner(log)) for [log, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #452 (line in Coconut source)
    else:  #452 (line in Coconut source)
        @_coconut_tco  #452 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #452 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #452 (line in Coconut source)
            if TYPE_CHECKING:  #452 (line in Coconut source)
                _coconut_match_set_name_log = _coconut.unmatched  #452 (line in Coconut source)
                log = _coconut.unmatched  #452 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #452 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #452 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #452 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((log, _))', _coconut_match_args, _coconut_match_kwargs)  #452 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_args[0]  #452 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 2)):  #452 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((log, _))', _coconut_match_args, _coconut_match_kwargs)  #452 (line in Coconut source)
            _coconut_match_set_name_log = _coconut_match_temp_30[0]  #452 (line in Coconut source)
            if _coconut_match_kwargs:  #452 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((log, _))', _coconut_match_args, _coconut_match_kwargs)  #452 (line in Coconut source)
            log = _coconut_match_set_name_log  #452 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #452 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((log, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #452 (line in Coconut source)
            return _coconut_tail_call_of(inner)(log)  #452 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(newLogFunc(options), _coconut.operator.itemgetter((1)), (((lambda _coconut_lambda_arg_0: ([(inner(log)) for [log, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_log_func)  #451 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def withLogFunc(options: LogOptions, inner: _coconut.typing.Callable[[LogFunc], T.Any]) -> T.Any:  #455 (line in Coconut source)
    """
    withLogFunc :: MonadUnliftIO m => LogOptions -> (LogFunc -> m a) -> m a
    -- does something that can log
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(unlifted(_with_log_func, 1))(options, inner)  #460 (line in Coconut source)


# Logging:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLogFunc)  #455 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def _here(name: str) -> CallStack:  #466 (line in Coconut source)
    """The stack of a call to a function of ours, which is where it was called from."""  #467 (line in Coconut source)
    return _coconut_tail_call_of(fromCallSiteList)(((name, loc) for loc in _maybe_list(_called_from("prelude.RIO"))))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_here)  #466 (line in Coconut source)


def _maybe_list(m: Maybe[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #471 (line in Coconut source)
    return [m.x,] if (isinstance)(m, Just) else []  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_list)  #471 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _log(name: str, src: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #474 (line in Coconut source)
    stack = _here(name)  #475 (line in Coconut source)
    return _coconut_tail_call_of(view(logFuncL).__bind__)(  #476 (line in Coconut source)
        lambda log: liftIO(log.unLogFunc(stack, src, level, display(msg))))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def logGeneric(src: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #481 (line in Coconut source)
    """
    logGeneric :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> LogLevel -> Utf8Builder -> m ()
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logGeneric", src, level, msg)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logGeneric)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def logDebug(msg: T.Any) -> T.Any:  #488 (line in Coconut source)
    """
    logDebug :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logDebug", "", LevelDebug(), msg)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebug)  #488 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def logInfo(msg: T.Any) -> T.Any:  #495 (line in Coconut source)
    """
    logInfo :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logInfo", "", LevelInfo(), msg)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfo)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def logWarn(msg: T.Any) -> T.Any:  #502 (line in Coconut source)
    """
    logWarn :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logWarn", "", LevelWarn(), msg)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarn)  #502 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def logError(msg: T.Any) -> T.Any:  #509 (line in Coconut source)
    """
    logError :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Utf8Builder -> m ()
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logError", "", LevelError(), msg)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logError)  #509 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def logOther(level: str, msg: T.Any) -> T.Any:  #516 (line in Coconut source)
    """
    logOther :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Text -> Utf8Builder -> m ()
    -- with a level that isn't one of the usual ones
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logOther", "", LevelOther(level), msg)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOther)  #516 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def logDebugS(src: LogSource, msg: T.Any) -> T.Any:  #524 (line in Coconut source)
    """
    logDebugS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    -- with a source, such as the name of a part of the program
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logDebugS", src, LevelDebug(), msg)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugS)  #524 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def logInfoS(src: LogSource, msg: T.Any) -> T.Any:  #532 (line in Coconut source)
    """
    logInfoS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logInfoS", src, LevelInfo(), msg)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoS)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def logWarnS(src: LogSource, msg: T.Any) -> T.Any:  #539 (line in Coconut source)
    """
    logWarnS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logWarnS", src, LevelWarn(), msg)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnS)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def logErrorS(src: LogSource, msg: T.Any) -> T.Any:  #546 (line in Coconut source)
    """
    logErrorS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => LogSource -> Utf8Builder -> m ()
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logErrorS", src, LevelError(), msg)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorS)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def logOtherS(level: str, src: LogSource, msg: T.Any) -> T.Any:  #553 (line in Coconut source)
    """
    logOtherS :: (MonadIO m, MonadReader env m, HasLogFunc env, HasCallStack) => Text -> LogSource -> Utf8Builder -> m ()
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logOtherS", src, LevelOther(level), msg)  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherS)  #553 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def logSticky(msg: T.Any) -> T.Any:  #560 (line in Coconut source)
    """
    logSticky :: (MonadIO m, HasCallStack, MonadReader env m, HasLogFunc env) => Utf8Builder -> m ()
    -- a message that stays at the bottom, in place of the last one
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logSticky", "", LevelOther("sticky"), msg)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logSticky)  #560 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def logStickyDone(msg: T.Any) -> T.Any:  #568 (line in Coconut source)
    """
    logStickyDone :: (MonadIO m, HasCallStack, MonadReader env m, HasLogFunc env) => Utf8Builder -> m ()
    -- a message that replaces the one that's stuck at the bottom, for good
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(_log)("logStickyDone", "", LevelOther("sticky-done"), msg)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logStickyDone)  #568 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def noLogging(m: T.Any) -> T.Any:  #576 (line in Coconut source)
    """
    noLogging :: (HasLogFunc env, MonadReader env m) => m a -> m a
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(_set, logFuncL, LogFunc.__mempty__()), m)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLogging)  #576 (line in Coconut source)


def _of_options(func: _coconut.typing.Callable[[LogOptions], T.Any], default: T.Any) -> Getter:  #583 (line in Coconut source)
    return _coconut_forward_compose(to(lambda log: func(log.lfOptions) if log.lfOptions is not None else default), logFuncL)  #584 (line in Coconut source)


#: logFuncUseColorL :: HasLogFunc env => SimpleGetter env Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_options)  #583 (line in Coconut source)


logFuncUseColorL: Getter = _of_options(((lambda _coconut_obj: _coconut_obj.logUseColor) if TYPE_CHECKING else _coconut.operator.attrgetter("logUseColor")), False)  #588 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #588 (line in Coconut source)

#: logFuncLogLevelColorsL :: HasLogFunc env => SimpleGetter env (LogLevel -> Utf8Builder)
logFuncLogLevelColorsL: Getter = _of_options(  #591 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.logColors.logColorLogLevels) if TYPE_CHECKING else _coconut.operator.attrgetter("logColors.logColorLogLevels")), _default_colors.logColorLogLevels)  #592 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #591 (line in Coconut source)

#: logFuncSecondaryColorL :: HasLogFunc env => SimpleGetter env Utf8Builder
logFuncSecondaryColorL: Getter = _of_options(  #596 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.logColors.logColorSecondary) if TYPE_CHECKING else _coconut.operator.attrgetter("logColors.logColorSecondary")), _default_colors.logColorSecondary)  #597 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #596 (line in Coconut source)

#: logFuncAccentColorsL :: HasLogFunc env => SimpleGetter env (Int -> Utf8Builder)
logFuncAccentColorsL: Getter = _of_options(  #601 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.logColors.logColorAccents) if TYPE_CHECKING else _coconut.operator.attrgetter("logColors.logColorAccents")), _default_colors.logColorAccents)  #602 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #601 (line in Coconut source)


# Messages of any type:


_coconut_typevar_Msg_0 = _coconut.typing.TypeVar("_coconut_typevar_Msg_0", infer_variance=True)  #609 (line in Coconut source)
if TYPE_CHECKING:  #609 (line in Coconut source)
    class _coconut_data_fields_GLogFunc(_coconut.typing.Tuple['_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Msg_0]):  #609 (line in Coconut source)
        __match_args__ = ('log',)  #609 (line in Coconut source)
        def __new__(cls, log: '_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]'):  #609 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #609 (line in Coconut source)
        @_coconut.property  #609 (line in Coconut source)
        def log(self) -> '_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]':  #609 (line in Coconut source)
            raise _coconut.NotImplementedError()  #609 (line in Coconut source)
else:  #609 (line in Coconut source)
    class _coconut_data_fields_GLogFunc(_coconut.NamedTuple("GLogFunc", [("log", '_coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_Msg_0]):  #609 (line in Coconut source)
        __slots__ = ()  #609 (line in Coconut source)
class GLogFunc(_coconut_data_fields_GLogFunc[_coconut_typevar_Msg_0], _coconut.typing.Generic[_coconut_typevar_Msg_0]):  #609 (line in Coconut source)
    """
    newtype GLogFunc msg = GLogFunc (CallStack -> msg -> IO ())
    -- what to do with messages of a type of your own. A Monoid and a
    --  Contravariant
    """  #614 (line in Coconut source)
    __slots__ = ()  #609 (line in Coconut source)
    _coconut_is_data = True  #609 (line in Coconut source)
    __match_args__ = ('log',)  #609 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #609 (line in Coconut source)
    def __eq__(self, other):  #609 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #609 (line in Coconut source)
    def __hash__(self):  #609 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #609 (line in Coconut source)
    if not TYPE_CHECKING:  #609 (line in Coconut source)
        log: _coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_0], IO[Unit]]  #609 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #609 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #609 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #609 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #609 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #609 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log,) = _coconut.data_field_getters(1)  #609 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #609 (line in Coconut source)

    @staticmethod  #615 (line in Coconut source)
    def __mempty__() -> GLogFunc[T.Any]:  #616 (line in Coconut source)
        return GLogFunc(lambda *_: IO.__pure__(()))  #616 (line in Coconut source)


    def __mappend__(self, other: GLogFunc[T.Any]) -> GLogFunc[_coconut_typevar_Msg_0]:  #618 (line in Coconut source)
        return GLogFunc(  #618 (line in Coconut source)
            lambda stack, msg: self.log(stack, msg).__bind__(lambda _: other.log(stack, msg)))  #619 (line in Coconut source)


    @_coconut_tco  #622 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_Msg_0]) -> GLogFunc[T.Any]:  #622 (line in Coconut source)
        return _coconut_tail_call_of(contramapGLogFunc)(  #622 (line in Coconut source)
            func, self)  #623 (line in Coconut source)


    def __repr__(self) -> str:  #626 (line in Coconut source)
        return "<GLogFunc>"  #626 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log',))  #626 (line in Coconut source)

_coconut_typevar_Msg_1 = _coconut.typing.TypeVar("_coconut_typevar_Msg_1", infer_variance=True)  #629 (line in Coconut source)

def mkGLogFunc(func: _coconut.typing.Callable[[CallStack, _coconut_typevar_Msg_1], IO[Unit]]) -> GLogFunc[_coconut_typevar_Msg_1]:  #629 (line in Coconut source)
    """
    mkGLogFunc :: (CallStack -> msg -> IO ()) -> GLogFunc msg
    """  #632 (line in Coconut source)
    return GLogFunc(func)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGLogFunc)  #629 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #636 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #636 (line in Coconut source)

def contramapGLogFunc(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], log: GLogFunc[_coconut_typevar_B_0]) -> GLogFunc[_coconut_typevar_A_0]:  #636 (line in Coconut source)
    """
    contramapGLogFunc :: (a -> b) -> GLogFunc b -> GLogFunc a
    """  #639 (line in Coconut source)
    return GLogFunc(lambda stack, msg: log.log(stack, func(msg)))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapGLogFunc)  #636 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #643 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #643 (line in Coconut source)

def contramapMaybeGLogFunc(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Maybe[_coconut_typevar_B_1]], log: GLogFunc[_coconut_typevar_B_1]) -> GLogFunc[_coconut_typevar_A_1]:  #643 (line in Coconut source)
    """
    contramapMaybeGLogFunc :: (a -> Maybe b) -> GLogFunc b -> GLogFunc a
    -- only logs the messages for which func gives something
    """  #647 (line in Coconut source)
    return GLogFunc(lambda stack, msg: _log_maybe(log, stack, func(msg)))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapMaybeGLogFunc)  #643 (line in Coconut source)


if TYPE_CHECKING:  #651 (line in Coconut source)
    @_coconut_tco  #651 (line in Coconut source)
    def _log_maybe(log: GLogFunc[T.Any], stack: CallStack, msg: Maybe[T.Any]) -> IO[Unit]:  #651 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #653 (line in Coconut source)
        if _coconut.isinstance(msg, Just):  #653 (line in Coconut source)
            _coconut_case_msg_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(msg))[0]  #653 (line in Coconut source)
            return log.log(stack, _coconut_case_msg_0)  #653 (line in Coconut source)
        return IO.__pure__(())  #654 (line in Coconut source)


#: class HasGLogFunc env where
#:     type GMsg env
#:     gLogFuncL :: Lens' env (GLogFunc (GMsg env))
else:  #651 (line in Coconut source)
    @_coconut_tco  #651 (line in Coconut source)
    @_coconut_match_params('3 log, stack, msg', {"log": 'GLogFunc[T.Any]', "stack": 'CallStack', "msg": 'Maybe[T.Any]', "return": 'IO[Unit]'})  #651 (line in Coconut source)
    def _log_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #651 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #651 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #651 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #651 (line in Coconut source)
        if not _coconut_match_check_4:  #653 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("log" not in _coconut_match_kwargs) and ("stack" not in _coconut_match_kwargs):  #653 (line in Coconut source)
                _coconut_match_set_name_log = _coconut_match_args[0]  #653 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #653 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #653 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #653 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #653 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #653 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_32[0]  #653 (line in Coconut source)
                        if not _coconut_match_kwargs:  #653 (line in Coconut source)
                            _coconut_match_check_4 = True  #653 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #653 (line in Coconut source)
                        _coconut_match_check_4 = None  #653 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #653 (line in Coconut source)
            if _coconut_match_check_4:  #653 (line in Coconut source)
                log = _coconut_match_set_name_log  #653 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #653 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #653 (line in Coconut source)

                return _coconut_tail_call_of(log.log)(stack, msg)  #653 (line in Coconut source)

        if not _coconut_match_check_4:  #654 (line in Coconut source)
            if _coconut_match_args_len == 3:  #654 (line in Coconut source)
                if not _coconut_match_kwargs:  #654 (line in Coconut source)
                    _coconut_match_check_4 = True  #654 (line in Coconut source)
            if _coconut_match_check_4:  #654 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #654 (line in Coconut source)






        if not _coconut_match_check_4:  #651 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #651 (line in Coconut source)




gLogFuncL: Lens = has(GLogFunc, "HasGLogFunc", "__gLogFuncL__")  #660 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #660 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def glog(msg: T.Any) -> T.Any:  #663 (line in Coconut source)
    """
    glog :: (MonadIO m, HasCallStack, HasGLogFunc env, MonadReader env m) => GMsg env -> m ()
    """  #666 (line in Coconut source)
    stack = _here("glog")  #667 (line in Coconut source)
    return _coconut_tail_call_of(view(gLogFuncL).__bind__)(lambda log: liftIO(log.log(stack, msg)))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glog)  #663 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def getLogLevel(msg: T.Any) -> LogLevel:  #671 (line in Coconut source)
    """
    class HasLogLevel msg where
        getLogLevel :: msg -> LogLevel
    -- the __getLogLevel__ method
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(method(msg, "__getLogLevel__"))()  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLogLevel)  #671 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def getLogSource(msg: T.Any) -> LogSource:  #680 (line in Coconut source)
    """
    class HasLogSource msg where
        getLogSource :: msg -> LogSource
    -- the __getLogSource__ method (or "", for messages without one)
    """  #685 (line in Coconut source)
    if (defines)(msg, "__getLogSource__"):  #686 (line in Coconut source)
        return _coconut_tail_call_of(method(msg, "__getLogSource__"))()  #686 (line in Coconut source)
    return ""  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLogSource)  #680 (line in Coconut source)


def gLogFuncClassic(log: LogFunc) -> GLogFunc[T.Any]:  #689 (line in Coconut source)
    """
    gLogFuncClassic :: (HasLogLevel msg, HasLogSource msg, Display msg) => LogFunc -> GLogFunc msg
    -- logs messages that know their level, and can be displayed, as text
    """  #693 (line in Coconut source)
    return GLogFunc(  #694 (line in Coconut source)
        lambda stack, msg: log.unLogFunc(  #695 (line in Coconut source)
            stack, getLogSource(msg), getLogLevel(msg), display(msg)))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gLogFuncClassic)  #689 (line in Coconut source)


__all__ = [  #701 (line in Coconut source)
    "LevelDebug",  #702 (line in Coconut source)
    "LevelError",  #703 (line in Coconut source)
    "LevelInfo",  #704 (line in Coconut source)
    "LevelOther",  #705 (line in Coconut source)
    "LevelWarn",  #706 (line in Coconut source)
    "LogLevel",  #707 (line in Coconut source)
    "LogSource",  #708 (line in Coconut source)
    "CallStack",  #709 (line in Coconut source)
    "LogColors",  #710 (line in Coconut source)
    "LogOptions",  #711 (line in Coconut source)
    "logOptionsMemory",  #712 (line in Coconut source)
    "logOptionsHandle",  #713 (line in Coconut source)
    "setLogMinLevel",  #714 (line in Coconut source)
    "setLogMinLevelIO",  #715 (line in Coconut source)
    "setLogVerboseFormat",  #716 (line in Coconut source)
    "setLogVerboseFormatIO",  #717 (line in Coconut source)
    "setLogTerminal",  #718 (line in Coconut source)
    "setLogUseTime",  #719 (line in Coconut source)
    "setLogUseColor",  #720 (line in Coconut source)
    "setLogUseLoc",  #721 (line in Coconut source)
    "setLogFormat",  #722 (line in Coconut source)
    "setLogLevelColors",  #723 (line in Coconut source)
    "setLogSecondaryColor",  #724 (line in Coconut source)
    "setLogAccentColors",  #725 (line in Coconut source)
    "LogFunc",  #726 (line in Coconut source)
    "mkLogFunc",  #727 (line in Coconut source)
    "logFuncL",  #728 (line in Coconut source)
    "displayCallStack",  #729 (line in Coconut source)
    "newLogFunc",  #730 (line in Coconut source)
    "withLogFunc",  #731 (line in Coconut source)
    "logGeneric",  #732 (line in Coconut source)
    "logDebug",  #733 (line in Coconut source)
    "logInfo",  #734 (line in Coconut source)
    "logWarn",  #735 (line in Coconut source)
    "logError",  #736 (line in Coconut source)
    "logOther",  #737 (line in Coconut source)
    "logDebugS",  #738 (line in Coconut source)
    "logInfoS",  #739 (line in Coconut source)
    "logWarnS",  #740 (line in Coconut source)
    "logErrorS",  #741 (line in Coconut source)
    "logOtherS",  #742 (line in Coconut source)
    "logSticky",  #743 (line in Coconut source)
    "logStickyDone",  #744 (line in Coconut source)
    "noLogging",  #745 (line in Coconut source)
    "logFuncUseColorL",  #746 (line in Coconut source)
    "logFuncLogLevelColorsL",  #747 (line in Coconut source)
    "logFuncSecondaryColorL",  #748 (line in Coconut source)
    "logFuncAccentColorsL",  #749 (line in Coconut source)
    "GLogFunc",  #750 (line in Coconut source)
    "mkGLogFunc",  #751 (line in Coconut source)
    "contramapGLogFunc",  #752 (line in Coconut source)
    "contramapMaybeGLogFunc",  #753 (line in Coconut source)
    "gLogFuncL",  #754 (line in Coconut source)
    "glog",  #755 (line in Coconut source)
    "getLogLevel",  #756 (line in Coconut source)
    "getLogSource",  #757 (line in Coconut source)
    "gLogFuncClassic"]  #758 (line in Coconut source)
