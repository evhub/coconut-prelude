#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d876e9b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/FSNotify/Polling.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FSNotify.Polling (from the fsnotify package): finding changes by
looking at a directory every so often, and comparing. This works anywhere,
but it can't tell that a file was closed, or that its attributes changed, and
it misses what was made and removed again in between.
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



import os  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #16 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #16 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #17 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #17 (line in Coconut source)
from prelude.System.FSNotify.Types import Action  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import Added  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import Event  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import EventIsDirectory  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import IsDirectory  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import IsFile  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import Modified  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import Removed  #18 (line in Coconut source)
from prelude.System.FSNotify.Types import StopListening  #18 (line in Coconut source)

#: when each path was last modified, and which kind of thing it is
if TYPE_CHECKING:  #31 (line in Coconut source)
    _Snapshot = _coconut.TypeAliasType("_Snapshot", 'T.Mapping[str, (_coconut.typing.Tuple[int, EventIsDirectory])]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _Snapshot = _coconut_type_alias('_Snapshot', 'T.Mapping[str, (_coconut.typing.Tuple[int, EventIsDirectory])]', _coconut.globals())  #31 (line in Coconut source)



def _info(entry: os.DirEntry[str]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[int, EventIsDirectory])])]:  #34 (line in Coconut source)
    """What a snapshot has for a path, if it's still there and isn't a broken link."""  #35 (line in Coconut source)
    try:  #36 (line in Coconut source)
        kind = IsDirectory() if entry.is_dir() else IsFile()  #37 (line in Coconut source)
        return [(entry.path, (entry.stat().st_mtime_ns, kind)),]  #38 (line in Coconut source)
    except OSError:  #39 (line in Coconut source)
        return []  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info)  #34 (line in Coconut source)


def _inside(  #43 (line in Coconut source)
    recursive: bool,  #44 (line in Coconut source)
    entry: os.DirEntry[str]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[int, EventIsDirectory])])]:  #45 (line in Coconut source)
    if not (recursive and entry.is_dir(follow_symlinks=False)):  #47 (line in Coconut source)
        return []  #48 (line in Coconut source)
    try:  #49 (line in Coconut source)
        return _snapshot(True, entry.path).items()  #50 (line in Coconut source)
    except OSError:  #51 (line in Coconut source)
        return []  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #43 (line in Coconut source)


def _snapshot(recursive: bool, path: str) -> _Snapshot:  #55 (line in Coconut source)
    with os.scandir(path) as found:  #56 (line in Coconut source)
        entries = list(found)  #57 (line in Coconut source)
    return dict(flatten(flatten(([_info(e), _inside(recursive, e)] for e in entries))))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_snapshot)  #55 (line in Coconut source)


def _changes(before: _Snapshot, after: _Snapshot, now: UTCTime) -> T.List[Event]:  #61 (line in Coconut source)
    """What happened between two snapshots. (That something in a directory changed isn't news about it.)"""  #62 (line in Coconut source)
    return [*(  #63 (line in Coconut source)
            Added(path, now, kind)  #65 (line in Coconut source)
            for path, (_, kind) in after.items()  #66 (line in Coconut source)
            if path not in before), *(  #67 (line in Coconut source)
            Modified(path, now, kind) for path, (time, kind) in after.items()  #70 (line in Coconut source)
            if kind == IsFile() and path in before and before[path] != (time, kind)), *(  #71 (line in Coconut source)
            Removed(path, now, kind)  #74 (line in Coconut source)
            for path, (_, kind) in before.items()  #75 (line in Coconut source)
            if path not in after)]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #61 (line in Coconut source)


def _look(recursive: bool, path: str, before: _Snapshot) -> _Snapshot:  #81 (line in Coconut source)
    """What's in the directory now, or what was if it can't be read."""  #82 (line in Coconut source)
    try:  #83 (line in Coconut source)
        return _snapshot(recursive, path)  #84 (line in Coconut source)
    except OSError:  #85 (line in Coconut source)
        return before  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look)  #81 (line in Coconut source)


@do  #89 (line in Coconut source)
async def _poll(  #90 (line in Coconut source)
    interval: int,  #91 (line in Coconut source)
    recursive: bool,  #92 (line in Coconut source)
    path: str,  #93 (line in Coconut source)
    callback: Action,  #94 (line in Coconut source)
    before: _Snapshot  #95 (line in Coconut source)
    ) -> IO[Unit]:  #96 (line in Coconut source)
    await threadDelay(interval)  #97 (line in Coconut source)
    after = await IO(lambda: _look(recursive, path, before))  #98 (line in Coconut source)
    now = await getCurrentTime  #99 (line in Coconut source)
    await mapM_(callback, _changes(before, after, now))  #100 (line in Coconut source)
    return _poll(interval, recursive, path, callback, after)  #101 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_poll)  #89 (line in Coconut source)


@do  #104 (line in Coconut source)
async def listen(  #105 (line in Coconut source)
    interval: int,  #106 (line in Coconut source)
    recursive: bool,  #107 (line in Coconut source)
    path: str,  #108 (line in Coconut source)
    callback: Action  #109 (line in Coconut source)
    ) -> IO[StopListening]:  #110 (line in Coconut source)
    """Watches a directory by looking at it every interval microseconds."""  #111 (line in Coconut source)
    real = os.path.realpath(path)  #112 (line in Coconut source)
    before = await IO(lambda: _snapshot(recursive, real))  #113 (line in Coconut source)
    polling = await async_(_poll(interval, recursive, real, callback, before))  #114 (line in Coconut source)
    return IO.__pure__(cancel(polling))  #115 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #104 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "listen",]  #119 (line in Coconut source)
