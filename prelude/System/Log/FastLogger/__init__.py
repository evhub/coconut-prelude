#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8bdaa90

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/System/Log/FastLogger/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.FastLogger (the fast-logger package): writing log messages to a
file, or to stdout or stderr, a buffer at a time.

    @do
    async def main() -> IO[Unit]:
        getTime = await newTimeCache(simpleTimeFormat)
        spec = FileLogSpec("app.log", log_file_size=10 * 1024 * 1024, log_backup_number=5)
        return withTimedFastLogger(getTime, LogFile(spec, defaultBufSize), push => (
            push(time => toLogStr(time) <> " started\\n")
        ))

A FastLogger is a function from a message to an IO action. Leaving
withFastLogger (or running the action that newFastLogger returns with the
logger) writes what's still in the buffer.

With monad-logger's LoggingT, runLoggingT(m, (loc, source, level, msg) =>
push(defaultLogStr(loc, source, level, msg))) sends its messages to one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import os as _os  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.classes import bind  #24 (line in Coconut source)
from prelude.base.classes import fmap  #24 (line in Coconut source)
from prelude.base.classes import pure  #24 (line in Coconut source)
from prelude.base.classes import seqM  #24 (line in Coconut source)
from prelude.base.do_notation import do  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #28 (line in Coconut source)
from prelude.Control.Exception import bracket  #29 (line in Coconut source)
from prelude.Control.Monad import when  #30 (line in Coconut source)
from prelude.Data.IORef import IORef  #31 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #31 (line in Coconut source)
from prelude.Data.IORef import newIORef  #31 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #31 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import FormattedTime  #32 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import TimeFormat  #32 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import newTimeCache  #32 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import simpleTimeFormat  #32 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import simpleTimeFormat_  #32 (line in Coconut source)
from prelude.System.Log.FastLogger.File import FileLogSpec  #35 (line in Coconut source)
from prelude.System.Log.FastLogger.File import TimedFileLogSpec  #35 (line in Coconut source)
from prelude.System.Log.FastLogger.File import check  #35 (line in Coconut source)
from prelude.System.Log.FastLogger.File import prefixTime  #35 (line in Coconut source)
from prelude.System.Log.FastLogger.File import rotate  #35 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import BufSize  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import LoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import defaultBufSize  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import flushLogStr  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newFDLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newFileLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newFileLoggerSetN  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newStderrLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newStderrLoggerSetN  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newStdoutLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import newStdoutLoggerSetN  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import pushLogStr  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import pushLogStrLn  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import renewLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import replaceLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LoggerSet import rmLoggerSet  #38 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import LogStr  #55 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import fromLogStr  #55 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import logStrLength  #55 (line in Coconut source)
from prelude.System.Log.FastLogger.LogStr import toLogStr  #55 (line in Coconut source)


