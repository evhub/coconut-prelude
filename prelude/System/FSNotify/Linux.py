#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc35c9a78

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/System/FSNotify/Linux.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FSNotify.Linux (from the fsnotify package): being told of changes by
Linux's inotify.

Each watch has an inotify instance of its own, whose thread keeps an immutable
map from watch descriptors to the directories they're for. In a tree, when a
directory appears, so does a watch for it, and then everything that's already
in it is reported as added; it remembers the names that it found that way,
since inotify might report them too.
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



import ctypes  #12 (line in Coconut source)
import os  #13 (line in Coconut source)
import struct  #14 (line in Coconut source)
import sys  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.foldable import mapM_  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Concurrent import threadWaitRead  #23 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #24 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #24 (line in Coconut source)
from prelude.Control.Exception import onException  #25 (line in Coconut source)
from prelude.Control.Monad import foldM  #26 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #27 (line in Coconut source)
from prelude.System.FSNotify.Types import Action  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import Added  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import CloseWrite  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import Event  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import EventIsDirectory  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import IsDirectory  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import IsFile  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import Modified  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import ModifiedAttributes  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import Removed  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import StopListening  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import Unknown  #28 (line in Coconut source)
from prelude.System.FSNotify.Types import WatchedDirectoryRemoved  #28 (line in Coconut source)

_libc: T.Any = ctypes.CDLL(None, use_errno=True) if sys.platform.startswith("linux") else None  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)

#: whether this can be used here
available: bool = hasattr(_libc, "inotify_init1")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

# from sys/inotify.h
_MODIFY, _ATTRIB, _CLOSE_WRITE = 0x2, 0x4, 0x8  #39 (line in Coconut source)
_MOVED_FROM, _MOVED_TO, _CREATE, _DELETE, _DELETE_SELF = 0x40, 0x80, 0x100, 0x200, 0x400  #40 (line in Coconut source)
_OVERFLOW, _IGNORED, _ONLYDIR, _ISDIR = 0x4000, 0x8000, 0x1000000, 0x40000000  #41 (line in Coconut source)

_wanted = (  #43 (line in Coconut source)
    _MODIFY | _ATTRIB | _CLOSE_WRITE | _MOVED_FROM | _MOVED_TO | _CREATE | _DELETE | _DELETE_SELF | _ONLYDIR)  #44 (line in Coconut source)
_appears, _disappears = _CREATE | _MOVED_TO, _DELETE | _MOVED_FROM  #46 (line in Coconut source)

_header = struct.Struct("iIII")  #48 (line in Coconut source)


def _checked(result: int, path: _coconut.typing.Optional[str]=None) -> int:  #51 (line in Coconut source)
    """A C function's result, unless it's -1."""  #52 (line in Coconut source)
    if result == -1:  #53 (line in Coconut source)
        code = ctypes.get_errno()  #54 (line in Coconut source)
        raise OSError(code, os.strerror(code), path)  #55 (line in Coconut source)
    return result  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _watch(fd: int, path: str) -> int:  #59 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_libc.inotify_add_watch(fd, os.fsencode(path), _wanted), path)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #59 (line in Coconut source)


class _Raw(_coconut.typing.NamedTuple("_Raw", [("wd", 'int'), ("mask", 'int'), ("name", 'str')])):  #62 (line in Coconut source)
    """An event as inotify reports it, whose name is empty if it's about the watched directory itself."""  #63 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('wd', 'mask', 'name')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        wd: int  #62 (line in Coconut source)
        mask: int  #62 (line in Coconut source)
        name: str  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wd, mask, name,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wd', 'mask', 'name'))  #62 (line in Coconut source)

