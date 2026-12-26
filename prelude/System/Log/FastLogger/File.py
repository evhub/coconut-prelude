#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f0713d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Log/FastLogger/File.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.FastLogger.File: log files that are replaced by new ones once
they're large enough, or old enough.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import os as _os  #6 (line in Coconut source)
import os.path as _path  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import FormattedTime  #11 (line in Coconut source)
from prelude.System.Log.FastLogger.Date import TimeFormat  #11 (line in Coconut source)


class FileLogSpec(_coconut.NamedTuple("FileLogSpec", [("log_file", 'str'), ("log_file_size", 'int'), ("log_backup_number", 'int')])):  #14 (line in Coconut source)
    """
    data FileLogSpec = FileLogSpec
        { log_file :: FilePath
        , log_file_size :: Integer  -- in bytes, about how large it gets
        , log_backup_number :: Int  -- how many old ones to keep, as log.0, log.1, ...
        }
    """  #21 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('log_file', 'log_file_size', 'log_backup_number')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        log_file: str  #14 (line in Coconut source)
        log_file_size: int  #14 (line in Coconut source)
        log_backup_number: int  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log_file, log_file_size, log_backup_number,) = _coconut.data_field_getters(3)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log_file', 'log_file_size', 'log_backup_number'))  #14 (line in Coconut source)

class TimedFileLogSpec(_coconut.NamedTuple("TimedFileLogSpec", [("timed_log_file", 'str'), ("timed_timefmt", 'TimeFormat'), ("timed_same_timeframe", '_coconut.typing.Callable[[FormattedTime, FormattedTime], bool]'), ("timed_post_process", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #24 (line in Coconut source)
    """
    data TimedFileLogSpec = TimedFileLogSpec
        { timed_log_file :: FilePath
        , timed_timefmt :: TimeFormat  -- the time that comes before the file's name
        , timed_same_timeframe :: FormattedTime -> FormattedTime -> Bool
          -- whether messages from these two times go in the same file
        , timed_post_process :: FilePath -> IO ()  -- what to do with an old one
        }
    """  #38 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('timed_log_file', 'timed_timefmt', 'timed_same_timeframe', 'timed_post_process')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        timed_log_file: str  #24 (line in Coconut source)
        timed_timefmt: TimeFormat  #24 (line in Coconut source)
        timed_same_timeframe: _coconut.typing.Callable[[FormattedTime, FormattedTime], bool]  #24 (line in Coconut source)
        timed_post_process: _coconut.typing.Callable[[str], IO[Unit]]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (timed_log_file, timed_timefmt, timed_same_timeframe, timed_post_process,) = _coconut.data_field_getters(4)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('timed_log_file', 'timed_timefmt', 'timed_same_timeframe', 'timed_post_process'))  #24 (line in Coconut source)

def _check(path: str) -> Unit:  #41 (line in Coconut source)
    directory = _path.dirname(path) or _os.curdir  #42 (line in Coconut source)
    if not _path.isdir(directory):  #43 (line in Coconut source)
        raise OSError(f"{directory} does not exist or is not a directory.")  #44 (line in Coconut source)
    if not _os.access(directory, _os.W_OK):  #45 (line in Coconut source)
        raise OSError(f"{directory} is not writable.")  #46 (line in Coconut source)
    if _path.exists(path) and not _os.access(path, _os.W_OK):  #47 (line in Coconut source)
        raise OSError(f"{path} is not writable.")  #48 (line in Coconut source)
    return ()  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #41 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def check(path: str) -> IO[Unit]:  #52 (line in Coconut source)
    """
    check :: FilePath -> IO ()
    -- throws an exception if a log file couldn't be written there
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _check(path))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #52 (line in Coconut source)


def _rotate(path: str, kept: int) -> Unit:  #60 (line in Coconut source)
    backup = lambda i: f"{path}.{i}"  #61 (line in Coconut source)
    missing = next((i for i in range(kept - 1) if not _path.exists(backup(i))), kept - 1)  #62 (line in Coconut source)
    moves = [(backup(i - 1), backup(i)) for i in range(missing, 0, -1)] + [  #63 (line in Coconut source)
        (path, backup(0)),]  #64 (line in Coconut source)
    consume(starmap(_move, moves))  #66 (line in Coconut source)
    return ()  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rotate)  #60 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _move(old: str, new: str) -> None:  #70 (line in Coconut source)
    if _path.exists(old):  #71 (line in Coconut source)
        return _coconut_tail_call_of(_os.replace)(old, new)  #71 (line in Coconut source)
    return None  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def rotate(spec: FileLogSpec) -> IO[Unit]:  #75 (line in Coconut source)
    """
    rotate :: FileLogSpec -> IO ()
    -- renames a log file to its first backup, after renaming that to the second, and so on
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #80 (line in Coconut source)
        lambda: _rotate(  #81 (line in Coconut source)
            spec.log_file, spec.log_backup_number  #82 (line in Coconut source)
        ) if spec.log_backup_number > 0 else ())  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #75 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def prefixTime(time: FormattedTime, path: str) -> str:  #87 (line in Coconut source)
    """
    prefixTime :: FormattedTime -> FilePath -> FilePath
    -- prefixTime("23-Dec-2026", "logs/app.log") is "logs/23-Dec-2026-app.log"
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_path.join)(_path.dirname(path), f"{time}-{_path.basename(path)}")  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixTime)  #87 (line in Coconut source)


__all__ = [  #95 (line in Coconut source)
    "FileLogSpec",  #96 (line in Coconut source)
    "TimedFileLogSpec",  #97 (line in Coconut source)
    "check",  #98 (line in Coconut source)
    "rotate",  #99 (line in Coconut source)
    "prefixTime"]  #100 (line in Coconut source)