#: type FastLogger = LogStr -> IO ()
#: -- it takes anything that toLogStr does
if TYPE_CHECKING:  #65 (line in Coconut source)
    FastLogger = _coconut.TypeAliasType("FastLogger", '_coconut.typing.Callable[[T.Any], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    FastLogger = _coconut_type_alias('FastLogger', '_coconut.typing.Callable[[T.Any], IO[Unit]]', _coconut.globals())  #65 (line in Coconut source)

#: type TimedFastLogger = (FormattedTime -> LogStr) -> IO ()
if TYPE_CHECKING:  #67 (line in Coconut source)
    TimedFastLogger = _coconut.TypeAliasType("TimedFastLogger", '_coconut.typing.Callable[[_coconut.typing.Callable[[FormattedTime], T.Any]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    TimedFastLogger = _coconut_type_alias('TimedFastLogger', '_coconut.typing.Callable[[_coconut.typing.Callable[[FormattedTime], T.Any]], IO[Unit]]', _coconut.globals())  #67 (line in Coconut source)



class _coconut_union_LogType(_coconut.union_base):  #70 (line in Coconut source)
    """
    type LogType = LogType' LogStr
    data LogType' a where
        LogNone            :: LogType
        LogStdout          :: BufSize -> LogType
        LogStderr          :: BufSize -> LogType
        LogFileNoRotate    :: FilePath -> BufSize -> LogType
        LogFile            :: FileLogSpec -> BufSize -> LogType  -- a new file once it's too large
        LogFileTimedRotate :: TimedFileLogSpec -> BufSize -> LogType  -- a file for each time
        LogCallback        :: (v -> IO ()) -> IO () -> LogType' v  -- an action for a message, and one after it
    """  #81 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LogNone], _coconut.typing.Type[LogStdout], _coconut.typing.Type[LogStderr], _coconut.typing.Type[LogFileNoRotate], _coconut.typing.Type[LogFile], _coconut.typing.Type[LogFileTimedRotate], _coconut.typing.Type[LogCallback]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LogType]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('LogNone', 'LogStdout', 'LogStderr', 'LogFileNoRotate', 'LogFile', 'LogFileTimedRotate', 'LogCallback')  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LogType = _coconut.class_named(_coconut_py_str('LogType'))(_coconut_union_LogType)  #70 (line in Coconut source)
class LogNone(_coconut_union_LogType, _coconut.collections.namedtuple("LogNone", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class LogStdout(_coconut_union_LogType, _coconut.NamedTuple("LogStdout", [("size", 'BufSize')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('size',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        size: BufSize  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #83 (line in Coconut source)
class LogStderr(_coconut_union_LogType, _coconut.NamedTuple("LogStderr", [("size", 'BufSize')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('size',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        size: BufSize  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #84 (line in Coconut source)
class LogFileNoRotate(_coconut_union_LogType, _coconut.NamedTuple("LogFileNoRotate", [("path", 'str'), ("size", 'BufSize')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('path', 'size')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        path: str  #85 (line in Coconut source)
        size: BufSize  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, size,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'size'))  #85 (line in Coconut source)
class LogFile(_coconut_union_LogType, _coconut.NamedTuple("LogFile", [("spec", 'FileLogSpec'), ("size", 'BufSize')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('spec', 'size')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        spec: FileLogSpec  #86 (line in Coconut source)
        size: BufSize  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, size,) = _coconut.data_field_getters(2)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'size'))  #86 (line in Coconut source)
class LogFileTimedRotate(_coconut_union_LogType, _coconut.NamedTuple("LogFileTimedRotate", [("spec", 'TimedFileLogSpec'), ("size", 'BufSize')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('spec', 'size')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        spec: TimedFileLogSpec  #87 (line in Coconut source)
        size: BufSize  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec, size,) = _coconut.data_field_getters(2)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec', 'size'))  #87 (line in Coconut source)
class LogCallback(_coconut_union_LogType, _coconut.NamedTuple("LogCallback", [("callback", '_coconut.typing.Callable[[T.Any], IO[Unit]]'), ("flush", 'IO[Unit]')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('callback', 'flush')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        callback: _coconut.typing.Callable[[T.Any], IO[Unit]]  #88 (line in Coconut source)
        flush: IO[Unit]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (callback, flush,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('callback', 'flush'))  #88 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    LogType: _coconut.typing.TypeAlias = LogNone | LogStdout | LogStderr | LogFileNoRotate | LogFile | LogFileTimedRotate | LogCallback  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_LogType.__union_variants__ = (LogNone, LogStdout, LogStderr, LogFileNoRotate, LogFile, LogFileTimedRotate, LogCallback)  #70 (line in Coconut source)
    _coconut_union_LogType.__union__ = _coconut_union_LogType  #70 (line in Coconut source)
    LogType = _coconut_union_LogType  #70 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    _Made = _coconut.TypeAliasType("_Made", '(_coconut.typing.Tuple[FastLogger, IO[Unit]])')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _Made = _coconut_type_alias('_Made', '(_coconut.typing.Tuple[FastLogger, IO[Unit]])', _coconut.globals())  #91 (line in Coconut source)



if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def newFastLogger(kind: LogType) -> IO[_Made]:  #94 (line in Coconut source)
        """
    newFastLogger :: LogType' v -> IO (v -> IO (), IO ())
    -- a logger, and an action that writes what's in its buffer and closes it
    """  #94 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #94 (line in Coconut source)
            if _coconut.isinstance(kind, LogNone) or _coconut.isinstance(kind, LogStdout) or _coconut.isinstance(kind, LogStderr) or _coconut.isinstance(kind, LogFileNoRotate) or _coconut.isinstance(kind, LogCallback) or _coconut.isinstance(kind, LogFile) or _coconut.isinstance(kind, LogFileTimedRotate):  #94 (line in Coconut source)
                pass  #94 (line in Coconut source)
            else:  #94 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #94 (line in Coconut source)
        if _coconut.isinstance(kind, LogNone):  #100 (line in Coconut source)
            return IO.__pure__((lambda _: IO.__pure__(()), IO.__pure__(())))  #100 (line in Coconut source)
        if _coconut.isinstance(kind, LogStdout):  #101 (line in Coconut source)
            _coconut_case_size_0 = kind.size  #101 (line in Coconut source)
            return fmap(_logger, newStdoutLoggerSet(_coconut_case_size_0))  #101 (line in Coconut source)
        if _coconut.isinstance(kind, LogStderr):  #102 (line in Coconut source)
            _coconut_case_size_1 = kind.size  #102 (line in Coconut source)
            return fmap(_logger, newStderrLoggerSet(_coconut_case_size_1))  #102 (line in Coconut source)
        if _coconut.isinstance(kind, LogFileNoRotate):  #103 (line in Coconut source)
            path = kind.path  #103 (line in Coconut source)
            _coconut_case_size_2 = kind.size  #103 (line in Coconut source)
            return fmap(_logger, newFileLoggerSet(_coconut_case_size_2, path))  #103 (line in Coconut source)
        if _coconut.isinstance(kind, LogCallback):  #104 (line in Coconut source)
            callback = kind.callback  #104 (line in Coconut source)
            flush = kind.flush  #104 (line in Coconut source)
            return IO.__pure__(  #104 (line in Coconut source)
                (lambda msg: (seqM)(callback(msg), flush), IO.__pure__(())))  #105 (line in Coconut source)
        if _coconut.isinstance(kind, LogFile):  #107 (line in Coconut source)
            _coconut_case_spec_0 = kind.spec  #107 (line in Coconut source)
            _coconut_case_size_3 = kind.size  #107 (line in Coconut source)
            return _rotating(_coconut_case_spec_0, _coconut_case_size_3)  #107 (line in Coconut source)
        if _coconut.isinstance(kind, LogFileTimedRotate):  #108 (line in Coconut source)
            _coconut_case_spec_1 = kind.spec  #108 (line in Coconut source)
            _coconut_case_size_4 = kind.size  #108 (line in Coconut source)
            return _timed_rotating(_coconut_case_spec_1, _coconut_case_size_4)  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'LogType', "return": 'IO[_Made]'})  #94 (line in Coconut source)
    def newFastLogger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    newFastLogger :: LogType' v -> IO (v -> IO (), IO ())
    -- a logger, and an action that writes what's in its buffer and closes it
    """  #94 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LogNone):  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is LogNone and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, LogNone, 'LogNone', 0)  #100 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)((lambda _: IO.__pure__(()), IO.__pure__(())))  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LogStdout):  #101 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is LogStdout and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, LogStdout, 'LogStdout', 1)  #101 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_3[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                size = _coconut_match_set_name_size  #101 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_logger, newStdoutLoggerSet(size))  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, LogStderr):  #102 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is LogStderr and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, LogStderr, 'LogStderr', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_5[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                size = _coconut_match_set_name_size  #102 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_logger, newStderrLoggerSet(size))  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LogFileNoRotate):  #103 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is LogFileNoRotate and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, LogFileNoRotate, 'LogFileNoRotate', 2)  #103 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_7[1]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                path = _coconut_match_set_name_path  #103 (line in Coconut source)
                size = _coconut_match_set_name_size  #103 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_logger, newFileLoggerSet(size, path))  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LogCallback):  #104 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is LogCallback and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, LogCallback, 'LogCallback', 2)  #104 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_callback = _coconut_match_temp_9[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_flush = _coconut_match_temp_9[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                callback = _coconut_match_set_name_callback  #104 (line in Coconut source)
                flush = _coconut_match_set_name_flush  #104 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #104 (line in Coconut source)
                    (lambda msg: (seqM)(callback(msg), flush), IO.__pure__(())))  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, LogFile):  #107 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is LogFile and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, LogFile, 'LogFile', 2)  #107 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_11[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_11[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #107 (line in Coconut source)
                size = _coconut_match_set_name_size  #107 (line in Coconut source)

                return _coconut_tail_call_of(_rotating)(spec, size)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, LogFileTimedRotate):  #108 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is LogFileTimedRotate and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, LogFileTimedRotate, 'LogFileTimedRotate', 2)  #108 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_13[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_13[1]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #108 (line in Coconut source)
                size = _coconut_match_set_name_size  #108 (line in Coconut source)

                return _coconut_tail_call_of(_timed_rotating)(spec, size)  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def newFastLogger', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




@_coconut_tco  #111 (line in Coconut source)
def newFastLogger1(kind: LogType) -> IO[_Made]:  #111 (line in Coconut source)
    """
    newFastLogger1 :: LogType' v -> IO (v -> IO (), IO ())
    -- with one buffer, which here they all have
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(newFastLogger)(kind)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFastLogger1)  #111 (line in Coconut source)


def _logger(logs: LoggerSet) -> _Made:  #119 (line in Coconut source)
    return (_coconut_partial(pushLogStr, logs), rmLoggerSet(logs))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logger)  #119 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def withFastLogger(kind: LogType, use: _coconut.typing.Callable[[FastLogger], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #122 (line in Coconut source)
    """
    withFastLogger :: LogType -> (FastLogger -> IO a) -> IO a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newFastLogger(kind), _coconut.operator.itemgetter((1)), lambda made: use(made[0]))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFastLogger)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def newTimedFastLogger(  #129 (line in Coconut source)
    getTime: IO[FormattedTime],  #130 (line in Coconut source)
    kind: LogType  #131 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[TimedFastLogger, IO[Unit]])]:  #132 (line in Coconut source)
    """
    newTimedFastLogger :: IO FormattedTime -> LogType -> IO (TimedFastLogger, IO ())
    -- each message is made from the time
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_timed, getTime), newFastLogger(kind))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTimedFastLogger)  #129 (line in Coconut source)


def _timed(getTime: IO[FormattedTime], made: _Made) -> (_coconut.typing.Tuple[TimedFastLogger, IO[Unit]]):  #140 (line in Coconut source)
    _coconut_where_log_0, _coconut_where_close_0 = made  #142 (line in Coconut source)


    return (lambda msg: (bind)(getTime, (lambda time: _coconut_where_log_0(msg(time)))), _coconut_where_close_0)  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #140 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def withTimedFastLogger(  #145 (line in Coconut source)
    getTime: IO[FormattedTime],  #146 (line in Coconut source)
    kind: LogType,  #147 (line in Coconut source)
    use: _coconut.typing.Callable[[TimedFastLogger], IO[_coconut_typevar_A_1]]  #148 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #149 (line in Coconut source)
    """
    withTimedFastLogger :: IO FormattedTime -> LogType -> (TimedFastLogger -> IO a) -> IO a
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newTimedFastLogger(getTime, kind), _coconut.operator.itemgetter((1)), lambda made: use(made[0]))  #153 (line in Coconut source)


# Files that are replaced:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTimedFastLogger)  #145 (line in Coconut source)


@do  #159 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
async def _rotating(spec: FileLogSpec, size: BufSize) -> IO[_Made]:  #160 (line in Coconut source)
    logs = await newFileLoggerSet(size, spec.log_file)  #161 (line in Coconut source)
    # (the size of the file is only looked at after about as many messages as could make it too large)
    left = await newIORef(0)  #163 (line in Coconut source)
    lock = await newMVar(())  #164 (line in Coconut source)

    @do  #166 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #167 (line in Coconut source)
    async def push(msg: T.Any) -> IO[Unit]:  #167 (line in Coconut source)
        n = await atomicModifyIORef(left, lambda n: (n - 1, n - 1))  #168 (line in Coconut source)
        await pushLogStr(logs, msg)  #169 (line in Coconut source)
        return (  #170 (line in Coconut source)
            _unless_busy(lock, _rotate_if_large(logs, spec, left))  #171 (line in Coconut source)
            if n <= 0  #172 (line in Coconut source)
            else pure(()))  #173 (line in Coconut source)


    return pure((push, rmLoggerSet(logs)))  #176 (line in Coconut source)



@_coconut_tco  #179 (line in Coconut source)
def _unless_busy(lock: MVar[Unit], action: IO[Unit]) -> IO[Unit]:  #179 (line in Coconut source)
    """Runs an action, unless another thread is doing that already."""  #180 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #181 (line in Coconut source)
        tryTakeMVar(lock),  #182 (line in Coconut source)
        _coconut_partial(maybe, IO.__pure__(()), _coconut_partial(putMVar, lock)),  #183 (line in Coconut source)
        _coconut_lambda_partial(maybe, IO.__pure__(()), lambda _: action))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_busy)  #179 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _size_of(path: str) -> Maybe[int]:  #188 (line in Coconut source)
    try:  #189 (line in Coconut source)
        return Just(_os.path.getsize(path))  #190 (line in Coconut source)
    except OSError:  #191 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size_of)  #188 (line in Coconut source)


@do  #195 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
async def _rotate_if_large(  #196 (line in Coconut source)
    logs: LoggerSet,  #197 (line in Coconut source)
    spec: FileLogSpec,  #198 (line in Coconut source)
    left: IORef[int]  #199 (line in Coconut source)
    ) -> IO[Unit]:  #200 (line in Coconut source)
    limit = spec.log_file_size  #201 (line in Coconut source)
    size = await IO(lambda: _size_of(spec.log_file))  #202 (line in Coconut source)
    is_large = (isinstance)(size, Just) and size.x > limit  #203 (line in Coconut source)
    await when(is_large, (seqM)(rotate(spec), renewLoggerSet(logs)))  #204 (line in Coconut source)
    return writeIORef(left, (  #205 (line in Coconut source)
        1000000  #206 (line in Coconut source)
        if (isinstance)(size, Nothing)  #207 (line in Coconut source)
        else limit // 200  #208 (line in Coconut source)
        if is_large  #209 (line in Coconut source)
        else (limit - size.x) // 200))  #210 (line in Coconut source)



@do  #214 (line in Coconut source)
@_coconut_lazy_annotated  #215 (line in Coconut source)
async def _timed_rotating(spec: TimedFileLogSpec, size: BufSize) -> IO[_Made]:  #215 (line in Coconut source)
    getTime = await newTimeCache(spec.timed_timefmt)  #216 (line in Coconut source)
    start = await getTime  #217 (line in Coconut source)
    logs = await newFileLoggerSet(size, prefixTime(start, spec.timed_log_file))  #218 (line in Coconut source)
    latest = await newIORef(start)  #219 (line in Coconut source)
    current = await newMVar(logs)  #220 (line in Coconut source)

    @do  #222 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #223 (line in Coconut source)
    async def push(msg: T.Any) -> IO[Unit]:  #223 (line in Coconut source)
        now = await getTime  #224 (line in Coconut source)
        before = await atomicModifyIORef(latest, lambda before: (now, before))  #225 (line in Coconut source)
        same = spec.timed_same_timeframe(before, now)  #226 (line in Coconut source)
        await when(  #227 (line in Coconut source)
            not same, _change_file(spec, prefixTime(now, spec.timed_log_file), current))  #228 (line in Coconut source)
        return pushLogStr(logs, msg)  #230 (line in Coconut source)


    return pure((push, rmLoggerSet(logs)))  #232 (line in Coconut source)



@do  #235 (line in Coconut source)
@_coconut_lazy_annotated  #236 (line in Coconut source)
async def _change_file(  #236 (line in Coconut source)
    spec: TimedFileLogSpec,  #237 (line in Coconut source)
    path: str,  #238 (line in Coconut source)
    current: MVar[LoggerSet]  #239 (line in Coconut source)
    ) -> IO[Unit]:  #240 (line in Coconut source)
    # (logger sets with the same buffer only differ in the path that they open a file at)
    old = await bracket(  #242 (line in Coconut source)
        tryTakeMVar(current),  #243 (line in Coconut source)
        _coconut_lambda_partial(maybe,  #244 (line in Coconut source)
            IO.__pure__(()), lambda logs: putMVar(current, replaceLoggerSet(logs, path)[0])),  #245 (line in Coconut source)
        _coconut_lambda_partial(maybe, IO.__pure__(nothing), lambda logs:  #247 (line in Coconut source)
            ((seqM)(renewLoggerSet(replaceLoggerSet(logs, path)[0]), IO.__pure__(logs.path)))))  #248 (line in Coconut source)
    return maybe(IO.__pure__(()), spec.timed_post_process, old)  #251 (line in Coconut source)



__all__ = [  #254 (line in Coconut source)
    "FormattedTime",  #255 (line in Coconut source)
    "TimeFormat",  #256 (line in Coconut source)
    "newTimeCache",  #257 (line in Coconut source)
    "simpleTimeFormat",  #258 (line in Coconut source)
    "simpleTimeFormat_",  #259 (line in Coconut source)
    "FileLogSpec",  #260 (line in Coconut source)
    "TimedFileLogSpec",  #261 (line in Coconut source)
    "check",  #262 (line in Coconut source)
    "prefixTime",  #263 (line in Coconut source)
    "rotate",  #264 (line in Coconut source)
    "BufSize",  #265 (line in Coconut source)
    "LoggerSet",  #266 (line in Coconut source)
    "defaultBufSize",  #267 (line in Coconut source)
    "flushLogStr",  #268 (line in Coconut source)
    "newFDLoggerSet",  #269 (line in Coconut source)
    "newFileLoggerSet",  #270 (line in Coconut source)
    "newFileLoggerSetN",  #271 (line in Coconut source)
    "newLoggerSet",  #272 (line in Coconut source)
    "newStderrLoggerSet",  #273 (line in Coconut source)
    "newStderrLoggerSetN",  #274 (line in Coconut source)
    "newStdoutLoggerSet",  #275 (line in Coconut source)
    "newStdoutLoggerSetN",  #276 (line in Coconut source)
    "pushLogStr",  #277 (line in Coconut source)
    "pushLogStrLn",  #278 (line in Coconut source)
    "renewLoggerSet",  #279 (line in Coconut source)
    "replaceLoggerSet",  #280 (line in Coconut source)
    "rmLoggerSet",  #281 (line in Coconut source)
    "LogStr",  #282 (line in Coconut source)
    "fromLogStr",  #283 (line in Coconut source)
    "logStrLength",  #284 (line in Coconut source)
    "toLogStr",  #285 (line in Coconut source)
    "withFastLogger",  #286 (line in Coconut source)
    "LogType",  #287 (line in Coconut source)
    "newFastLogger",  #288 (line in Coconut source)
    "newFastLogger1",  #289 (line in Coconut source)
    "newTimedFastLogger",  #290 (line in Coconut source)
    "withTimedFastLogger",  #291 (line in Coconut source)
    "FastLogger",  #292 (line in Coconut source)
    "TimedFastLogger",  #293 (line in Coconut source)
    "LogNone",  #294 (line in Coconut source)
    "LogStdout",  #295 (line in Coconut source)
    "LogStderr",  #296 (line in Coconut source)
    "LogFileNoRotate",  #297 (line in Coconut source)
    "LogFile",  #298 (line in Coconut source)
    "LogFileTimedRotate",  #299 (line in Coconut source)
    "LogCallback"]  #300 (line in Coconut source)