def _raws(buffer: bytes) -> T.List[_Raw]:  #66 (line in Coconut source)
    """The events in what was read."""  #67 (line in Coconut source)

    def event(at: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Raw, int])]:  #69 (line in Coconut source)
        if at >= len(buffer):  #70 (line in Coconut source)
            return None  #71 (line in Coconut source)
        wd, mask, _, size = _header.unpack_from(buffer, at)  #72 (line in Coconut source)
        start = at + _header.size  #73 (line in Coconut source)
        name = buffer[start:start + size].rstrip(b"\0")  #74 (line in Coconut source)
        return (_Raw(wd, mask, os.fsdecode(name)), start + size)  #75 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(event, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "_Raw": lambda: _Raw})  #69 (line in Coconut source)


    return list(unfold(event, 0))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raws)  #66 (line in Coconut source)


class _Directory(_coconut.typing.NamedTuple("_Directory", [("path", 'str'), ("root", 'bool'), ("found", 'T.FrozenSet[str]')])):  #80 (line in Coconut source)
    """
    A directory that's being watched, whether it's the one that was asked for,
    and the names in it that were reported when it was found, for which there
    haven't been any events yet.
    """  #85 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('path', 'root', 'found')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        path: str  #80 (line in Coconut source)
        root: bool  #80 (line in Coconut source)
        found: T.FrozenSet[str]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, root, found,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'root', 'found'))  #80 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    _Watches = _coconut.TypeAliasType("_Watches", 'T.Mapping[int, _Directory]')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _Watches = _coconut_type_alias('_Watches', 'T.Mapping[int, _Directory]', _coconut.globals())  #88 (line in Coconut source)



@_coconut_tco  #91 (line in Coconut source)
def _kind(is_dir: bool) -> EventIsDirectory:  #91 (line in Coconut source)
    if is_dir:  #91 (line in Coconut source)
        return _coconut_tail_call_of(IsDirectory)()  #91 (line in Coconut source)
    return _coconut_tail_call_of(IsFile)()  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #91 (line in Coconut source)


def _events(raw: _Raw, path: str, now: UTCTime) -> T.List[Event]:  #94 (line in Coconut source)
    """What happened to a path."""  #95 (line in Coconut source)
    return [  #96 (line in Coconut source)
        make(path, now, _kind(bool(raw.mask & _ISDIR)))  #97 (line in Coconut source)
        for bits, make in [  #98 (line in Coconut source)
            (_ATTRIB, ModifiedAttributes), (_MODIFY, Modified), (_CLOSE_WRITE, CloseWrite), (_appears, Added),  #99 (line in Coconut source)
            (_disappears, Removed)]  #100 (line in Coconut source)
        if raw.mask & bits]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events)  #94 (line in Coconut source)


@do  #106 (line in Coconut source)
async def _handle(fd: int, recursive: bool, callback: Action, watches: _Watches, raw: _Raw) -> IO[_Watches]:  #107 (line in Coconut source)
    """Reports an event, and gives what's watched after it."""  #108 (line in Coconut source)
    now = await getCurrentTime  #109 (line in Coconut source)
    if raw.mask & _OVERFLOW:  #110 (line in Coconut source)
        await callback(Unknown("", now, IsFile(), "QOverflow"))  #111 (line in Coconut source)
    if raw.wd not in watches:  #112 (line in Coconut source)
        return IO.__pure__(watches)  #113 (line in Coconut source)
    directory = watches[raw.wd]  #114 (line in Coconut source)
    others = {wd: d for wd, d in watches.items() if wd != raw.wd}  #115 (line in Coconut source)
    if raw.mask & (_DELETE_SELF | _IGNORED):  #116 (line in Coconut source)
        if directory.root:  #117 (line in Coconut source)
            await callback(WatchedDirectoryRemoved(directory.path, now, IsDirectory()))  #118 (line in Coconut source)
        return IO.__pure__(others)  #119 (line in Coconut source)
    if not raw.name:  #120 (line in Coconut source)
# (the directory that it's in reports this for any other)
        if directory.root:  #122 (line in Coconut source)
            await callback(Unknown(directory.path, now, IsDirectory(), _shown(raw.mask)))  #123 (line in Coconut source)
        return IO.__pure__(watches)  #124 (line in Coconut source)
    if raw.name in directory.found:  #125 (line in Coconut source)
        seen = {**others, raw.wd: directory._replace(found=directory.found - {raw.name})}  #126 (line in Coconut source)
        return IO.__pure__(seen) if raw.mask & _appears else _handle(fd, recursive, callback, seen, raw)  #127 (line in Coconut source)
    path = os.path.join(directory.path, raw.name)  #128 (line in Coconut source)
    await mapM_(callback, _events(raw, path, now))  #129 (line in Coconut source)
    if recursive and raw.mask & _ISDIR and raw.mask & _appears:  #130 (line in Coconut source)
        return _discover(fd, callback, now, watches, path)  #131 (line in Coconut source)
    if recursive and raw.mask & _ISDIR and raw.mask & _MOVED_FROM:  #132 (line in Coconut source)
        return IO(lambda: _forget(fd, watches, path))  #133 (line in Coconut source)
    return IO.__pure__(watches)  #134 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle)  #106 (line in Coconut source)


def _shown(mask: int) -> str:  #137 (line in Coconut source)
    return f"inotify event {mask:#x}"  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #137 (line in Coconut source)


def _forget(fd: int, watches: _Watches, path: str) -> _Watches:  #140 (line in Coconut source)
    """Stops watching a directory that was moved, and those inside of it."""  #141 (line in Coconut source)
    gone = {wd for wd, d in watches.items() if (d.path + os.sep).startswith(path + os.sep)}  #142 (line in Coconut source)
    consume((_libc.inotify_rm_watch(fd, wd) for wd in gone))  #143 (line in Coconut source)
    return {wd: d for wd, d in watches.items() if wd not in gone}  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forget)  #140 (line in Coconut source)


@do  #147 (line in Coconut source)
async def _discover(fd: int, callback: Action, now: UTCTime, watches: _Watches, path: str) -> IO[_Watches]:  #148 (line in Coconut source)
    """Watches a new directory, and reports what's in it already."""  #149 (line in Coconut source)
    looked: _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.List[(_coconut.typing.Tuple[str, bool])]])] = await IO(lambda: _look(fd, path))  #150 (line in Coconut source)
    if looked is None:  #151 (line in Coconut source)
        return IO.__pure__(watches)  #152 (line in Coconut source)
    wd, entries = looked  #153 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(callback(Added(os.path.join(path, name), now, _kind(is_dir)))) for [name, is_dir] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #154 (line in Coconut source)
    else:  #154 (line in Coconut source)
        @_coconut_tco  #154 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #154 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
            _coconut_match_check_0 = False  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #154 (line in Coconut source)
                _coconut_match_set_name_is_dir = _coconut_sentinel  #154 (line in Coconut source)
                name = _coconut_sentinel  #154 (line in Coconut source)
                is_dir = _coconut_sentinel  #154 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #154 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #154 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0[0]  #154 (line in Coconut source)
                    _coconut_match_set_name_is_dir = _coconut_match_temp_0[1]  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                name = _coconut_match_set_name_name  #154 (line in Coconut source)
                is_dir = _coconut_match_set_name_is_dir  #154 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #154 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'await mapM_((def ((name, is_dir)) => callback(Added(os.path.join(path, name), now, _kind(is_dir)))), entries)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
            if _coconut_match_check_0 is False:  #154 (line in Coconut source)
                raise _coconut_FunctionMatchError('await mapM_((def ((name, is_dir)) => callback(Added(os.path.join(path, name), now, _kind(is_dir)))), entries)', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
            return _coconut_tail_call_of(callback)(Added(os.path.join(path, name), now, _kind(is_dir)))  #154 (line in Coconut source)

    await mapM_((((lambda _coconut_lambda_arg_0: ([(callback(Added(os.path.join(path, name), now, _kind(is_dir)))) for [name, is_dir] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), entries)  #154 (line in Coconut source)
    watching = {**watches, wd: _Directory(path, False, _coconut.frozenset([*(name for name, _ in entries)]))}  #155 (line in Coconut source)
    inner = [os.path.join(path, name) for name, is_dir in entries if is_dir]  #156 (line in Coconut source)
    return foldM(_coconut_partial(_discover, fd, callback, now), watching, inner)  #157 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discover)  #147 (line in Coconut source)


def _look(fd: int, path: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.List[(_coconut.typing.Tuple[str, bool])]])]:  #160 (line in Coconut source)
    """A new watch for a directory, and what's in it, unless it isn't there any more (or is a link)."""  #161 (line in Coconut source)
    try:  #162 (line in Coconut source)
        if os.path.islink(path):  #163 (line in Coconut source)
            return None  #164 (line in Coconut source)
        wd = _watch(fd, path)  #165 (line in Coconut source)
        with os.scandir(path) as entries:  #166 (line in Coconut source)
            return (wd, [(e.name, e.is_dir(follow_symlinks=False)) for e in entries])  #167 (line in Coconut source)
    except OSError:  #168 (line in Coconut source)
        return None  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look)  #160 (line in Coconut source)


def _directories(path: str) -> _coconut.typing.Iterable[str]:  #172 (line in Coconut source)
    """The directories in one, at any depth."""  #173 (line in Coconut source)
    return (filter)(  #174 (line in Coconut source)
        _coconut_forward_compose(os.path.islink, (_coconut.operator.not_)),  #175 (line in Coconut source)
        (os.path.join(inside, name) for inside, names, _ in os.walk(path) for name in names))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directories)  #172 (line in Coconut source)


@do  #179 (line in Coconut source)
async def _follow(fd: int, recursive: bool, callback: Action, watches: _Watches) -> IO[Unit]:  #180 (line in Coconut source)
    """Reports events for as long as there's something to watch."""  #181 (line in Coconut source)
    if not watches:  #182 (line in Coconut source)
        return pure(())  #183 (line in Coconut source)
    await threadWaitRead(fd)  #184 (line in Coconut source)
    raws = await IO(lambda: _raws(os.read(fd, 2**16)))  #185 (line in Coconut source)
    after = await foldM(_coconut_partial(_handle, fd, recursive, callback), watches, raws)  #186 (line in Coconut source)
    return _follow(fd, recursive, callback, after)  #187 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #179 (line in Coconut source)


def _start(fd: int, recursive: bool, path: str) -> _Watches:  #190 (line in Coconut source)
    """The watches that there are at first."""  #191 (line in Coconut source)
    root = {_watch(fd, path): _Directory(path, True, _coconut.frozenset())}  #192 (line in Coconut source)
    if not recursive:  #193 (line in Coconut source)
        return root  #194 (line in Coconut source)
    looked = [(sub, _look(fd, sub)) for sub in _directories(path)]  #195 (line in Coconut source)
    return {**{found[0]: _Directory(sub, False, _coconut.frozenset()) for sub, found in looked if found is not None}, **root}  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #190 (line in Coconut source)


@do  #199 (line in Coconut source)
async def listen(recursive: bool, path: str, callback: Action) -> IO[StopListening]:  #200 (line in Coconut source)
    """Watches a directory with inotify."""  #201 (line in Coconut source)
    fd = await IO(lambda: _checked(_libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)))  #202 (line in Coconut source)
    close = IO(lambda: os.close(fd) or ())  #203 (line in Coconut source)
    watches = await ((onException)(IO(lambda: _start(fd, recursive, os.path.realpath(path))), close))  #204 (line in Coconut source)
    following = await async_(_follow(fd, recursive, callback, watches))  #205 (line in Coconut source)
    return IO.__pure__(cancel(following).__bind__(lambda _: close))  #206 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #199 (line in Coconut source)


__all__ = [  #209 (line in Coconut source)
    "available",  #210 (line in Coconut source)
    "listen"]  #211 (line in Coconut source)
